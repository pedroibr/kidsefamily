#!/usr/bin/env python3
"""Inventory direct media files without transferring or deleting anything."""
import argparse
import hashlib
import json
import mimetypes
import os
from pathlib import Path
import tempfile

START = '<!-- media-inventory:start -->'
END = '<!-- media-inventory:end -->'
EXTENSIONS = {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.avif', '.svg', '.tif', '.tiff',
              '.heic', '.bmp', '.mp4', '.mov', '.mkv', '.webm', '.avi', '.m4v', '.mpeg',
              '.mpg', '.wmv', '.mp3', '.wav', '.m4a', '.aac', '.flac', '.ogg', '.opus'}
HEADER = '# Media inventory\n\nOptional inventory of direct media files. Remote references require independent verification.\n\n'


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def load_manifest(path):
    if path.is_symlink():
        raise ValueError('MEDIA.md must not be a symlink')
    if not path.exists():
        return HEADER, '\n', {'version': 1, 'items': []}
    text = path.read_text(encoding='utf-8')
    if text.count(START) != 1 or text.count(END) != 1:
        raise ValueError('existing MEDIA.md must contain exactly one pair of inventory markers')
    before, rest = text.split(START)
    block, after = rest.split(END)
    block = block.strip()
    if not block.startswith('```json\n') or not block.endswith('\n```'):
        raise ValueError('inventory must be a JSON fenced block')
    data = json.loads(block[len('```json\n'):-len('\n```')])
    if not isinstance(data, dict) or data.get('version') != 1 or not isinstance(data.get('items'), list):
        raise ValueError('unsupported manifest structure')
    paths = set()
    for item in data['items']:
        if not isinstance(item, dict) or not isinstance(item.get('path'), str):
            raise ValueError('each inventory entry must have a path')
        name = item['path']
        if not name or name in {'.', '..'} or '/' in name or '\\' in name or name in paths:
            raise ValueError('paths must be unique direct filenames')
        paths.add(name)
    return before, after, data


def inventory(folder):
    if not folder.is_dir():
        raise ValueError('folder does not exist or is not a directory')
    manifest = folder / 'MEDIA.md'
    before, after, data = load_manifest(manifest)
    items = {item['path']: item for item in data['items']}
    for file in sorted(folder.iterdir()):
        if file.is_symlink() or not file.is_file() or file.suffix.lower() not in EXTENSIONS:
            continue
        prior = file.stat()
        checksum = digest(file)
        current = file.stat()
        if (prior.st_size, prior.st_mtime_ns, prior.st_ino) != (current.st_size, current.st_mtime_ns, current.st_ino):
            raise ValueError(f'file changed during scan: {file.name}')
        item = items.setdefault(file.name, {'path': file.name, 'remote': None})
        item.update({'bytes': current.st_size, 'sha256': checksum,
                     'mime_type': mimetypes.guess_type(file.name)[0] or 'application/octet-stream'})
    data['items'] = sorted(items.values(), key=lambda item: item['path'])
    block = '\n```json\n' + json.dumps(data, ensure_ascii=False, indent=2) + '\n```\n'
    output = before + START + block + END + after
    temp_name = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=folder, delete=False) as temp:
            temp_name = temp.name
            temp.write(output)
        if manifest.exists():
            os.chmod(temp_name, manifest.stat().st_mode & 0o777)
        else:
            os.chmod(temp_name, 0o644)
        os.replace(temp_name, manifest)
    finally:
        if temp_name and os.path.exists(temp_name):
            os.unlink(temp_name)
    return len(data['items'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    args = parser.parse_args()
    try:
        count = inventory(args.folder)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        parser.exit(1, f'Inventory failed: {exc}\n')
    print(f'Updated {args.folder / "MEDIA.md"}: {count} entries; no transfers performed.')


if __name__ == '__main__':
    main()
