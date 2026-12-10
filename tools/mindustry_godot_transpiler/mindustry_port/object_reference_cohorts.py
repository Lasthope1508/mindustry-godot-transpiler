"""Independent reviewed default Object.equals cohort, not arbitrary enrollment.

The pinned compatibility body was derived from the pinned OpenJDK method and
proved separately. A new digest alone cannot authorize a changed body/class.
"""
import hashlib
from pathlib import Path

RESOURCE = 'res://src/runtime/JavaObjectReference.gd'
REVIEWED_DIGEST = 'c4deee122cd8014f8f036dd54303070deee69b460852b52c02cf52ca37df52ac'


def render_equals_cohort(project: Path) -> str:
    raw = (project / RESOURCE.removeprefix('res://')).read_bytes().replace(b'\r\n', b'\n')
    if hashlib.sha256(raw).hexdigest() != REVIEWED_DIGEST:
        raise ValueError('default Object identity adapter differs from reviewed source')
    return '\n'.join([
        '# Generated closed production Object.equals cohort; zero method credit.',
        '# New source-backed references require explicit reviewed enrollment.',
        'extends RefCounted', '',
        'const Reference = preload("' + RESOURCE + '")', '',
        'const ENTRIES := [{',
        '\t"script": Reference,',
        '\t"chain": [Reference],',
        '\t"chain_sha256": ["' + REVIEWED_DIGEST + '"],',
        '}]', '',
    ])
