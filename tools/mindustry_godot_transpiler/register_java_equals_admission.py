"""Closed equals invocation compatibility; zero Java/Mindustry method credit."""
import argparse
import json
from pathlib import Path

from mindustry_port.object_reference_cohorts import render_equals_cohort

ROOT=Path(__file__).resolve().parents[2]
PROJECT=ROOT/'godot-mindustry'
REGISTRY=PROJECT/'src/generated/source_symbol_registry.json'
KEY='java_equals_dispatch.generated_admission'


def _base_record():
    return dict(status='generated',godot_owner='JavaEqualsDispatch',godot_symbol='JavaEqualsDispatch.invoke',
        runtime_path='src/runtime/JavaEqualsDispatch.gd',source_method_credit=0,
        java_expr='Compatibility boundary for virtual Object.equals(Object): exact admitted receiver/argument references and NORMAL_VALUE(boolean)/THROW transport.',
        tests=['test_java_equals_admission','test_java_object_reference'],
        runtime_proof='/root/JavaEqualsAdmissionNativeProof',
        production_enrolled_resources=['res://src/runtime/JavaObjectReference.gd'],
        generated_adapter_state={
            'Cohort.ENTRIES':'Immutable compiler-derived exact Script/full-chain/source-digest entries, separate from proof witnesses.',
            'DESCRIPTOR':'Selected java.lang.Object.equals(java.lang.Object) source invocation descriptor.'},
        generated_adapter_api={
            'invoke(receiver: Object, obj: Variant)':'Null receiver produces source NPE. Unsupported receiver/argument refuses before effects. Then invokes canonical virtual equals on the same admitted receiver.',
            '_admitted(receiver: Object, entries: Array)':'Internal exact loaded Script ancestry plus loaded/disk CRLF-to-LF source hash check; no marker or reflection admission.',
            '_validate_result(result: Variant)':'Exact Completion/refusal identity; NORMAL_VALUE must contain boolean; THROW requires trusted Throwable ancestry. Propagates existing carrier unchanged.'},
        generated_adapter_temporaries={name:'Invocation-local compatibility data; no persistent Java state.' for name in
            ['receiver','obj','entries','actual','entry','current','index','loaded','disk','result']},
        pending_domains=['Production String and boxed references','Source subclass equals implementations and reviewed enrollment',
                        'Full Java Object domain','Structs.eq, ConditionOp and real generated callers'],
        acceptance_scope='Closed default Object base invocation and negative native witnesses; neither arbitrary Java equality nor completed ConditionOp.',
        rule='Unknown legacy/canonical subclasses and reference arguments refuse before getter effects. Same-source-body/hash authority comes from independent reviewed adapter pin. Actual source-null is Java THROW; malformed result/unsupported host ABI is infrastructure refusal, never false or source catch input.')


def _float_record():
    value = _base_record()
    value['production_enrolled_resources'] += [
        'res://src/runtime/java_references/DoubleReference.gd',
        'res://src/runtime/java_references/FloatReference.gd']
    value['generated_adapter_state']['construction_invariant'] = 'Compiler-selected wrapper entries additionally require completed exact-script source construction for both operands; base Object has no payload invariant.'
    value['generated_adapter_api']['_admitted(receiver: Object, entries: Array)'] += ' Selected Double/Float additionally require their registered construction invariant after source admission.'
    value['pending_domains'][0] = 'Production String, Integer/Long/Boolean and other boxed references'
    value['acceptance_scope'] = 'Closed default Object plus selected source-authoritative Double/Float reference invocation. No whole Number, arbitrary Java equality or completed ConditionOp.'
    value['rule'] += ' Double/Float source/adapter authority is independent of metadata hashes; uninitialized exact scripts and host derivatives are not admitted.'
    return value


def record():
    value = _float_record()
    value['production_enrolled_resources'] += [
        'res://src/runtime/java_references/IntegerReference.gd',
        'res://src/runtime/java_references/LongReference.gd',
        'res://src/runtime/java_references/BooleanReference.gd',
        'res://src/runtime/java_references/StringReference.gd']
    value['generated_adapter_state']['construction_invariant'] = 'All six compiler-selected wrapper entries require completed exact-script source construction for both operands; base Object has no payload invariant.'
    value['generated_adapter_api']['_admitted(receiver: Object, entries: Array)'] += ' Integer/Long/Boolean follow the same exact-script construction admission.'
    value['pending_domains'][0] = 'Other boxed references/operations and String methods beyond char[]/equals'
    value['acceptance_scope'] = 'Closed default Object and selected Double/Float/Integer/Long/Boolean/String reference invocation; no whole Number, arbitrary Java equality or completed ConditionOp.'
    value['rule'] += ' Scalar and String source constructors/getters/equals have separate independent authority; host primitive tags never choose an overload and native Godot String is not String storage.'
    return value


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--verify',action='store_true');args=parser.parse_args()
    assert (PROJECT/'src/generated/value_dispatch/JavaEqualsCohort.gd').read_text(encoding='utf8')==render_equals_cohort(PROJECT)
    original=REGISTRY.read_text(encoding='utf8');data=json.loads(original);expected=record()
    if KEY in data['symbols']:
        if data['symbols'][KEY] != expected:
            assert not args.verify and data['symbols'][KEY] in [_base_record(), _float_record()], 'refuse to overwrite unknown owner/version'
            marker = '    ' + json.dumps(KEY) + ': '
            start = original.index(marker) + len(marker)
            _, length = json.JSONDecoder().raw_decode(original[start:])
            replacement = json.dumps(expected, ensure_ascii=True, indent=2).replace('\n', '\n    ')
            updated = original[:start] + replacement + original[start + length:]
            parsed = json.loads(updated)
            assert parsed['symbols'][KEY] == expected
            parsed['symbols'][KEY] = data['symbols'][KEY]
            assert parsed == data, 'other registry entries must be preserved'
            REGISTRY.write_text(updated, encoding='utf8', newline='\n')
    else:
        assert not args.verify,'equals registration missing'
        end=original.rfind('\n  },');assert end>0
        extra=json.dumps({KEY:expected},ensure_ascii=False,indent=2)[2:-2]
        updated=original[:end]+',\n'+'\n'.join('  '+line for line in extra.splitlines())+original[end:]
        parsed=json.loads(updated);assert parsed['symbols'].pop(KEY)==expected and parsed==data
        REGISTRY.write_text(updated,encoding='utf8',newline='\n')
    print('Closed default Object.equals admission registered; source-method credit 0.')


if __name__=='__main__':
    main()
