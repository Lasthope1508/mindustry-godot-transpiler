"""N3019 source static-nested SetI; caller-local verification, batch pending.

Six FREE checks completed before allocation; no twin owner or old nested stub.
Source constructor/field prerequisites earn no method credit.
"""
import argparse
import json
from pathlib import Path

from mindustry_port import source_symbols, source_ssot
from mindustry_port.emitter import _set_i_nested_resources
from mindustry_port.java_ast import parse_java_file
from register_c08_l_var_generated_receiver import preserve_json

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
G = GODOT / 'src/generated'
JAVA = 'core/src/mindustry/logic/LExecutor.java'
QUALIFIED = 'mindustry.logic.LExecutor.SetI'
OWNER = 'LExecutor.SetI.java_method_run_0'
PROOF = '/root/C08LExecutorSetIRunProof.get_proof_state'
TESTS = ['test_c08_l_executor_set_i_run']
KEY = 'source_l_executor_set_i_run.generated_receiver'
RULE = ('Actual source-qualified static nested receiver; source from/to null defaults and zeroarg/two-reference '
        'constructor. Read current to.constant first: null to THROW before invocation, constant skips even null from. '
        'Otherwise invoke virtual same to.set(current from) exactly once and propagate same THROW completion/Throwable '
        'without rollback. Normal source void returns NORMAL_VOID. exec is unused; source-valid null is accepted. '
        'No enclosing LExecutor loop/load/lifecycle or full Throwable behavior acceptance.')


def records():
    path = ROOT / 'mindustry-upstream' / JAVA
    source = path.read_text(encoding='utf8')
    parsed = parse_java_file(path, ROOT / 'mindustry-upstream/core/src')
    parsed['_source_text'] = source
    assert len(_set_i_nested_resources(parsed, parsed['types'][0])) == 1
    selected = next(inner for inner in parsed['types'][0]['inner_classes'] if inner['name'] == 'SetI')
    common = dict(status='source-backed', source_slice='N3019', java_source=JAVA,
                  tests=TESTS, runtime_proof=PROOF, rule=RULE)
    symbol = dict(common, java_method='LExecutor.SetI.run(LExecutor exec)',
        java_expr='if(!to.constant) to.set(from);', godot_owner=OWNER, generated_owner=OWNER,
        godot_symbol=KEY, source_method_credit=1, planned_source_method_credit=1,
        receiver_state_schema='source_l_executor_set_i_receiver',
        generated_binding=dict(resource='res://src/generated/classes/mindustry/logic/LExecutor/SetI.gd',
            java_qualified_name=QUALIFIED, java_enclosing_type='mindustry.logic.LExecutor',
            implements=['mindustry.logic.LExecutor.LInstruction'], method='java_method_run_0', source_method='run',
            source_index=0, source_params=[dict(name='exec', type='LExecutor', varargs=False)],
            source_return_type='void', return_type='Variant', static=False,
            fields={'from': 'Object', 'to': 'Object'}, reference_field_types={'LVar': 'Object'},
            completion_transport={'resource': 'res://src/runtime/JavaCompletion.gd',
                                  'normal': 'NORMAL_VOID', 'abrupt': 'THROW'},
            implicit_noarg_constructor=False,
            constructor={'kind': 'source_overloads_array',
                         'source_overloads': selected['constructors']},
            constructor_overloads=[dict(source_index=0, params=['from', 'to'], visibility='public'),
                                   dict(source_index=1, params=[], visibility='package-private')],
            constructor_host_abi='_init(_args:Array=[]); explicit zero or two source arguments only'),
        source_parameter_semantics={'exec': {'nullable': True, 'used': False}},
        generated_completion_contract=dict(normal='NORMAL_VOID', abrupt='same THROW and Throwable identity',
            virtual_callee='LVar.java_method_set_14', caller_obligation='Propagate THROW before subsequent source statements'),
        generated_adapter_temporaries={'_java_to_completion': 'Checked first source field receiver, no persistent state.',
                                      '_java_set_completion': 'Single virtual source invocation result, no persistent state.'})
    symbols = {KEY: symbol}
    keys = {}
    for name in ['from', 'to']:
        key = 'source_l_executor_set_i_receiver.' + name
        symbols[key] = dict(common, java_method='LExecutor.SetI (constructor/field prerequisite)',
                            java_expr='public LVar from, to;', godot_owner='LExecutor.SetI.' + name,
                            generated_owner='LExecutor.SetI.' + name, godot_symbol=key, source_method_credit=0)
        keys[name] = dict(type='Object', status='source-backed', java_source=JAVA,
                         java_expr='public LVar from, to;', rule='Same nullable LVar reference; Java fresh default null.', used_by=[OWNER])
    key = 'source_l_executor_set_i_constructor.overloads'
    symbols[key] = dict(common, java_method='LExecutor.SetI(LVar from,LVar to); SetI()',
        java_expr='public SetI(LVar from, LVar to){\nthis.from = from;\nthis.to = to;\nSetI(){}',
        godot_owner='LExecutor.SetI._init', godot_symbol=key, source_method_credit=0)
    schema = dict(status='active', owner=OWNER, source_slice='N3019',
                  storage='actual generated nested receiver properties', keys=keys, runtime_proof=PROOF, rule=RULE)
    exact = ['public interface LInstruction{', 'void run(LExecutor exec);',
             'public static class SetI implements LInstruction{', 'public LVar from, to;',
             'public SetI(LVar from, LVar to){', 'this.from = from;', 'this.to = to;',
             'SetI(){}', 'public void run(LExecutor exec){', 'if(!to.constant) to.set(from);']
    assert all(x in source for x in exact)
    ledger = dict(status='done', java_source=JAVA, java_class=QUALIFIED,
        java_method='LExecutor.SetI.run(LExecutor exec)', godot_owner=OWNER,
        source_method_credit=1, planned_source_method_credit=1, prerequisite_method_credit=0,
        constructor_overloads=2, generated_fields=['from', 'to'], exact_exprs=exact,
        source_symbols=list(symbols), tests=TESTS, runtime_proof=PROOF, rule=RULE,
        deferred_exprs=['Local native/Java and affected/wiring verified; final batch mirror/full gate required before publication.',
            'Enclosing LExecutor.runOnce/load, LAssembler and application logic lifecycle remain open.',
            'Two source constructor overloads/fields are prerequisites with zero extra method credit.',
            'Host malformed argument/type assertions are binding preconditions, not source Java exceptions.',
            'Only participating completion-aware virtual overrides are supported; unexpected native errors must remain empty.',
            'NullPointerException identity skeleton only; full Throwable and catch/finally remain open.'])
    return symbols, schema, ledger


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    symbols, schema, ledger = records()
    entries = {'source_symbol_registry': ('symbols', symbols),
               'source_state_schema': ('schemas', {'source_l_executor_set_i_receiver': schema}),
               'source_slice_ledger': ('slices', {'N3019': ledger})}
    originals = {}
    missing = False
    for name, (root, additions) in entries.items():
        path = G / (name + '.json')
        original = path.read_text(encoding='utf8')
        values = json.loads(original)[root]
        for key, expected in additions.items():
            if args.verify:
                assert values.get(key) == expected, f'missing/drifted {key}'
            else:
                assert key not in values or values[key] == expected, f'refuse to overwrite {key}'
                missing = missing or key not in values
        originals[path] = (original, root)
    if not args.verify and missing:
        source_symbols.upsert_source_symbols(GODOT, symbols)
        source_symbols.upsert_source_state_schema(GODOT, 'source_l_executor_set_i_receiver', schema)
        source_symbols.upsert_source_slice(GODOT, 'N3019', ledger)
        manifest = json.loads((G / 'source_ssot_modules.json').read_text(encoding='utf8'))
        for name, entry in manifest['modules'].items():
            if entry.get('canonical_module') in ('registry', 'slice_ledger', 'state_schema'):
                source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))
        for path, (original, root) in originals.items():
            preserve_json(path, original, root)
    print(json.dumps({'N3019': 'verified' if args.verify else 'registered', 'status': 'done', 'credit': 1}))


if __name__ == '__main__':
    main()
