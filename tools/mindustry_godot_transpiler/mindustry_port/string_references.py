"""Source-pinned UTF-16 String(char[]) prerequisite; zero method credit."""
import hashlib
from pathlib import Path

SOURCE_SHA256 = '06b3373be9643b9711acb19845164b30b00f3558f8f2775b685b634d755f25bd'
CONSTRUCTOR = 'java.lang.String.<init>(char[])'
GETTER = 'toCharArray'


def source_authority():
    return {
        'java_class': 'java.lang.String',
        'java_superclass': 'java.lang.Object',
        'final': True,
        'constructors': ['([C)'],
        'selected_getter': GETTER + '()',
        'source_sha256': SOURCE_SHA256,
        'source_path': 'java.base/java/lang/String.java',
        'field': 'private final byte[] value; private final byte coder;',
        'physical_layout': 'RefCounted UTF-16 code-unit adapter with pinned compact-string profile',
        'claims_full_string_implementation': False,
    }


def validate_authority(authority):
    if authority != source_authority():
        raise ValueError('selected String differs from reviewed source authority')


def _validate_source(project):
    path = Path(project).parent / 'tools/mindustry_godot_transpiler/fixtures/jdk17_selected_string_reference/String.java'
    raw = path.read_bytes().replace(b'\r\n', b'\n')
    if hashlib.sha256(raw).hexdigest() != SOURCE_SHA256:
        raise ValueError('String differs from reviewed source authority')


def render_adapter(project):
    _validate_source(project)
    return (Path(project) / 'src/runtime/java_references/StringReference.gd').read_text(encoding='utf8')


def validate_runtime_adapter(project):
    _validate_source(project)
    path = Path(project) / 'src/runtime/java_references/StringReference.gd'
    if not path.is_file():
        raise ValueError('StringReference.gd missing')
    return path.read_text(encoding='utf8')
