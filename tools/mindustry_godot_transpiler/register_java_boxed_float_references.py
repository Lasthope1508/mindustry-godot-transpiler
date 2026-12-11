"""Selected JDK constructors/equals prerequisite; zero Mindustry method credit."""
import argparse
import json
from pathlib import Path

from mindustry_port.boxed_float_references import source_authority, validate_runtime_adapters

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / 'godot-mindustry'
REGISTRY = PROJECT / 'src/generated/source_symbol_registry.json'


def records():
    result = {}
    for name, authority in source_authority().items():
        owner = name + 'Reference'
        result['java_boxed_' + name.lower() + '_reference.generated_prerequisite'] = dict(
            status='generated', godot_owner=owner, godot_symbol=owner + '.java_invoke_equals__java_lang_Object',
            runtime_path='src/runtime/java_references/' + owner + '.gd', source_method_credit=0,
            java_expr='Selected OpenJDK17 ' + name + ' primitive constructors, private final value and type-specific canonical-bit equals(Object).',
            source_pin=dict(authority, artifact='Microsoft OpenJDK 17.0.19.10-hotspot lib/src.zip',
                            fixture='tools/mindustry_godot_transpiler/fixtures/jdk17_selected_float_references/' + name + '.java'),
            tests=['test_java_boxed_float_references', 'test_java_equals_admission'],
            runtime_proof='/root/JavaBoxedFloatReferencesNativeProof',
            generated_adapter_state={
                '_value': 'Physical native float stores source private-final ' + ('double' if name == 'Double' else 'float') + ' value. Float is narrowed to binary32 before assignment; no supported mutator.',
                '_constructed': 'Physical successful-construction invariant; false for raw zeroarg allocation. Supported construction can succeed once only.',
                '_selected_descriptor': 'Exact validated source constructor descriptor retained for inspection; a tag alone never admits a reference.',
                'RESOURCE': 'Exact physical adapter script path.',
                'JAVA_QUALIFIED_NAME': 'Source identity metadata only.',
                'JAVA_SOURCE_SUPERCLASS': 'Source Number ancestry only; physical RefCounted layout does not establish Number assignability or conversions.',
                'SOURCE_SHA256': 'Pinned full JDK source artifact identity; independent compiler authority validates fixtures and emitted adapter bytes.',
                'CONSTRUCTORS': 'Only the selected source primitive constructor descriptors.'},
            generated_adapter_api={
                'allocate_selected(descriptor, args)': 'Physical compiler-selected fresh allocation; Completion NORMAL_VALUE(reference) or infrastructure refusal, no cache or auto-boxing.',
                'construct_selected(descriptor, args)': 'Exact descriptor, arity and primitive guards before single final-value assignment; repeated construction refuses without mutation.',
                'adapter_is_constructed()': 'Exact Script and successful-construction state, plus Float binary32 invariant; used only after source/ancestry admission.',
                'adapter_selected_descriptor()': 'Read-only physical selected-overload inspection.',
                'adapter_payload_bytes_copy()': 'Fresh owned little-endian IEEE payload copy for physical inspection; not a fabricated Java byte-array method.',
                '_canonical_bits()': 'Source Double.doubleToLongBits or Float.floatToIntBits equality key: canonical NaN, distinct signed zero.',
                'java_invoke_equals__java_lang_Object(_args)': 'Selected source virtual equals on the same valid reference returns boolean Completion; rejects unsupported host ABI before comparison.'},
            generated_adapter_temporaries={key: 'Invocation-local physical transport; no new persistent Java state.' for key in
                ['descriptor', 'args', '_args', 'allocated_reference', 'result', 'value', 'narrowed', 'bytes', 'obj', 'dispatch', 'cohort']},
            generated_compiler_api={'render_allocation_call': 'Real Java ClassCreator AST and resolved primitive local type select exact overload before shared host numeric representation; unsupported implicit conversions/other expressions refuse.'},
            pending_domains=['Other JDK constructors and methods', 'Canonical Number runtime/hierarchy integration',
                             'String, Integer/Long/Boolean reference adapters', 'Actual Structs.eq, ConditionOp and live source callers'],
            acceptance_scope='Selected primitive construction/equality/reference transport only; no whole JDK/Number or gameplay completion claim.',
            rule='Source-valid calls through the reviewed ABI cannot reinitialize or mutate final payload; inspection returns copies. Raw host reflection is outside this ABI, not protected by underscores/digests. Final host subclasses and uninitialized exact scripts refuse. NaN raw sign/payload is not a portable promise; equality canonicalizes source NaNs. No VM-owned canonical class or existing method owner is replaced.')
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    validate_runtime_adapters(PROJECT)
    original = REGISTRY.read_text(encoding='utf8')
    data = json.loads(original)
    expected = records()
    missing = {}
    for key, value in expected.items():
        if key in data['symbols']:
            assert data['symbols'][key] == value, 'refuse to overwrite existing owner'
        else:
            assert not args.verify, 'selected boxed reference registration missing'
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
    print('Selected Double/Float reference metadata registered; zero Mindustry method credit.')


if __name__ == '__main__':
    main()
