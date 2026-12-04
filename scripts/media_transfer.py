#!/usr/bin/env python3
"""Explicit media inventory, R2 transfers and private read links."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
from urllib.parse import urlsplit
import uuid

import media_inventory as inventory
from credentials_setup import get_or_configure


def read_settings(root, folder):
    import yaml

    class UniqueLoader(yaml.SafeLoader):
        pass

    def mapping(loader, node, deep=False):
        result = {}
        for key_node, value_node in node.value:
            key = loader.construct_object(key_node, deep=deep)
            if key in result:
                raise ValueError('duplicate key in ENV.md')
            result[key] = loader.construct_object(value_node, deep=deep)
        return result

    UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)
    names = {'endpoint': 'MEDIA_R2_ENDPOINT', 'bucket': 'MEDIA_R2_BUCKET', 'prefix': 'MEDIA_R2_PREFIX'}
    settings = {}
    relative = folder.relative_to(root)
    directories = [root] + [root.joinpath(*relative.parts[:i]) for i in range(1, len(relative.parts) + 1)]
    for directory in directories:
        path = directory / 'ENV.md'
        if not path.exists():
            continue
        blocks = re.findall(r'^```ya?ml\s*\n(.*?)^```\s*$', path.read_text(encoding='utf-8'), flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
        definitions = []
        for block in blocks:
            doc = yaml.load(block, Loader=UniqueLoader)
            if not isinstance(doc, dict):
                continue
            resources = doc.get('resources')
            if isinstance(resources, dict) and 'media' in resources:
                definitions.append(resources['media'])
        if len(definitions) > 1:
            raise ValueError(f'multiple media configurations in {path}')
        if not definitions:
            continue
        media = definitions[0]
        legacy = {'credential', 'profile', 'access_key_env', 'secret_key_env'}
        if not isinstance(media, dict) or set(media) - names.keys() - legacy:
            raise ValueError(f'invalid media configuration in {path}')
        for key, value in media.items():
            if not isinstance(value, str):
                raise ValueError(f'media {key} must be text in {path}')
            if key in names:
                settings[names[key]] = value
    endpoint = urlsplit(settings.get('MEDIA_R2_ENDPOINT', ''))
    if (endpoint.scheme != 'https' or not endpoint.hostname or
            not endpoint.hostname.endswith('.r2.cloudflarestorage.com') or
            endpoint.username or endpoint.password or endpoint.port or
            endpoint.path not in ('', '/') or endpoint.query or endpoint.fragment or
            not settings.get('MEDIA_R2_BUCKET')):
        raise ValueError('configure a Cloudflare R2 endpoint and bucket in inherited ENV.md')
    settings['MEDIA_R2_PREFIX'] = settings.get('MEDIA_R2_PREFIX', '').strip('/')
    return settings


def within_root(root, folder):
    root = root.resolve(strict=True)
    folder = folder.resolve(strict=True)
    if not root.is_dir() or not folder.is_dir() or not folder.is_relative_to(root):
        raise ValueError('folder must be inside the workspace root')
    return root, folder


def save_manifest(path, before, after, data, expected):
    if path.is_symlink() or path.read_text(encoding='utf-8') != expected:
        raise ValueError('MEDIA.md changed during transfer; remote object was not registered')
    output = before + inventory.START + '\n```json\n' + json.dumps(data, ensure_ascii=False, indent=2) + '\n```\n' + inventory.END + after
    name = None
    try:
        with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=path.parent, delete=False) as f:
            name = f.name
            f.write(output)
        os.chmod(name, path.stat().st_mode & 0o777)
        os.replace(name, path)
    finally:
        if name and os.path.exists(name):
            os.unlink(name)


def stream_hash(body, destination=None):
    h = hashlib.sha256()
    size = 0
    try:
        for block in iter(lambda: body.read(1024 * 1024), b''):
            h.update(block)
            size += len(block)
            if destination:
                destination.write(block)
    finally:
        body.close()
    return h.hexdigest(), size


def upload_one(client, root, folder, name, settings):
    inventory.inventory(folder)
    path = folder / name
    if path.is_symlink() or not path.is_file() or path.suffix.lower() not in inventory.EXTENSIONS:
        raise ValueError('upload requires a direct, regular media file')
    manifest = folder / 'MEDIA.md'
    expected = manifest.read_text(encoding='utf-8')
    before, after, data = inventory.load_manifest(manifest)
    item = next(i for i in data['items'] if i['path'] == name)
    stat = path.stat()
    checksum = item['sha256']
    parts = [settings['MEDIA_R2_PREFIX'], folder.relative_to(root).as_posix(), '.media-objects', uuid.uuid4().hex, name]
    key = '/'.join(p.strip('/') for p in parts if p and p != '.')
    bucket = settings['MEDIA_R2_BUCKET']
    # A unique object key avoids overwriting other versions; boto3 uses multipart for large files.
    from boto3.s3.transfer import TransferConfig
    client.upload_file(str(path), bucket, key, ExtraArgs={'ContentType': item['mime_type']}, Config=TransferConfig(multipart_threshold=64 * 1024 * 1024, multipart_chunksize=64 * 1024 * 1024))
    current = path.stat()
    if (stat.st_size, stat.st_mtime_ns, stat.st_ino) != (current.st_size, current.st_mtime_ns, current.st_ino):
        raise ValueError('local file changed during upload; object not registered: ' + key)
    response = client.get_object(Bucket=bucket, Key=key)
    actual, size = stream_hash(response['Body'])
    if actual != checksum or size != stat.st_size:
        raise ValueError('remote checksum mismatch; object not registered: ' + key)
    item['remote'] = {'provider': 'r2', 'bucket': bucket, 'key': key, 'sha256': checksum,
                      'bytes': size, 'verified_at': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    save_manifest(manifest, before, after, data, expected)
    return key


def remote_reference(folder, name, settings):
    manifest = folder / 'MEDIA.md'
    _, _, data = inventory.load_manifest(manifest)
    item = next((i for i in data['items'] if i['path'] == name), None)
    remote = item.get('remote') if item else None
    if not isinstance(remote, dict) or remote.get('provider') != 'r2' or remote.get('bucket') != settings['MEDIA_R2_BUCKET']:
        raise ValueError('no verified remote reference in the configured bucket')
    key, checksum, size = remote.get('key'), remote.get('sha256'), remote.get('bytes')
    prefix = settings['MEDIA_R2_PREFIX']
    if not isinstance(key, str) or not key or (prefix and not key.startswith(prefix + '/')) or not isinstance(checksum, str) or len(checksum) != 64 or not isinstance(size, int):
        raise ValueError('invalid or out-of-scope remote reference')
    return remote, key, checksum, size


def create_link(client, folder, name, settings):
    remote, key, _, size = remote_reference(folder, name, settings)
    head = client.head_object(Bucket=remote['bucket'], Key=key)
    if head.get('ContentLength') != size:
        raise ValueError('remote object size differs from MEDIA.md; link not generated')
    return client.generate_presigned_url('get_object', Params={'Bucket': remote['bucket'], 'Key': key}, ExpiresIn=604800, HttpMethod='GET')


def download_one(client, folder, name, settings):
    remote, key, checksum, size = remote_reference(folder, name, settings)
    dest = folder / name
    if dest.exists() or dest.is_symlink():
        raise ValueError('destination already exists; refusing to overwrite')
    temp_name = None
    try:
        response = client.get_object(Bucket=remote['bucket'], Key=key)
        with tempfile.NamedTemporaryFile('wb', dir=folder, delete=False) as tmp:
            temp_name = tmp.name
            actual, actual_size = stream_hash(response['Body'], tmp)
        if actual != checksum or actual_size != size:
            raise ValueError('download checksum mismatch; no destination written')
        os.link(temp_name, dest)  # atomic create; fails if another process creates the destination
    finally:
        if temp_name and os.path.exists(temp_name):
            os.unlink(temp_name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parent.parent)
    sub = parser.add_subparsers(dest='command', required=True)
    scan = sub.add_parser('scan'); scan.add_argument('folder', type=Path)
    up = sub.add_parser('upload'); up.add_argument('folder', type=Path); up.add_argument('files', nargs='+')
    down = sub.add_parser('download'); down.add_argument('folder', type=Path); down.add_argument('files', nargs='+')
    link = sub.add_parser('link'); link.add_argument('folder', type=Path); link.add_argument('files', nargs='+')
    args = parser.parse_args()
    try:
        root, folder = within_root(args.root, args.folder)
        if args.command == 'scan':
            print(f'Inventoried {inventory.inventory(folder)} entries; no transfers performed.')
            return
        for name in args.files:
            if not name or name in {'.', '..'} or '/' in name or '\\' in name:
                raise ValueError('provide direct filenames, not paths')
        settings = read_settings(root, folder)
        import boto3
        from botocore.config import Config
        def make_client(access_key, secret_key):
            session = boto3.Session(aws_access_key_id=access_key, aws_secret_access_key=secret_key)
            return session.client('s3', endpoint_url=settings['MEDIA_R2_ENDPOINT'], region_name='auto', config=Config(signature_version='s3v4', s3={'addressing_style': 'path'}))
        access_key, secret_key = get_or_configure(settings['MEDIA_R2_ENDPOINT'], settings['MEDIA_R2_BUCKET'], make_client)
        client = make_client(access_key, secret_key)
        for name in args.files:
            if args.command == 'upload':
                key = upload_one(client, root, folder, name, settings)
                print(f'Uploaded and verified {name}: {key}')
            elif args.command == 'link':
                print(f'{name} (valid for 7 days): {create_link(client, folder, name, settings)}')
            else:
                download_one(client, folder, name, settings)
                print(f'Downloaded and verified {name}')
    except Exception as exc:
        parser.exit(1, f'Media operation failed: {exc}\n')


if __name__ == '__main__':
    main()
