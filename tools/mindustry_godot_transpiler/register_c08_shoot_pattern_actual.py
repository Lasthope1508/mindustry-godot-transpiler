"""N3021 actual ShootPattern receivers; local batch acceptance pending.

Root explicitly approves dependency/twin integration of N734's two-argument
body at zero duplicate credit. Preserve N734 and historical projection ABI.
The previously unclaimed three-argument entry has planned method credit one.
"""
import argparse
import json
from pathlib import Path
from mindustry_port import source_symbols, source_ssot
from mindustry_port.emitter import _script_text
from mindustry_port.java_ast import parse_java_file
from mindustry_port.java_signatures import selected_virtual_signature
from register_c08_l_var_generated_receiver import preserve_json

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
G = GODOT / 'src/generated'
JAVA = 'core/src/mindustry/entities/pattern/ShootPattern.java'
QUALIFIED = 'mindustry.entities.pattern.ShootPattern'
PROOF = '/root/C08ShootPatternActualProof.get_proof_state'
TESTS = ['test_c08_shoot_pattern_actual', 'test_generated_pattern_binding']
RULE = ('Actual source fields and signature-stable virtual overloads. Three-argument entry ignores '
        'barrelIncrementer and virtually dispatches same receiver two-argument overload without eager handler '
        'dereference. Base loop re-reads live shots/delays, rounds each Java float operation, invokes actual '
        'BulletHandler default and propagates identical THROW/Throwable without rollback. Source-valid empty '
        'loop with null handler is normal void; nonempty null handler throws at invocation. Historical '
        'java_method_* Dictionary projections remain byte-identical and are never actual source bindings.')


def records():
    path = ROOT / 'mindustry-upstream' / JAVA
    parsed = parse_java_file(path, ROOT / 'mindustry-upstream/core/src')
    parsed['_source_text'] = path.read_text(encoding='utf8')
    source_type = parsed['types'][0]
    emitted = _script_text(parsed, source_type)
    assert 'func java_invoke_shoot__int_BulletHandler(' in emitted
    common = dict(status='source-backed', source_slice='N3021', java_source=JAVA,
                  tests=TESTS, runtime_proof=PROOF, rule=RULE)
    symbols = {}
    owners = []
    for index in range(2):
        method = source_type['methods'][index]
        signature = selected_virtual_signature(QUALIFIED, method)
        owner = 'ShootPattern.' + signature['method']
        owners.append(owner)
        key = 'source_shoot_pattern_actual.' + ('shoot3' if index == 0 else 'shoot2')
        binding = dict(resource='res://src/generated/classes/mindustry/entities/pattern/ShootPattern.gd',
            java_qualified_name=QUALIFIED, java_enclosing_type='', dispatch_kind='java_signature_virtual',
            method=signature['method'], resolved_signature=signature, source_method='shoot', source_index=index,
            source_params=method['parameters'], source_modifiers=method['modifiers'],
            source_return_type='void', return_type='Variant', static=False,
            fields={'shots': 'int', 'firstShotDelay': 'float', 'shotDelay': 'float'},
            completion_transport=dict(resource='res://src/runtime/JavaCompletion.gd', normal='NORMAL_VOID', abrupt='THROW'),
            implicit_noarg_constructor=True)
        symbols[key] = dict(common, java_method='ShootPattern.shoot(' + ','.join(p['type'] + ' ' + p['name'] for p in method['parameters']) + ')',
            java_expr='shoot(totalShots, handler);' if index == 0 else 'handler.shoot(0, 0, 0, firstShotDelay + shotDelay * i);',
            godot_owner=owner, generated_owner=owner, godot_symbol=key, generated_binding=binding,
            receiver_state_schema='source_shoot_pattern_actual_receiver', source_method_credit=1 if index == 0 else 0,
            planned_source_method_credit=1 if index == 0 else 0,
            generated_adapter_temporaries={name: 'Ephemeral source expression or completion transport; no persistent state.' for name in
                (['_java_shoot_completion'] if index == 0 else ['_java_first_delay', '_java_shot_delay', '_java_product', '_java_delay', '_java_handler_completion', '_java_shoot_completion'])})
        if index == 1:
            symbols[key]['integration_of'] = 'N734'
    keys = {}
    for name,kind,expr in [('shots','int','public int shots = 1;'),('firstShotDelay','float','public float firstShotDelay = 0;'),('shotDelay','float','public float shotDelay = 0;')]:
        key = 'source_shoot_pattern_actual_receiver.' + name
        symbols[key] = dict(common, java_method='ShootPattern (field/implicit-constructor prerequisite)',
            java_expr=expr, godot_owner='ShootPattern.' + name, generated_owner='ShootPattern.' + name,
            godot_symbol=key, source_method_credit=0)
        keys[name] = dict(type=kind, status='source-backed', java_source=JAVA, java_expr=expr, used_by=owners,
                         rule='Actual persistent source field and fresh implicit-constructor default; no extra method credit.')
    schema = dict(status='active', owner='ShootPattern actual receiver', source_slice='N3021',
                  storage='actual generated receiver fields', keys=keys, runtime_proof=PROOF, rule=RULE)
    exact = ['public int shots = 1;', 'public float firstShotDelay = 0;', 'public float shotDelay = 0;',
        'public void shoot(int totalShots, BulletHandler handler, @Nullable Runnable barrelIncrementer){',
        'shoot(totalShots, handler);', 'public void shoot(int totalShots, BulletHandler handler){',
        'for(int i = 0; i < shots; i++){', 'handler.shoot(0, 0, 0, firstShotDelay + shotDelay * i);']
    assert all(x in parsed['_source_text'] for x in exact)
    ledger = dict(status='done', java_source=JAVA, java_class=QUALIFIED,
        java_method='ShootPattern.shoot(int totalShots,BulletHandler handler,Runnable barrelIncrementer); shoot(int totalShots,BulletHandler handler)',
        godot_owner='; '.join(owners), source_method_credit=1, planned_source_method_credit=1, integration_of='N734',
        prerequisite_method_credit=0, generated_fields=list(keys), exact_exprs=exact,
        source_symbols=list(symbols), tests=TESTS, runtime_proof=PROOF, rule=RULE,
        deferred_exprs=['Root-approved dependency/twin actual receiver integration of N734 two-argument body; zero duplicate credit.',
            'Only the previously unclaimed three-argument entry earns credit1; original N734 body earns zero duplicate credit.',
            'Legacy java_method_shoot_0/1 and flip/copy remain historical projections, not source completion bindings.',
            'Local native/Java and affected/wiring verified; final mirror/full gate required before publication.',
            'ShootSpread is owned separately by N3022; Weapon/VM Turret loops, Runnable behavior and actual clone/copy remain open.',
            'Source-valid int32/float32 field writes and participating completion-aware callback overrides only; host faults are not Java THROW.',
            'Throwable identity skeleton only; full Throwable/catch/finally remain open.'])
    return symbols, schema, ledger


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    symbols, schema, ledger = records()
    entries = {'source_symbol_registry': ('symbols', symbols),
               'source_state_schema': ('schemas', {'source_shoot_pattern_actual_receiver': schema}),
               'source_slice_ledger': ('slices', {'N3021': ledger})}
    originals = {};missing = False
    for name, (root, additions) in entries.items():
        path = G / (name + '.json');original = path.read_text(encoding='utf8');values = json.loads(original)[root]
        for key, expected in additions.items():
            if args.verify:
                assert values.get(key) == expected, f'missing/drifted {key}'
            else:
                assert key not in values or values[key] == expected, f'refuse to overwrite {key}'
                missing = missing or key not in values
        originals[path] = (original, root)
    if not args.verify and missing:
        source_symbols.upsert_source_symbols(GODOT, symbols)
        source_symbols.upsert_source_state_schema(GODOT, 'source_shoot_pattern_actual_receiver', schema)
        source_symbols.upsert_source_slice(GODOT, 'N3021', ledger)
        manifest = json.loads((G / 'source_ssot_modules.json').read_text(encoding='utf8'))
        for name, entry in manifest['modules'].items():
            if entry.get('canonical_module') in ('registry', 'slice_ledger', 'state_schema'):
                source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))
        for path, (original, root) in originals.items():preserve_json(path, original, root)
    print(json.dumps({'N3021': 'verified' if args.verify else 'registered', 'status': 'done', 'credit': 1}))


if __name__ == '__main__':
    main()
