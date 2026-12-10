"""Closed equals invocation compatibility; zero Java/Mindustry method credit."""
import argparse
import json
from pathlib import Path

from mindustry_port.object_reference_cohorts import render_equals_cohort

ROOT=Path(__file__).resolve().parents[2]
PROJECT=ROOT/'godot-mindustry'
REGISTRY=PROJECT/'src/generated/source_symbol_registry.json'
KEY='java_equals_dispatch.generated_admission'


def record():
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


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--verify',action='store_true');args=parser.parse_args()
    assert (PROJECT/'src/generated/value_dispatch/JavaEqualsCohort.gd').read_text(encoding='utf8')==render_equals_cohort(PROJECT)
    original=REGISTRY.read_text(encoding='utf8');data=json.loads(original);expected=record()
    if KEY in data['symbols']:
        assert data['symbols'][KEY]==expected,'refuse to overwrite existing owner'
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
