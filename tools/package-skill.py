#!/usr/bin/env python3
"""Build/verify the small standalone Agent Skill archive deterministically."""
from pathlib import Path
import argparse, io, zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'ai-development-protocol'
TARGET = ROOT / 'downloads' / 'AI-Development-Protocol-Skill.zip'
FILES = ('LICENSE', 'SKILL.md', 'references/DEVELOPMENT_PROTOCOL.en.md', 'references/DEVELOPMENT_PROTOCOL.fr.md')

def package():
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path in FILES:
            info = zipfile.ZipInfo(f'ai-development-protocol/{path}', (2026, 12, 31, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, (SKILL / path).read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    return buffer.getvalue()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    expected = package()
    if args.check:
        if not TARGET.exists() or TARGET.read_bytes() != expected:
            raise SystemExit('Skill ZIP is stale; run python3 tools/package-skill.py')
        print('Skill ZIP matches the canonical package.')
    else:
        TARGET.parent.mkdir(exist_ok=True)
        TARGET.write_bytes(expected)
        print(f'{TARGET.relative_to(ROOT)}: {len(expected)} bytes')
