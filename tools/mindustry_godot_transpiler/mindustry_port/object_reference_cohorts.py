"""Independent reviewed default Object.equals cohort, not arbitrary enrollment.

The pinned compatibility body was derived from the pinned OpenJDK method and
proved separately. A new digest alone cannot authorize a changed body/class.
"""
import hashlib
from pathlib import Path
from .boxed_float_references import validate_runtime_adapters
from .scalar_references import validate_runtime_adapters as validate_scalar_adapters
from .string_references import validate_runtime_adapter as validate_string_adapter

RESOURCE = 'res://src/runtime/JavaObjectReference.gd'
REVIEWED_DIGEST = 'c4deee122cd8014f8f036dd54303070deee69b460852b52c02cf52ca37df52ac'


def render_equals_cohort(project: Path) -> str:
    raw = (project / RESOURCE.removeprefix('res://')).read_bytes().replace(b'\r\n', b'\n')
    if hashlib.sha256(raw).hexdigest() != REVIEWED_DIGEST:
        raise ValueError('default Object identity adapter differs from reviewed source')
    selected = validate_runtime_adapters(project)
    selected.update(validate_scalar_adapters(project))
    string_text = validate_string_adapter(project)
    lines = [
        '# Generated closed production Object.equals cohort; zero method credit.',
        '# New source-backed references require explicit reviewed enrollment.',
        'extends RefCounted', '',
        'const Reference = preload("' + RESOURCE + '")', '',
    ]
    aliases = []
    selected_items = list(zip(['DoubleRef', 'FloatRef', 'IntegerRef', 'LongRef', 'BooleanRef'], selected.items()))
    selected_items.append(('StringRef', ('src/runtime/java_references/StringReference.gd', string_text)))
    for name, (relative, text) in selected_items:
        lines.append('const ' + name + ' = preload("res://' + relative + '")')
        aliases.append((name, hashlib.sha256(text.encode('utf8')).hexdigest()))
    lines.extend([
        '', 'const ENTRIES := [{',
        '\t"script": Reference,',
        '\t"chain": [Reference],',
        '\t"chain_sha256": ["' + REVIEWED_DIGEST + '"],',
        '}',
    ])
    for alias, pin in aliases:
        lines[-1] += ', {'
        lines.extend(['\t"script": ' + alias + ',', '\t"chain": [' + alias + '],',
                      '\t"chain_sha256": ["' + pin + '"],',
                      '\t"construction_invariant": true,', '}'])
    lines[-1] += ']'
    return '\n'.join([*lines, ''])
