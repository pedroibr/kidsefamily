#!/usr/bin/env python3
"""Run a command with one named local token as an environment variable."""
import argparse
import os
import re
import subprocess
import sys
from credentials_setup import credential_path, read_credentials


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('name')
    parser.add_argument('variable')
    parser.add_argument('command', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ['--'] else args.command
    if not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', args.variable) or not command:
        parser.exit(2, 'Provide a valid environment variable and a command after --.\n')
    try:
        item = read_credentials(credential_path(), args.name)
        if item is None:
            token = os.environ.get(args.variable, '')
            if not token:
                raise ValueError('Named token and explicitly requested environment variable are both missing')
        elif item.get('type') in ('openai', 'token') and item.get('api_key'):
            token = item['api_key']
        else:
            raise ValueError('Named local token has the wrong type')
        environment = os.environ.copy()
        environment[args.variable] = token
        completed = subprocess.run(command, env=environment, check=False)
    except (ValueError, OSError) as exc:
        parser.exit(1, f'Unable to run command: {exc}\n')
    raise SystemExit(completed.returncode)


if __name__ == '__main__':
    main()
