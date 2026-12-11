"""Register the selected source-pinned String(char[]) prerequisite."""
import argparse
import json
from pathlib import Path

from mindustry_port.string_references import source_authority, validate_runtime_adapter

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / 'godot-mindustry'
REGISTRY = PROJECT / 'src/generated/source_symbol_registry.json'


def record():
    authority = source_authority()
    return {
        'java_string_reference.generated_prerequisite': {
            'status': 'generated',
            'godot_owner': 'StringReference',
            'godot_symbol': 'StringReference.java_invoke_equals__java_lang_Object',
            'runtime_path': 'src/runtime/java_references/StringReference.gd',
            'source_method_credit': 0,
            'java_expr': 'Selected OpenJDK17 String(char[]) construction, compact UTF-16/Latin1 storage profile, toCharArray copy and equals(Object).',
            'source_pin': dict(authority, artifact='Microsoft OpenJDK 17.0.19.10-hotspot lib/src.zip', fixture='tools/mindustry_godot_transpiler/fixtures/jdk17_selected_string_reference/String.java'),
            'tests': ['test_java_string_reference', 'test_java_equals_admission'],
            'runtime_proof': '/root/JavaStringReferenceNativeProof',
            'generated_adapter_state': {
                '_units': 'Owned UTF-16 code-unit Array copied from char[] at construction; no Unicode normalization.',
                '_payload': 'Owned compact Latin1 or little-endian UTF-16 bytes derived from _units; inspection is copied.',
                '_coder': 'Pinned compact-string profile: 0 when every unit <= 0xff, otherwise 1.',
                '_constructed': 'Successful one-time source construction invariant.',
                '_selected_descriptor': 'Exact validated source constructor descriptor.',
                'SOURCE_SHA256': 'Independent full pinned source artifact identity.'},
            'generated_adapter_api': {
                'allocate_selected(descriptor, args)': 'Fresh StringReference allocation; no interning or host String coercion.',
                'construct_selected(descriptor, args)': 'Strict char[] descriptor, arity and uint16 code-unit checks followed by defensive copy.',
                'adapter_payload_bytes_copy()': 'Fresh owned payload copy for physical inspection.',
                'java_invoke_toCharArray__(_args)': 'Returns a fresh Array of UTF-16 code units.',
                'java_invoke_equals__java_lang_Object(_args)': 'Source String type/coder/complete-payload equality; null and unsupported references are handled before comparison.'},
            'acceptance_scope': 'Selected String(char[]) construction, UTF-16 code-unit copy, toCharArray and equals only; zero extra source credit.',
            'rule': 'The adapter preserves exact code units including unpaired surrogates and NUL, pins one compact-string profile, never uses native Godot String as semantic storage, and never adds normalization or interning.'}}


def main():
    parser = argparse.ArgumentParser(); parser.add_argument('--verify', action='store_true'); args = parser.parse_args()
    validate_runtime_adapter(PROJECT)
    data = json.loads(REGISTRY.read_text(encoding='utf8'))
    key, value = next(iter(record().items()))
    if key in data['symbols']:
        assert data['symbols'][key] == value, 'refuse to overwrite existing owner'
    else:
        assert not args.verify, 'String reference registration missing'
        data['symbols'][key] = value
        REGISTRY.write_text(json.dumps(data, ensure_ascii=True, indent=2) + '\n', encoding='utf8', newline='\n')
    print('Selected String reference registered; zero Mindustry method credit.')


if __name__ == '__main__':
    main()
