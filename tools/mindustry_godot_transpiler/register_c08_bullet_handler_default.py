"""N3020 actual source interface/default virtual dispatch, zero new credit.

Root explicitly approves dependency/twin integration of N734's default
callback body. Preserve N734's helper, method credit and legacy wrappers.
"""
import argparse
import json
from pathlib import Path
from mindustry_port import source_symbols, source_ssot
from mindustry_port.emitter import _bullet_handler_nested_resources
from mindustry_port.java_ast import parse_java_file
from register_c08_l_var_generated_receiver import preserve_json

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
G = GODOT / 'src/generated'
JAVA = 'core/src/mindustry/entities/pattern/ShootPattern.java'
QUALIFIED = 'mindustry.entities.pattern.ShootPattern.BulletHandler'
KEY = 'source_bullet_handler_default.generated_receiver'
METHOD = 'java_invoke_shoot__float_float_float_float'
OWNER = 'ShootPattern.BulletHandler.' + METHOD
PROOF = '/root/C08BulletHandlerDefaultProof.get_proof_state'
RULE = ('Actual abstract source interface: default four source float arguments dispatch on the same '
        'receiver exactly once to virtual five-argument overload with null Mover. Explicit NORMAL_VOID '
        'or identical THROW completion/Throwable, retaining callback effects. Abstract declaration and '
        'inspection loading have no allocation or extra method credit. Not ShootPattern/Weapon loop closure.')


def records():
    path = ROOT / 'mindustry-upstream' / JAVA
    parsed = parse_java_file(path, ROOT / 'mindustry-upstream/core/src')
    parsed['_source_text'] = path.read_text(encoding='utf8')
    resources = _bullet_handler_nested_resources(parsed, parsed['types'][0])
    assert len(resources) == 1
    _, text, _ = resources[0]
    metadata = {line.split(' := ', 1)[0].removeprefix('const '): json.loads(line.split(' := ', 1)[1])
                for line in text.splitlines() if line.startswith('const JAVA_')}
    methods = metadata['JAVA_METHODS']
    common = dict(status='source-backed', source_slice='N3020', java_source=JAVA,
                  tests=['test_c08_bullet_handler_default'], runtime_proof=PROOF, rule=RULE)
    binding = dict(resource='res://src/generated/classes/mindustry/entities/pattern/ShootPattern/BulletHandler.gd',
        java_qualified_name=QUALIFIED, java_enclosing_type='mindustry.entities.pattern.ShootPattern',
        dispatch_kind='java_signature_virtual', method=METHOD,
        resolved_signature=metadata['JAVA_RESOLVED_SIGNATURES'][0], source_method='shoot', source_index=0,
        source_params=methods[0]['parameters'], source_modifiers=methods[0]['modifiers'],
        source_return_type='void', return_type='Variant', static=False, fields={},
        completion_transport=dict(resource='res://src/runtime/JavaCompletion.gd', normal='NORMAL_VOID', abrupt='THROW'),
        implicit_noarg_constructor=False, constructor=dict(kind='interface_abstract', abstract_source_indices=[1]))
    symbols = {KEY: dict(common, java_method='ShootPattern.BulletHandler.shoot(float x,float y,float rotation,float delay)',
        java_expr='shoot(x, y, rotation, delay, null);', godot_owner=OWNER, generated_owner=OWNER,
        godot_symbol=KEY, generated_binding=binding, source_method_credit=0, integration_of='N734',
        generated_adapter_temporaries={'_java_shoot_completion': 'Single source virtual invocation completion, no persistent state.'})}
    abstract_key = 'source_bullet_handler_abstract.shoot_declaration'
    symbols[abstract_key] = dict(common, java_method='ShootPattern.BulletHandler.shoot(float x,float y,float rotation,float delay,Mover move)',
        java_expr='void shoot(float x, float y, float rotation, float delay, Mover move);',
        godot_owner='ShootPattern.BulletHandler.java_invoke_shoot__float_float_float_float_Mover',
        godot_symbol=abstract_key, source_method_credit=0, declaration_only=True)
    ledger = dict(status='in-progress', java_source=JAVA, java_class=QUALIFIED,
        java_method='ShootPattern.BulletHandler.shoot(float x,float y,float rotation,float delay)',
        godot_owner=OWNER, source_method_credit=0, integration_of='N734',
        exact_exprs=['public interface BulletHandler{',
                    'default void shoot(float x, float y, float rotation, float delay){',
                    'shoot(x, y, rotation, delay, null);',
                    'void shoot(float x, float y, float rotation, float delay, Mover move);'],
        source_symbols=list(symbols), tests=['test_c08_bullet_handler_default'], runtime_proof=PROOF, rule=RULE,
        deferred_exprs=['Root-approved dependency/twin integration of N734 default callback body; preserve original owner and credit.',
            'Actual native GUI/MCP, Java differential, affected/wiring and final batch gate required before acceptance.',
            'Abstract five-argument method is a declaration only, not an implemented method credit.',
            'SourceGeneratedClassRuntime skips abstract inspection allocation; no live implementer selection is claimed.',
            'Host argument assertions are ABI preconditions; full Throwable/catch/finally and shooting/game loops remain open.'])
    assert all(value in parsed['_source_text'] for value in ledger['exact_exprs'])
    return symbols, ledger


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    symbols, ledger = records()
    entries = {'source_symbol_registry': ('symbols', symbols), 'source_slice_ledger': ('slices', {'N3020': ledger})}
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
        source_symbols.upsert_source_slice(GODOT, 'N3020', ledger)
        manifest = json.loads((G / 'source_ssot_modules.json').read_text(encoding='utf8'))
        for name, entry in manifest['modules'].items():
            if entry.get('canonical_module') in ('registry', 'slice_ledger'):
                source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))
        for path, (original, root) in originals.items():
            preserve_json(path, original, root)
    print(json.dumps({'N3020': 'verified' if args.verify else 'registered', 'status': 'in-progress', 'credit': 0}))


if __name__ == '__main__':
    main()
