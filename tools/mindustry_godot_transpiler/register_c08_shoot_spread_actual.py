"""N3022 actual ShootSpread, own metadata and inherited source fields.

Root approves suppressing only the old local unimplemented java_method_shoot_1
stub when inheritance activates. Its AST index remains1; inherited historical
base projection is compatibility-only and earns no Spread method credit.
"""
import argparse
import json
from pathlib import Path
from mindustry_port import source_symbols, source_ssot
from mindustry_port.emitter import _script_text
from mindustry_port.java_ast import parse_java_file
from mindustry_port.java_signatures import selected_virtual_signature, selected_inherited_metadata_contract
from register_c08_l_var_generated_receiver import preserve_json

ROOT=Path(__file__).resolve().parents[2]
GODOT=ROOT/'godot-mindustry'
G=GODOT/'src/generated'
JAVA='core/src/mindustry/entities/pattern/ShootSpread.java'
QUALIFIED='mindustry.entities.pattern.ShootSpread'
RESOURCE='res://src/generated/classes/mindustry/entities/pattern/ShootSpread.gd'
PROOF='/root/C08ShootSpreadActualProof.get_proof_state'
TESTS=['test_c08_shoot_spread_actual','test_generated_inherited_binding']
RULE=('Actual ShootSpread extends actual ShootPattern with inherited shots/delays and own spread=5f. '
      'Source zeroarg/twoarg constructors retain base initialization. Static circle allocates lexical '
      'ShootSpread with points and float32(360f/float32(points)); zero yields positive infinity. '
      'Virtual source shoot3 uses live fields and separately rounded float32 operations, then actual '
      'virtual handler4. Same THROW/Throwable propagates without rollback. Own source-qualified metadata '
      'container avoids inherited constant shadowing; no inherited metadata fallback. Inherited historical '
      'Dictionary projections are compatibility only, not source Spread bindings.')


def records():
    path=ROOT/'mindustry-upstream'/JAVA
    parsed=parse_java_file(path,ROOT/'mindustry-upstream/core/src');parsed['_source_text']=path.read_text(encoding='utf8')
    source_type=parsed['types'][0];text=_script_text(parsed,source_type)
    inherited=selected_inherited_metadata_contract(RESOURCE)
    assert inherited['container'] in text
    common=dict(status='source-backed',source_slice='N3022',java_source=JAVA,tests=TESTS,runtime_proof=PROOF,rule=RULE)
    symbols={};owners=[]
    for index in range(2):
        method=source_type['methods'][index]
        physical='java_method_circle_0' if index==0 else selected_virtual_signature(QUALIFIED,method)['method']
        owner='ShootSpread.'+physical;owners.append(owner);key='source_shoot_spread_actual.'+method['name']
        binding=dict(resource=RESOURCE,metadata_container=inherited['container'],base_resource=inherited['base_resource'],
            base_binding_symbol=inherited['base_binding_symbol'],inherited_fields=inherited['fields'],
            java_qualified_name=QUALIFIED,java_enclosing_type='',method=physical,source_method=method['name'],
            source_index=index,source_params=method['parameters'],source_modifiers=method['modifiers'],
            source_return_type=method['return_type'] or 'void',return_type='Variant',static=index==0,
            fields={'spread':'float'},implicit_noarg_constructor=False,
            constructor=dict(kind='source_overloads_array',source_overloads=source_type['constructors']))
        if index==1:
            binding.update(dispatch_kind='java_signature_virtual',resolved_signature=selected_virtual_signature(QUALIFIED,method),
                completion_transport=dict(resource='res://src/runtime/JavaCompletion.gd',normal='NORMAL_VOID',abrupt='THROW'))
        symbols[key]=dict(common,java_method='ShootSpread.'+method['name']+'('+','.join(p['type']+' '+p['name'] for p in method['parameters'])+')',
            java_expr='return new ShootSpread(points, 360f / points);' if index==0 else 'handler.shoot(0, 0, angleOffset, firstShotDelay + shotDelay * i);',
            godot_owner=owner,generated_owner=owner,godot_symbol=key,generated_binding=binding,
            receiver_state_schema='source_shoot_spread_actual_receiver',source_method_credit=0,planned_source_method_credit=1,
            generated_adapter_temporaries={name:'Ephemeral Java expression or completion transport, no persistent state.' for name in
                (['_java_points_float','_java_spread'] if index==0 else ['_java_left','_java_shots_minus_one','_java_right_product','_java_right','_java_first_delay','_java_shot_delay','_java_product','_java_delay','_java_handler_completion','_java_shoot_completion'])})
        if index==1:
            symbols[key]['legacy_compatibility']=dict(removed_local_unimplemented_stub='java_method_shoot_1',
                inherited_projection_owner='ShootPattern.java_method_shoot_1',role='Historical projection only; not actual source overload or method credit.')
    key='source_shoot_spread_actual_receiver.spread'
    symbols[key]=dict(common,java_method='ShootSpread (source field/constructor prerequisite)',java_expr='public float spread = 5f;',
        godot_owner='ShootSpread.spread',generated_owner='ShootSpread.spread',godot_symbol=key,source_method_credit=0)
    key='source_shoot_spread_actual_constructor.overloads'
    symbols[key]=dict(common,java_method='ShootSpread(int shots,float spread); ShootSpread()',
        java_expr='public ShootSpread(int shots, float spread){\nthis.shots = shots;\nthis.spread = spread;',
        godot_owner='ShootSpread._init',godot_symbol=key,source_method_credit=0)
    schema=dict(status='active',owner=owners[1],source_slice='N3022',storage='actual generated subclass field',
        inherited_schema='source_shoot_pattern_actual_receiver',keys={'spread':dict(type='float',status='source-backed',java_source=JAVA,
            java_expr='public float spread = 5f;',used_by=owners,rule='Source float32 own field/default; source constructor assignment; inherited fields retain base authority.')},
        runtime_proof=PROOF,rule=RULE)
    exact=['public class ShootSpread extends ShootPattern{','public float spread = 5f;',
        'public ShootSpread(int shots, float spread){','this.shots = shots;','this.spread = spread;','public ShootSpread(){',
        'public static ShootSpread circle(int points){','return new ShootSpread(points, 360f / points);',
        'public void shoot(int totalShots, BulletHandler handler, @Nullable Runnable barrelIncrementer){',
        'for(int i = 0; i < shots; i++){','float angleOffset = i * spread - (shots - 1) * spread / 2f;',
        'handler.shoot(0, 0, angleOffset, firstShotDelay + shotDelay * i);']
    assert all(x in parsed['_source_text'] for x in exact)
    ledger=dict(status='in-progress',java_source=JAVA,java_class=QUALIFIED,
        java_method='ShootSpread.circle(int points); shoot(int totalShots,BulletHandler handler,Runnable barrelIncrementer)',
        godot_owner='; '.join(owners),source_method_credit=0,planned_source_method_credit=2,prerequisite_method_credit=0,
        exact_exprs=exact,source_symbols=list(symbols),tests=TESTS,runtime_proof=PROOF,rule=RULE,
        deferred_exprs=['Root-approved suppression of only unimplemented local java_method_shoot_1 stub; source AST index1 retained in own metadata.',
            'Inherited ShootPattern.java_method_shoot_1 remains historical Dictionary projection, never source ShootSpread.shoot binding/credit.',
            'Constructors/fields/inheritance/metadata are prerequisites with zero extra method credit.',
            'Native GUI/MCP, Java differential, affected/wiring and final batch mirror/full gate required before acceptance.',
            'Source-valid int32/float32 writes and participating completion-aware overrides only. Host faults are not Java exceptions.',
            'Weapon/VM Turret loops, full Throwable/catch/finally, copy/clone and other ShootPattern subclasses remain open.'])
    return symbols,schema,ledger


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--verify',action='store_true');args=parser.parse_args()
    symbols,schema,ledger=records()
    entries={'source_symbol_registry':('symbols',symbols),'source_state_schema':('schemas',{'source_shoot_spread_actual_receiver':schema}),
             'source_slice_ledger':('slices',{'N3022':ledger})}
    originals={};missing=False
    for name,(root,additions) in entries.items():
        path=G/(name+'.json');original=path.read_text(encoding='utf8');values=json.loads(original)[root]
        for key,expected in additions.items():
            if args.verify:assert values.get(key)==expected,f'missing/drifted {key}'
            else:
                assert key not in values or values[key]==expected,f'refuse to overwrite {key}'
                missing=missing or key not in values
        originals[path]=(original,root)
    if not args.verify and missing:
        source_symbols.upsert_source_symbols(GODOT,symbols)
        source_symbols.upsert_source_state_schema(GODOT,'source_shoot_spread_actual_receiver',schema)
        source_symbols.upsert_source_slice(GODOT,'N3022',ledger)
        manifest=json.loads((G/'source_ssot_modules.json').read_text(encoding='utf8'))
        for name,entry in manifest['modules'].items():
            if entry.get('canonical_module') in ('registry','slice_ledger','state_schema'):
                source_ssot.write_registered_json(GODOT,name,source_ssot.build_extension_shard(GODOT,name))
        for path,(original,root) in originals.items():preserve_json(path,original,root)
    print(json.dumps({'N3022':'verified' if args.verify else 'registered','status':'in-progress','credit':0}))


if __name__=='__main__':main()
