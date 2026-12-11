"""Selected JDK scalar reference prerequisites, zero Mindustry method credit."""
import argparse
import json
from pathlib import Path

from mindustry_port.scalar_references import source_authority, validate_runtime_adapters

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / 'godot-mindustry'
REGISTRY = PROJECT / 'src/generated/source_symbol_registry.json'


def records():
    result = {}
    for name, authority in source_authority().items():
        owner = name + 'Reference'
        result['java_scalar_' + name.lower() + '_reference.generated_prerequisite'] = dict(
            status='generated', godot_owner=owner, godot_symbol=owner + '.java_invoke_equals__java_lang_Object',
            runtime_path='src/runtime/java_references/' + owner + '.gd', source_method_credit=0,
            java_expr='Selected OpenJDK17 ' + name + ' primitive constructor, private final value, source getter and type-specific equals(Object).',
            source_pin=dict(authority, artifact='Microsoft OpenJDK 17.0.19.10-hotspot lib/src.zip',
                fixture='tools/mindustry_godot_transpiler/fixtures/jdk17_selected_scalar_references/' + name + '.java'),
            tests=['test_java_scalar_references', 'test_java_equals_admission'],
            runtime_proof='/root/JavaScalarReferencesNativeProof',
            generated_adapter_state={
                '_value': 'Physical exact signed32, signed64 or strict bool storage for the source private-final value. Raw unconstructed defaults do not establish a source object.',
                '_constructed': 'Successful one-time source construction invariant; false for raw physical zeroarg allocation.',
                '_selected_descriptor': 'Exact validated source constructor descriptor; not a caller-controlled admission marker.',
                'RESOURCE': 'Exact physical selected reference script.',
                'JAVA_QUALIFIED_NAME': 'Source class metadata only, never admission authority.',
                'JAVA_SOURCE_SUPERCLASS': 'Source ancestry only; physical RefCounted does not implement Number assignability or conversions.',
                'SOURCE_SHA256': 'Independent full pinned source artifact identity.',
                'CONSTRUCTOR': 'Only the selected primitive source constructor descriptor.'},
            generated_adapter_api={
                'allocate_selected(descriptor, args)': 'Compiler-selected fresh allocation returns NORMAL_VALUE(actual reference) or separate infrastructure refusal; no boxing cache.',
                'construct_selected(descriptor, args)': 'Strict descriptor/arity/primitive and int32 range checks precede a single final-value assignment. Reinitialization refuses unchanged.',
                'adapter_is_constructed()': 'Exact Script plus successful construction and source value-range invariant, after loaded/disk source authority checks.',
                'adapter_selected_descriptor()': 'Physical read-only overload observation.',
                'adapter_payload_bytes_copy()': 'Fresh little-endian physical signed32/signed64 byte copy or one strict bool byte; not an invented source Java array method.',
                'java_invoke_' + authority['selected_getter'].split('(')[0] + '__(_args)': 'Exact selected source getter returns NORMAL_VALUE(int/long/bool); invalid physical arity/construction refuses.',
                'java_invoke_equals__java_lang_Object(_args)': 'Source instance check, left-value read then selected right getter, source boolean Completion; unsupported host references refuse before effects.'},
            generated_adapter_temporaries={key: 'Invocation-local physical transport; no new persistent source state.' for key in
                ['descriptor', 'args', '_args', 'allocated_reference', 'result', 'value', 'bytes', 'obj', 'dispatch', 'cohort', 'left_value', 'other_value']},
            generated_compiler_api={'render_allocation_call': 'Real Java ClassCreator AST and exact resolved source primitive local determine the constructor; int/long never inferred from the shared host TYPE_INT.'},
            pending_domains=['Other constructors, numeric conversions, methods and boxing caches',
                'Canonical Number hierarchy/runtime integration', 'String reference construction/equals',
                'Actual Structs.eq, ConditionOp and real source callers'],
            acceptance_scope='Selected Integer/Long/Boolean constructor/getter/equals and actual LVar reference transport only; zero extra source credit.',
            rule='Source-valid ABI calls cannot mutate/reinitialize private-final payload. Defensive physical inspection returns copies. Raw host reflection is outside this ABI; underscores and source hashes do not claim JVM security. Unknown references, unconstructed exact scripts and host final subclasses refuse. No competing VM-owned Number implementation, implicit widening, truthiness, float conversion of long, or arbitrary Object domain is introduced.')
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    validate_runtime_adapters(PROJECT)
    original = REGISTRY.read_text(encoding='utf8')
    data = json.loads(original)
    missing = {}
    for key, value in records().items():
        if key in data['symbols']:
            assert data['symbols'][key] == value, 'refuse to overwrite existing owner'
        else:
            assert not args.verify, 'scalar reference registration missing'
            missing[key] = value
    if missing:
        end = original.rfind('\n  },')
        assert end > 0
        extra = json.dumps(missing, ensure_ascii=False, indent=2)[2:-2]
        updated = original[:end] + ',\n' + '\n'.join('  ' + line for line in extra.splitlines()) + original[end:]
        parsed = json.loads(updated)
        for key, value in missing.items():
            assert parsed['symbols'].pop(key) == value
        assert parsed == data
        REGISTRY.write_text(updated, encoding='utf8', newline='\n')
    print('Selected Integer/Long/Boolean references registered; zero Mindustry method credit.')


if __name__ == '__main__':
    main()
