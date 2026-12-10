"""Register additive LVar value/refusal ABI; ZERO new source-method credits.

N3014 retains obj()/num() source ownership. No N allocation or ledger update.
Production enrollment remains the guarded exact base, separately from witnesses.
"""
import argparse
import json
from pathlib import Path

from mindustry_port.java_signatures import selected_value_binding_contract, selected_virtual_signature
from mindustry_port.value_cohorts import RESOURCE, build_lvar_value_cohort, render_lvar_value_cohort

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / 'godot-mindustry'
REGISTRY = PROJECT / 'src/generated/source_symbol_registry.json'
JAVA = ROOT / 'mindustry-upstream/core/src/mindustry/logic/LVar.java'
PROOF = '/root/LVarValueDispatchNativeProof'
TESTS = ['test_lvar_value_selected_signatures', 'test_generated_value_binding',
         'test_java_infrastructure_failure', 'test_lvar_value_cohort',
         'test_lvar_value_dispatch', 'test_lvar_value_inheritance', 'test_lvar_value_registration']


def records():
    common = dict(status='generated', source_method_credit=0, tests=TESTS, runtime_proof=PROOF)
    result = {
        'java_infrastructure_failure.generated_transport': dict(common,
            godot_owner='JavaInfrastructureFailure', godot_symbol='JavaInfrastructureFailure',
            runtime_path='src/runtime/JavaInfrastructureFailure.gd',
            java_expr='Compatibility-only unsupported invocation infrastructure; neither a Java value nor Throwable or Completion kind.',
            generated_adapter_state={
                '_reason': 'Diagnostic failure reason, not source receiver state.',
                '_source_descriptor': 'Exact selected source-qualified invocation descriptor.'},
            generated_adapter_api={
                '_init(failure_reason: String, descriptor: String)': 'Allocate a separate infrastructure carrier.',
                'reason': 'Read diagnostic reason; no source exception classification.',
                'source_descriptor': 'Read selected source invocation identity.'},
            generated_adapter_temporaries={'failure_reason': 'diagnostic input', 'descriptor': 'selected source descriptor'},
            rule='Propagate the SAME exact carrier before source catch/Completion inspection or later source effects; no typed defaults, automatic host exception translation, or rollback.'),
        'lvar_value_dispatch.generated_compatibility': dict(common,
            godot_owner='LVarValueDispatch', godot_symbol='LVarValueDispatch',
            runtime_path='src/runtime/LVarValueDispatch.gd',
            java_expr='LVar.java obj()/num() virtual invocation compatibility boundary; JLS null receiver exception and same-receiver dispatch.',
            production_enrolled_resources=[RESOURCE],
            generated_adapter_state={'Cohort.METHODS': 'Derived per-source-method exact Script, full ancestry and source-digest authority. Not mutable source state.'},
            generated_adapter_api={
                'invoke_obj(receiver: Object)': 'Closed source obj descriptor; exact production cohort before getter effects.',
                'invoke_num(receiver: Object)': 'Closed source num descriptor; enrollment independent of obj.',
                '_invoke(receiver: Object, descriptor: String, methods: Dictionary)': 'Internal host helper used by fixed production entrypoints and separately pinned proof-only cohorts; caller-supplied tables grant no production enrollment.',
                '_validate_result(result: Variant, descriptor: String)': 'Exact Completion/refusal Script identity and supported Object/double payload categories; propagate real source THROW and infrastructure carrier unchanged.'},
            generated_adapter_temporaries={name: 'Invocation-local compatibility metadata; no persistent Java state.' for name in
                ['receiver','descriptor','methods','actual','admitted','entry','current','chain_matches','chain_hashes','index','expected','loaded_digest','disk_digest','result']},
            pending_domains=['Host primitive/String boxing and reference adapters', 'Production subclasses beyond exact LVar',
                             'Generated production caller lowering; canonical numi and other getters',
                             'Full Throwable behavior and Java catch/finally'],
            acceptance_scope='Base value ABI and pinned proof-only virtual/super/refusal graph; not ConditionOp, general subclass support, full Java Object domain, or completed gameplay.',
            rule='No has_method/inherited-reflection admission or receiver markers. Validate exact loaded Script chain and source/disk hashes of EVERY ancestor before effects; unknown/legacy-only descendants refuse. Existing typed legacy ABI and ownership remain unchanged.')}
    for name, index, expression in [('obj', 1, 'return isobj ? objval : null;'),
                                    ('num', 4, 'return isobj ? objval != null ? 1 : 0 : invalid(numval) ? 0 : numval;')]:
        contract = selected_value_binding_contract('mindustry.logic.LVar', index)
        source = contract['source_method']
        signature = selected_virtual_signature('mindustry.logic.LVar', source)
        owner = 'LVar.' + signature['method']
        key = 'source_l_var_' + name + '.generated_completion_bridge'
        result[key] = dict(common, godot_owner=owner, godot_symbol=key, generated_owner=owner,
            source_method_owner='source_l_var_' + name + '.generated_receiver',
            java_source='core/src/mindustry/logic/LVar.java', java_expr=expression,
            generated_binding=dict(resource=RESOURCE, java_qualified_name='mindustry.logic.LVar', java_enclosing_type='',
                dispatch_kind='java_signature_virtual', method=signature['method'], resolved_signature=signature,
                source_method=name, source_index=index, source_params=[], source_modifiers=['public'],
                source_return_type=source['return_type'], return_type='Variant', static=False,
                fields=contract['fields'], completion_transport=contract['completion_transport'],
                implicit_noarg_constructor=False, constructor=contract['constructor_binding']),
            rule='Additive direct same-receiver canonical body from guarded Java source. N3014 remains sole source-method owner; existing typed getter and constructor ABI unchanged. Generated callers enter through LVarValueDispatch; legacy numi remains its existing normal-only ABI.')
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    expected = records()
    cohort = build_lvar_value_cohort(PROJECT, JAVA)
    assert (PROJECT / 'src/generated/value_dispatch/LVarValueCohort.gd').read_text(encoding='utf8') == render_lvar_value_cohort(cohort)
    original = REGISTRY.read_text(encoding='utf8')
    data = json.loads(original)
    for name, index in [('obj', 1), ('num', 4)]:
        old = data['symbols']['source_l_var_' + name + '.generated_receiver']
        assert old['source_slice'] == 'N3014' and old['godot_owner'] == f'LVar.java_method_{name}_{index}'
    additions = {}
    for key, record in expected.items():
        if key in data['symbols']:
            assert data['symbols'][key] == record, 'refuse to overwrite existing ABI: ' + key
        else:
            assert not args.verify, 'missing ABI registration: ' + key
            additions[key] = record
    if additions:
        end = original.rfind('\n  },')
        assert end > 0
        extra = json.dumps(additions, ensure_ascii=False, indent=2)[2:-2]
        updated = original[:end] + ',\n' + '\n'.join('  ' + line for line in extra.splitlines()) + original[end:]
        parsed = json.loads(updated)
        for key in additions:
            assert parsed['symbols'].pop(key) == additions[key]
        assert parsed == data, 'unrelated registry changed'
        REGISTRY.write_text(updated, encoding='utf8', newline='\n')
    print('LVar canonical value/refusal ABI registered; 4 additive records, 0 new source methods; original N3014 owners preserved.')


if __name__ == '__main__':
    main()
