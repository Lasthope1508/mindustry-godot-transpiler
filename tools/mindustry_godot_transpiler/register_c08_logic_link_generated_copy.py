"""N3016: source-required LogicLink allocation and one lexical-base copy method."""
import json
from pathlib import Path
from mindustry_port import source_ssot,source_symbols
from mindustry_port.emitter import _selected_static_nested_resources
from mindustry_port.java_ast import parse_java_file
from register_c08_l_var_generated_receiver import preserve_json

ROOT=Path(__file__).resolve().parents[2]
GODOT=ROOT/'godot-mindustry'
G=GODOT/'src/generated'
JAVA='core/src/mindustry/world/blocks/logic/LogicBlock.java'
RESOURCE='res://src/generated/classes/mindustry/world/blocks/logic/LogicBlock/LogicLink.gd'
QUALIFIED='mindustry.world.blocks.logic.LogicBlock.LogicLink'
OWNER='LogicBlock.LogicLink.java_method_copy_1'
PROOF='/root/C08LogicLinkGeneratedCopyProof'
PARAMS=[dict(name=n,type=t,varargs=False) for n,t in [('x','int'),('y','int'),('name','String'),('valid','boolean')]]
FIELDS={'valid':'bool','x':'int','y':'int','name':'Variant','lastBuild':'Variant','logicVar':'Variant'}
RULE=('Actual independent source-qualified static nested LogicLink. Required constructor(x,y,name,valid), '
      'source assignment order x/y/name/valid and null cache initialization. copy reads current fields and '
      'allocates a new lexical BASE receiver on every call, including from a derived receiver. '
      'lastBuild and logicVar caches are never copied; source and retained prior copies are preserved. '
      'Source-valid int32 x/y, nullable String name, bool valid; references are opaque transport only. '
      'No noarg constructor, source defaults or full Java String reference identity are invented. '
      'trySet, outer LogicBlock, LogicBuild and live link lifecycle remain open.')


def method_symbol():
    return dict(status='source-backed',source_slice='N3016',java_source=JAVA,java_method='LogicBlock.LogicLink.copy()',
        java_expr='return new LogicLink(x, y, name, valid);',godot_owner=OWNER,generated_owner=OWNER,
        godot_symbol='source_logic_link_copy.generated_receiver',source_method_credit=1,
        tests=['test_c08_logic_link_generated_copy'],runtime_proof=PROOF,rule=RULE,
        generated_binding=dict(resource=RESOURCE,java_qualified_name=QUALIFIED,
          java_enclosing_type='mindustry.world.blocks.logic.LogicBlock',method='java_method_copy_1',
          source_method='copy',source_index=1,source_params=[],source_return_type='LogicLink',return_type='Variant',
          static=False,fields=FIELDS,implicit_noarg_constructor=False,
          constructor=dict(kind='required',source_index=0,parameters=PARAMS)))


def main():
    source=ROOT/'mindustry-upstream'/JAVA;text=source.read_text(encoding='utf8')
    parsed=parse_java_file(source,ROOT/'mindustry-upstream/core/src');parsed['_source_text']=text
    assert len(_selected_static_nested_resources(parsed,parsed['types'][0]))==1
    roots={'source_symbol_registry':'symbols','source_slice_ledger':'slices','source_state_schema':'schemas'}
    originals={G/(n+'.json'):((G/(n+'.json')).read_text(encoding='utf8'),root) for n,root in roots.items()}
    common=dict(status='source-backed',source_slice='N3016',java_source=JAVA,
                tests=['test_c08_logic_link_generated_copy'],runtime_proof=PROOF,rule=RULE)
    symbols={'source_logic_link_copy.generated_receiver':method_symbol()};keys={}
    exprs={'valid':'public boolean valid;','x':'public int x, y;','y':'public int x, y;',
           'name':'public String name;','lastBuild':'public Building lastBuild;','logicVar':'public @Nullable LVar logicVar;'}
    for name,kind in FIELDS.items():
        key='source_logic_link_receiver.'+name
        symbols[key]=dict(common,java_method='LogicBlock.LogicLink (required construction/field prerequisite)',
            java_expr=exprs[name],godot_owner='LogicBlock.LogicLink.'+name,godot_symbol=key,
            generated_owner='LogicBlock.LogicLink.'+name,source_method_credit=0)
        keys[name]=dict(type=kind,status='source-backed',java_source=JAVA,java_expr=exprs[name],rule=RULE,used_by=[OWNER])
    key='source_logic_link_constructor.required_arguments'
    symbols[key]=dict(common,java_method='LogicLink(int x, int y, String name, boolean valid)',
        java_expr='public LogicLink(int x, int y, String name, boolean valid){',
        godot_owner='LogicBlock.LogicLink._init',godot_symbol=key,source_method_credit=0)
    key='source_logic_link_constructor.inspection_binding'
    symbols[key]=dict(common,java_method='LogicLink(int x, int y, String name, boolean valid)',
        java_expr='public LogicLink(int x, int y, String name, boolean valid){',
        godot_owner='SourceGeneratedClassRuntime._new_inspection_instance',godot_symbol=key,source_method_credit=0,
        generated_adapter='SourceGeneratedClassRuntime._new_inspection_instance',
        rule='Exact LogicLink resource inspection uses explicit source-valid (0,0,null,false) arguments; not a Java default or live link naming/lifecycle. All existing allocation paths unchanged.')
    source_symbols.upsert_source_symbols(GODOT,symbols)
    source_symbols.upsert_source_state_schema(GODOT,'source_logic_link_receiver',dict(status='active',owner=OWNER,
        source_slice='N3016',storage='actual source-qualified generated receiver properties',keys=keys,runtime_proof=PROOF,rule=RULE))
    exact=list(dict.fromkeys(exprs.values()))+['public static class LogicLink{',
        'public LogicLink(int x, int y, String name, boolean valid){','this.x = x;','this.y = y;',
        'this.name = name;','this.valid = valid;','public LogicLink copy(){','return new LogicLink(x, y, name, valid);']
    assert all(x in text for x in exact)
    source_symbols.upsert_source_slice(GODOT,'N3016',dict(status='done',java_source=JAVA,java_class=QUALIFIED,
        java_method='LogicBlock.LogicLink.copy()',godot_owner=OWNER,generated_owners=[OWNER],
        source_method_credit=1,prerequisite_method_credit=0,constructor_overloads=1,generated_fields=list(FIELDS),
        exact_exprs=exact,source_symbols=list(symbols),tests=['test_c08_logic_link_generated_copy'],runtime_proof=PROOF,rule=RULE,
        deferred_exprs=['trySet(LExecutor,Object), outer LogicBlock/LogicBuild and live link lifecycle remain open.',
                        'Opaque lastBuild/logicVar transport is not a Building/LVar implementation claim; nullable String contents/nullness, not Java String object identity.',
                        'Required constructor/six fields and explicit inspection adapter earn zero extra method credits.',
                        'No general Java class-init or arbitrary external GDScript writes claim. Actual Linux OR Windows PASS suffices.']))
    manifest=json.loads((G/'source_ssot_modules.json').read_text(encoding='utf8'))
    for name,module in manifest['modules'].items():
        if module.get('canonical_module') in ('registry','slice_ledger','state_schema'):
            source_ssot.write_registered_json(GODOT,name,source_ssot.build_extension_shard(GODOT,name))
    for path,(original,root) in originals.items():preserve_json(path,original,root)


if __name__=='__main__':main()
