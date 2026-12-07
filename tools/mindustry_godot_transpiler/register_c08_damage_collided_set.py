"""N3015 Collided.set; register the cohesive set/reset receiver prerequisites.

Each method has its own symbol, binding, test module and actual engine scene.
The paired registration is atomic at slice granularity and earns two methods.
"""
from pathlib import Path
import json
from mindustry_port import source_ssot, source_symbols
from mindustry_port.emitter import _selected_static_nested_resources
from mindustry_port.java_ast import parse_java_file
from register_c08_l_var_generated_receiver import preserve_json

ROOT=Path(__file__).resolve().parents[2]
GODOT=ROOT/'godot-mindustry'
GENERATED=GODOT/'src/generated'
JAVA='core/src/mindustry/entities/Damage.java'
RESOURCE='res://src/generated/classes/mindustry/entities/Damage/Collided.gd'
QUALIFIED='mindustry.entities.Damage.Collided'
RULE=('Actual independent source-qualified static nested receiver; implicit noarg construction, '
      'positive binary32 x/y zero, nullable opaque Teamc target. set assigns x/y/target in source order '
      'and returns this; reset clears target only. Array transport is not Java parameters. '
      'set narrows wider binding numeric inputs to binary32; direct field domain is source-valid binary32. '
      'No Teamc implementation, outer Damage initialization, pooling or live collision closure. '
      'Reflection/native proof and source linkage jointly establish the selected ABI.')


def method_symbol(name):
    index=0 if name=='set' else 1
    params=[dict(name=n,type=t,varargs=False) for n,t in [('x','float'),('y','float'),('target','Teamc')]] if name=='set' else []
    title=name.title()
    return dict(status='source-backed',source_slice='N3015',java_source=JAVA,
                java_method='Damage.Collided.'+name+('(float x, float y, Teamc target)' if name=='set' else '()'),
                java_expr='public Collided set(float x, float y, Teamc target){' if name=='set' else 'target = null;',
                godot_owner='Damage.Collided.java_method_'+name+'_'+str(index),
                godot_symbol='source_damage_collided_'+name+'.generated_receiver',
                generated_owner='Damage.Collided.java_method_'+name+'_'+str(index),source_method_credit=1,
                tests=['test_c08_damage_collided_'+name],runtime_proof='/root/C08DamageCollided'+title+'Proof',rule=RULE,
                generated_binding=dict(resource=RESOURCE,java_qualified_name=QUALIFIED,
                  java_enclosing_type='mindustry.entities.Damage',method='java_method_'+name+'_'+str(index),
                  source_method=name,source_index=index,source_params=params,
                  source_return_type='Collided' if name=='set' else 'void',return_type='Variant' if name=='set' else 'void',
                  static=False,fields={'x':'float','y':'float','target':'Variant'},implicit_noarg_constructor=True))


def main():
    source=ROOT/'mindustry-upstream'/JAVA
    text=source.read_text(encoding='utf8')
    parsed=parse_java_file(source,ROOT/'mindustry-upstream/core/src');parsed['_source_text']=text
    selected=_selected_static_nested_resources(parsed,parsed['types'][0])
    assert len(selected)==1
    roots={'source_symbol_registry':'symbols','source_slice_ledger':'slices','source_state_schema':'schemas'}
    originals={GENERATED/(n+'.json'):((GENERATED/(n+'.json')).read_text(encoding='utf8'),root) for n,root in roots.items()}
    symbols={'source_damage_collided_'+name+'.generated_receiver':method_symbol(name) for name in ['set','reset']}
    keys={}
    for name,kind,expr,default in [('x','float','public float x, y;',0.0),('y','float','public float x, y;',0.0),('target','Variant','public Teamc target;',None)]:
        symbol='source_damage_collided_receiver.'+name
        symbols[symbol]=dict(status='source-backed',source_slice='N3015',java_source=JAVA,
            java_method='Damage.Collided (implicit construction/field prerequisite)',java_expr=expr,
            godot_owner='Damage.Collided.'+name,godot_symbol=symbol,generated_owner='Damage.Collided.'+name,
            source_method_credit=0,fresh_java_default=default,tests=['test_c08_damage_collided_set','test_c08_damage_collided_reset'],
            runtime_proof='/root/C08DamageCollidedSetProof',rule=RULE)
        keys[name]=dict(type=kind,status='source-backed',java_source=JAVA,java_expr=expr,rule=RULE,
                       used_by=['Damage.Collided.java_method_set_0','Damage.Collided.java_method_reset_1'])
    source_symbols.upsert_source_symbols(GODOT,symbols)
    source_symbols.upsert_source_state_schema(GODOT,'source_damage_collided_receiver',dict(
        status='active',owner='Damage.Collided.java_method_set_0',source_slice='N3015',
        storage='actual source-qualified generated instance properties',keys=keys,
        runtime_proof='/root/C08DamageCollidedSetProof',rule=RULE))
    exact=['public static class Collided implements Pool.Poolable{','public float x, y;','public Teamc target;',
           'public Collided set(float x, float y, Teamc target){','this.x = x;','this.y = y;',
           'this.target = target;','return this;','public void reset(){','target = null;']
    assert all(expr in text for expr in exact)
    source_symbols.upsert_source_slice(GODOT,'N3015',dict(status='done',java_source=JAVA,java_class=QUALIFIED,
        java_method='Damage.Collided.set(float x, float y, Teamc target)/Damage.Collided.reset()',
        godot_owner='Damage.Collided.java_method_set_0',generated_owners=['Damage.Collided.java_method_set_0','Damage.Collided.java_method_reset_1'],
        source_method_credit=2,prerequisite_method_credit=0,exact_exprs=exact,source_symbols=list(symbols),
        tests=['test_c08_damage_collided_set','test_c08_damage_collided_reset','test_generated_receiver_binding_catalog'],
        runtime_proof='/root/C08DamageCollidedSetProof; /root/C08DamageCollidedResetProof',rule=RULE,
        deferred_exprs=['Outer Damage behavior, Pools/Pool.Poolable integration, Teamc implementation and live collision callers remain open.',
                        'Direct external field assignment is limited to source-valid binary32 values; no NaN payload or Java access-control claim.',
                        'Independent resource avoids loading lexical outer; this does not implement general Java class-init semantics.',
                        'Implicit source constructor and three fields are zero-credit prerequisites. Actual Linux OR Windows proof suffices.']))
    manifest=json.loads((GENERATED/'source_ssot_modules.json').read_text(encoding='utf8'))
    for name,module in manifest['modules'].items():
        if module.get('canonical_module') in ('registry','slice_ledger','state_schema'):
            source_ssot.write_registered_json(GODOT,name,source_ssot.build_extension_shard(GODOT,name))
    for path,(original,root) in originals.items():preserve_json(path,original,root)


if __name__=='__main__':main()
