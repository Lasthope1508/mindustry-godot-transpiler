"""N3014: actual LVar constructors, seven fields and nine state-machine methods.

Primitive generated entrypoints use registry ABI metadata; the legacy canonical
Dictionary API contract format is not misrepresented as a primitive return.
No Dictionary projection, new helper facade or duplicate persistent state.
"""
import json
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from mindustry_port.emitter import _l_var_receiver_lines
from mindustry_port.java_ast import parse_java_file

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
GENERATED = GODOT / 'src/generated'
JAVA = 'core/src/mindustry/logic/LVar.java'
PROOF = '/root/C08LVarGeneratedReceiverProof'
TESTS = ['test_source_named_fields_and_required_constructor', 'test_method_abi_and_real_receiver_binding',
         'test_entire_source_drift_is_rejected', 'test_comments_and_whitespace_allow_same_source',
         'test_regeneration_and_unselected_stubs_preserved', 'test_route_is_exact_source_class',
         'test_ssot_credits_nine_methods_and_constructor_prerequisites',
         'test_reference_graph_and_actual_lvar_state_machine']
METHODS = {'obj': (1, 'Variant', [], 'return isobj ? objval : null;'),
           'bool': (3, 'bool', [], 'return isobj ? objval != null : Math.abs(numval) >= 0.00001;'),
           'num': (4, 'float', [], 'return isobj ? objval != null ? 1 : 0 : invalid(numval) ? 0 : numval;'),
           'numOrNan': (5, 'float', [], 'return isobj ? objval != null ? 1 : Double.NaN : invalid(numval) ? 0 : numval;'),
           'setbool': (10, 'void', [('value', 'boolean')], 'setnum(value ? 1 : 0);'),
           'setnum': (11, 'void', [('value', 'double')], 'if(invalid(value)){'),
           'setobj': (12, 'void', [('value', 'Object')], 'public void setobj(Object value){'),
           'setconst': (13, 'void', [('value', 'Object')], 'public void setconst(Object value){'),
           'invalid': (15, 'bool', [('d', 'double')], 'return Double.isNaN(d) || Double.isInfinite(d);')}
FIELDS = {'name': ('Variant', 'public final String name;', None),
          'id': ('int', 'public int id;', 0),
          'isobj': ('bool', 'public boolean isobj, constant;', False),
          'constant': ('bool', 'public boolean isobj, constant;', False),
          'objval': ('Variant', 'public Object objval;', None),
          'numval': ('float', 'public double numval;', 0.0),
          'syncTime': ('int', 'public long syncTime;', 0)}
RULE = ('Actual generated constructor-backed receiver. Three constructor overloads require nullable String name, '
        'delegate id=-1/constant=false and assign name/id/constant; other fields use Java fresh defaults. '
        'Source-valid signed32 id, signed64 syncTime, binary64 numval. Explicit reference-null checks; '
        'nonfinite setnum preserves old numval while clearing objval and setting isobj. Constant setters do not mutate; '
        'setconst bypasses constant without changing that flag. setbool makes one virtual same-receiver setnum call. '
        'invalid is base-lexical static even when a subclass hides it. No source defaults inferred from missing arguments.')


def preserve_json(path, original, root):
    before = json.loads(original)
    after = json.loads(path.read_text(encoding='utf8'))
    assert {k: v for k, v in before.items() if k != root} == {k: v for k, v in after.items() if k != root}
    assert all(after[root].get(k) == v for k, v in before[root].items())
    additions = {k: v for k, v in after[root].items() if k not in before[root]}
    if additions:
        end = original.rfind('\n  },')
        assert end > 0
        extra = json.dumps(additions, ensure_ascii=False, indent=2)[2:-2]
        original = original[:end] + ',\n' + '\n'.join('  ' + line for line in extra.splitlines()) + original[end:]
    assert json.loads(original) == after
    path.write_text(original, encoding='utf8')


def main():
    source = ROOT / 'mindustry-upstream' / JAVA
    text = source.read_text(encoding='utf8')
    parsed = parse_java_file(source, ROOT / 'mindustry-upstream/core/src')
    parsed['_source_text'] = text
    assert _l_var_receiver_lines(parsed, parsed['types'][0])
    roots = {'source_symbol_registry': 'symbols', 'source_slice_ledger': 'slices', 'source_state_schema': 'schemas'}
    originals = {GENERATED / (name + '.json'): ((GENERATED / (name + '.json')).read_text(encoding='utf8'), root)
                 for name, root in roots.items()}
    common = dict(status='source-backed', source_slice='N3014', java_source=JAVA,
                  tests=TESTS, runtime_proof=PROOF, rule=RULE)
    symbols = {}
    owners = [f'LVar.java_method_{name}_{row[0]}' for name, row in METHODS.items()]
    keys = {}
    for field, (kind, expr, initial) in FIELDS.items():
        symbol = 'source_l_var_receiver.' + field
        symbols[symbol] = dict(common, godot_owner='LVar.' + field, godot_symbol=symbol,
                               generated_owner='LVar.' + field, generated_field_type=kind,
                               java_method='LVar (field and constructor prerequisites)', java_expr=expr,
                               fresh_java_default=initial, source_method_credit=0)
        keys[field] = dict(type=kind, status='source-backed', java_source=JAVA, java_expr=expr,
                           rule=RULE, used_by=owners)
    constructor_exprs = ['public LVar(String name){', 'this(name, -1);',
                         'public LVar(String name, int id){', 'this(name, id, false);',
                         'public LVar(String name, int id, boolean constant){',
                         'this.name = name;', 'this.id = id;', 'this.constant = constant;']
    for index, expr in enumerate(constructor_exprs[:5]):
        symbol = 'source_l_var_constructor.part_' + str(index)
        symbols[symbol] = dict(common, godot_owner='LVar._init', godot_symbol=symbol,
                               java_method='LVar(String name)/LVar(String name, int id)/LVar(String name, int id, boolean constant)',
                               java_expr=expr, source_method_credit=0)
    for name, (index, result, params, expr) in METHODS.items():
        owner = f'LVar.java_method_{name}_{index}'
        symbol = 'source_l_var_' + name + '.generated_receiver'
        symbols[symbol] = dict(common, godot_owner=owner, godot_symbol=symbol, generated_owner=owner,
                               generated_return_type=result, generated_static=name == 'invalid',
                               source_params=[dict(name=k, type=v) for k, v in params],
                               java_method='LVar.' + name + '(' + ', '.join(v + ' ' + k for k, v in params) + ')',
                               java_expr=expr, source_method_credit=1)
    symbol = 'source_l_var_constructor.inspection_binding'
    symbols[symbol] = dict(common, godot_owner='SourceGeneratedClassRuntime._load_entry_into_state',
                           godot_symbol=symbol, java_method='LVar(String name)',
                           generated_adapter='SourceGeneratedClassRuntime._new_inspection_instance',
                           java_expr='public LVar(String name){', source_method_credit=0,
                           rule='Narrow generated-registry and generic-method inspection allocation adapter: script.new(null) only for exact LVar resource path. Null is an explicit source-valid nullable String probe value, not a Java default or a new noarg constructor. Other class allocations remain unchanged. Does not model live LAssembler/LExecutor variable naming or lifecycle.')
    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.upsert_source_state_schema(GODOT, 'source_l_var_receiver', dict(
        status='active', owner='LVar.java_method_setnum_11', source_slice='N3014',
        storage='actual generated instance properties; not a Dictionary frame', keys=keys,
        runtime_proof=PROOF, rule=RULE))
    exact = [row[1] for row in FIELDS.values()] + constructor_exprs + [row[3] for row in METHODS.values()]
    exact += ['if(constant) return;', 'objval = null;', 'isobj = true;', 'numval = value;',
              'isobj = false;', 'objval = value;']
    assert all(expr in text for expr in exact)
    source_symbols.upsert_source_slice(GODOT, 'N3014', dict(
        status='done', java_source=JAVA, java_class='mindustry.logic.LVar',
        java_method='/'.join('LVar.' + name + '(' + ', '.join(v + ' ' + k for k, v in row[2]) + ')' for name, row in METHODS.items()),
        godot_owner='LVar.java_method_setnum_11', generated_owners=owners,
        generated_fields=list(FIELDS), constructor_overloads=3,
        source_method_credit=9, prerequisite_method_credit=0,
        exact_exprs=list(dict.fromkeys(exact)), source_symbols=list(symbols), tests=TESTS,
        runtime_proof=PROOF, rule=RULE,
        deferred_exprs=['building/team/numf/numfWorld/numfOrNan/numi/set/toString and live LAssembler/LExecutor lifecycle remain open.',
                        'Java final-name metadata and constructor-only Java writes are preserved. Arbitrary external GDScript writes are not claimed to enforce Java final access.',
                        'Variant null/String and opaque Object transport preserve explicit nullness/reference identity; no boxed object construction, Building/Team types or Java Object.toString claim.',
                        'Direct primitive/void generated ABI is registered here, not fabricated as a legacy Dictionary result contract. Argument arrays are binding transport, not source parameters.',
                        'No new PortGame, VM core/data or protected family behavior. Actual Linux OR Windows PASS suffices; no second-platform duplicate debt.']))
    manifest = json.loads((GENERATED / 'source_ssot_modules.json').read_text(encoding='utf8'))
    for name, module in manifest['modules'].items():
        if module.get('canonical_module') in ('registry', 'slice_ledger', 'state_schema'):
            source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))
    for path, (original, root) in originals.items():
        preserve_json(path, original, root)


if __name__ == '__main__':
    main()
