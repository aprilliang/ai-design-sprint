#!/usr/bin/env python3
"""Copy the complete skill without overwriting an existing installation."""
import argparse
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]

def install(host, project=None):
    base = Path(project).expanduser().resolve() if project else Path.home()
    target = base / ('.claude' if host == 'claude' else '.agents') / 'skills' / 'ai-design-sprint'
    source = ROOT / 'skills' / 'ai-design-sprint'
    if target.exists() or target.is_symlink():
        raise ValueError(f'Already installed: {target}. Back up or rename it before updating.')
    if source == target or source in target.parents:
        raise ValueError('Install outside the source skill.')
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, target, ignore=shutil.ignore_patterns('__pycache__', '.DS_Store', '*.pyc'))
    return target

def shadow_warning(host, project):
    if host == 'claude' and project:
        personal = Path.home() / '.claude/skills/ai-design-sprint/SKILL.md'
        if personal.is_file():
            return (f'Warning: personal skill exists at {personal}. Claude gives it priority '
                    'over a project install. Back up or rename the older copy, or explicitly '
                    'ask Claude to read the project SKILL.md by its full path.')
    return None

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('host', choices=['claude', 'codex'])
    parser.add_argument('--project', help='Install in this project; otherwise install for your user')
    args = parser.parse_args()
    try:
        print(f'Installed: {install(args.host, args.project)}')
        print('Open a new host session in your sprint working folder.')
        warning = shadow_warning(args.host, args.project)
        if warning:
            print(warning)
    except (ValueError, OSError) as error:
        parser.exit(1, f'{error}\n')
