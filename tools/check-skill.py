#!/usr/bin/env python3
"""Verify that the Agent Skill ships the canonical protocol and license unchanged."""
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
skill = root / 'skills' / 'ai-development-protocol'
pairs = [(root / 'LICENSE', skill / 'LICENSE')]
for lang in ('en', 'fr'):
    name = f'DEVELOPMENT_PROTOCOL.{lang}.md'
    pairs.append((root / 'protocol' / name, skill / 'references' / name))
errors = [str(dst.relative_to(root)) for src, dst in pairs
          if not src.is_file() or not dst.is_file() or src.read_bytes() != dst.read_bytes()]
if errors:
    print('Skill references differ from canonical files:', *errors, sep='\n')
    sys.exit(1)
print('Agent Skill: both canonical references and MIT license match byte-for-byte.')
