#!/usr/bin/env python3
"""Private, machine-local Knowledge Protocol credential references."""
import argparse
import configparser
import getpass
import os
from pathlib import Path
import re
import sys


def credential_path(home=None):
    return (Path(home) if home else Path.home()) / '.knowledge-protocol' / 'credentials'


def section_name(name):
    if not isinstance(name, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,127}', name):
        raise ValueError('Credential name must use letters, numbers, dots, underscores or hyphens')
    return 'credential:' + name


def read_credentials(path, name):
    if path.is_symlink():
        raise ValueError('Credentials file must not be a symlink')
    config = configparser.RawConfigParser(interpolation=None)
    if path.is_file():
        with path.open(encoding='utf-8') as f:
            config.read_file(f)
    section = section_name(name)
    return dict(config[section]) if config.has_section(section) else None


def save_credentials(path, name, values):
    allowed = {'type', 'access_key_id', 'secret_access_key', 'api_key'}
    if not values or set(values) - allowed or any(not isinstance(v, str) or not v or '\n' in v or '\r' in v for v in values.values()):
        raise ValueError('Invalid credential fields')
    if read_credentials(path, name) is not None:
        raise ValueError('Credential already exists; refusing to overwrite')
    parent = path.parent
    if parent.is_symlink():
        raise ValueError('Credentials directory must not be a symlink')
    parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    if os.name != 'nt':
        os.chmod(parent, 0o700)
    flags = os.O_WRONLY | os.O_CREAT | os.O_APPEND
    if hasattr(os, 'O_NOFOLLOW'):
        flags |= os.O_NOFOLLOW
    fd = os.open(path, flags, 0o600)
    with os.fdopen(fd, 'a', encoding='utf-8') as f:
        f.write('\n[' + section_name(name) + ']\n')
        for field, value in values.items():
            f.write(field + ' = ' + value + '\n')
    if os.name != 'nt':
        os.chmod(path, 0o600)


def request_consent(path, name):
    if not sys.stdin.isatty() or not sys.stderr.isatty():
        raise ValueError('Credencial local ausente. Execute em um terminal para configurar; não envie chaves no chat.')
    consent = input(f'Criar a credencial local "{name}" em {path}? [s/N] ').strip().lower()
    if consent not in ('s', 'sim', 'y', 'yes'):
        raise ValueError('Configuração de credenciais cancelada')


def get_or_configure(endpoint, bucket, client_factory):
    name = 'cloudflare-r2'
    path = credential_path()
    existing = read_credentials(path, name)
    if existing is None:
        key = os.environ.get('CLOUDFLARE_R2_ACCESS_KEY_ID', '')
        secret = os.environ.get('CLOUDFLARE_R2_SECRET_ACCESS_KEY', '')
        if bool(key) != bool(secret):
            raise ValueError('Only one R2 environment variable is configured; both are required')
        if key and secret:
            return key, secret
    if existing is None:
        print('Credencial R2 ausente. Peça ao responsável pelo bucket uma chave própria.', file=sys.stderr)
        request_consent(path, name)
        key = getpass.getpass('R2 Access Key ID (não aparece): ').strip()
        secret = getpass.getpass('R2 Secret Access Key (não aparece): ').strip()
        if not key or not secret:
            raise ValueError('Credenciais não podem ficar vazias')
        try:
            client_factory(key, secret).list_objects_v2(Bucket=bucket, MaxKeys=1)
        except Exception:
            raise ValueError('Não foi possível verificar acesso ao bucket; nenhuma credencial foi salva') from None
        existing = {'type': 'r2', 'access_key_id': key, 'secret_access_key': secret}
        save_credentials(path, name, existing)
        print('Credencial local configurada; leitura do bucket verificada.', file=sys.stderr)
    if existing.get('type') != 'r2' or not existing.get('access_key_id') or not existing.get('secret_access_key'):
        raise ValueError('A credencial indicada não é uma credencial R2 válida')
    return existing['access_key_id'], existing['secret_access_key']


def main():
    parser = argparse.ArgumentParser(description='Configurar credencial local sem mostrar o segredo.')
    parser.add_argument('name', help='Nome indicado no ENV.md')
    parser.add_argument('--type', choices=['openai', 'token'], required=True)
    args = parser.parse_args()
    try:
        path = credential_path()
        if read_credentials(path, args.name) is not None:
            raise ValueError('Credencial já existe; nenhuma alteração foi feita')
        request_consent(path, args.name)
        key = getpass.getpass('Chave secreta (não aparece): ').strip()
        save_credentials(path, args.name, {'type': args.type, 'api_key': key})
        print('Credencial local salva. O acesso ao serviço não foi testado.')
    except (ValueError, OSError, configparser.Error) as exc:
        parser.exit(1, f'Configuração não concluída: {exc}\n')


if __name__ == '__main__':
    main()
