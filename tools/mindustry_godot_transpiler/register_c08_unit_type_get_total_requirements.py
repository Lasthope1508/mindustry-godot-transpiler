"""Register UnitType.getTotalRequirements() (N2662, bundled).

UnitType.getTotalRequirements() (UnitType.java:1323-1347) is the
first of the two bundled methods of N2662 (batch C8-37
SLOT-C1, Tier C: UnitType requirements chain x2):
    public ItemStack[] getTotalRequirements(){
        if(totalRequirements == null){
            UnitType[] ret = {null};
            float[] timeret = {0f};
            ItemStack[] result = getRequirements(ret, timeret);

            //prevents stack overflow if requirements are circular and result != null
            totalRequirements = ItemStack.empty;

            if(result != null){
                ItemSeq total = new ItemSeq();

                total.add(result);
                if(ret[0] != null){
                    total.add(ret[0].getTotalRequirements());
                }
                totalRequirements = total.toArray();
            }

            for(var stack : totalRequirements){
                buildTime += stack.item.cost * stack.amount;
            }
        }
        return totalRequirements;
    }
on `public class UnitType extends UnlockableContent implements Senseable`
(UnitType.java:43).
Frame (C8-30 SLOT-C1): the frame supplies the memoized
totalRequirements (null when not yet computed), the current
buildTime field, the precomputed getRequirements(ret, timeret)
result (an Array of {"item", "amount"} dicts, or null), the
prev unit ret[0] (a unit-type name string, or null), that
prev unit's precomputed getTotalRequirements() result, and
the item->cost table (Item.cost, Item.java:35, default 1f).
GD implements the ItemSeq accumulation and the buildTime sum
itself (the N2658 precedent: ItemSeq accumulation is modeled
as a Dictionary, item name -> total amount). The timeret
out-param is computed by getRequirements but never read here
(UnitType.java:1325-1326, 1345-1347 never touch it), so it
is not a param. The memo travels in and out (the
estimateDps cached_dps precedent). GD home:
SourceUnitTypeState.gd (mirror -- the java_source
contains "/type/", so the merged contract mirrors
into the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD aabfca61 (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, "(" terminator), the registry has
no sibling symbol for this method and the GD
symbol is 0-hit before this slice. The
exact_expr hits are evidence-only: N1391 is
UnitPayload.requirements(), a delegate whose
body is `return unit.type.getTotalRequirements();`
-- it calls getTotalRequirements, it does not
port it, and its deferred_exprs explicitly defer
"Concrete UnitType.getTotalRequirements()
internals ... beyond this return bridge", so
THIS slice is the deferred owner; N2661 quotes
only the call line `getTotalRequirements();`
inside getBuildTime -- it does not port the
body (the decl+return pair
`public ItemStack[] getTotalRequirements(){` /
`return totalRequirements;` is 0-hit).

Bundled-slice note: this script registers ONLY
UnitType.getTotalRequirements(). The other method of
the bundle has its own register script and merges
into the SAME N2662 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N2585 precedent); the merge
is idempotent and order preserving, so the scripts
run in bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/UnitType.java'
PROOF = '/root/C08UnitTypeGetTotalRequirementsProof'
OWNER = 'SourceUnitTypeState.source_unit_type_get_total_requirements_state'
TESTS = [
    'test_c08_unit_type_get_total_requirements_registration',
    'test_all_c08_unit_type_get_total_requirements_input_evidence_is_exact',
    'test_unit_type_get_total_requirements_state',
    'test_reference_graph_and_actual_c08_unit_type_get_total_requirements'
]
# The slice sources the N2662 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/type/UnitType.java',
]
DECL = '    public ItemStack[] getTotalRequirements(){'
FORMULA = '                buildTime += stack.item.cost * stack.amount;'
EXACT_EXPRS = [
    '    public ItemStack[] getTotalRequirements(){',
    '        if(totalRequirements == null){',
    '            ItemStack[] result = getRequirements(ret, timeret);',
    '            totalRequirements = ItemStack.empty;',
    '                total.add(result);',
    '                    total.add(ret[0].getTotalRequirements());',
    '                totalRequirements = total.toArray();',
    '                buildTime += stack.item.cost * stack.amount;',
    '        return totalRequirements;',
    'public class UnitType extends UnlockableContent implements Senseable{',
]
JAVA_METHOD = 'UnitType.getTotalRequirements()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 6 entries.
DEFERRED = [
    'UnitType.getTotalRequirements() Windows Godot proof -- debt in GOAL.md section 5: the N2662 proof runs headless on Linux here and waits for a Windows Godot run.',
    'UnitType.getTotalRequirements() is CLEAN, verified by the main thread (2026-12-10, HEAD aabfca61): java_method 0-hit (whitespace-normalized, "(" terminator), the registry has no sibling symbol and the GD symbol is 0-hit. The exact_expr hits are evidence-only: N1391 is UnitPayload.requirements(), a delegate (`return unit.type.getTotalRequirements();`) whose deferred_exprs explicitly defer "Concrete UnitType.getTotalRequirements() internals ... beyond this return bridge", so THIS slice is the deferred owner; N2661 quotes only the call line `getTotalRequirements();` inside getBuildTime. The decl+return pair is 0-hit. No twin-register needed.',
    'Frame (C8-30 SLOT-C1): the frame supplies the totalRequirements memo (null when not yet computed), the current buildTime field, the precomputed getRequirements(ret, timeret) result (Array of {"item", "amount"} dicts or null), the prev unit ret[0] (unit-type name or null), that prev unit\'s precomputed getTotalRequirements() result, and the item->cost table (Item.cost, Item.java:35). GD never calls getRequirements or the prev unit\'s getTotalRequirements -- both live outside this slice\'s frame inputs. The timeret out-param is never read here, so it is not a param.',
    'Bundled-slice note: this script registers ONLY UnitType.getTotalRequirements(). The other method of the N2662 bundle has its own register script and merges into the SAME N2662 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'Mirror (bundle-level): the N2662 java_source contains "/type/" (UnitType.java), so the merged contract keyed by the "; "-joined godot_owner mirrors into source_modules/type_api_contracts.json and the N2662 ledger entry mirrors into source_modules/type_slices.json (the N2656 precedent).',
    'ORDER NOTE (ItemSeq.toArray, ItemSeq.java:58-71): Java emits the accumulated stacks in Vars.content.item(id) order (the values[] array is indexed by item id) and skips zero totals. The GD frame carries no id table, so the envelope preserves first-seen (add) order -- result stacks first, then prev-unit stacks -- and skips zero totals the same way. A consumer needing id order sorts by a precomputed item-id list.',
]


def _merge_combined(existing, own):
    parts = [part for part in (existing or '').split('; ') if part]
    if own not in parts:
        parts.append(own)
    return '; '.join(parts)


def _merge_list(existing, own_items):
    merged = list(existing or [])
    for item in own_items:
        if item not in merged:
            merged.append(item)
    return merged


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'total_requirements': a('Variant', '        if(totalRequirements == null){', 'The memoized totalRequirements field (UnitType.java:1324), null when not yet computed: the frame model of the memo -- GD is stateless, so the memo travels in and out.'),
        'build_time': a('float', FORMULA, 'The current buildTime field (UnitType.java:1343): GD adds the computed cost sum onto it, exactly as Java accumulates into the field.'),
        'requirements_result': a('Variant', '            ItemStack[] result = getRequirements(ret, timeret);', 'The precomputed getRequirements(ret, timeret) result (UnitType.java:1326), an Array of {"item", "amount"} dicts or null: the frame model of the requirements search, which lives in this same slice as getRequirements but arrives precomputed -- GD never calls it from here.'),
        'prev_unit': a('Variant', '                if(ret[0] != null){', 'The prev unit ret[0] (UnitType.java:1337): the reconstructor upgrade predecessor, a unit-type name string, or null when getRequirements found no reconstructor.'),
        'prev_total_requirements': a('Variant', '                    total.add(ret[0].getTotalRequirements());', 'The prev unit\'s precomputed getTotalRequirements() result (UnitType.java:1338), an Array of {"item", "amount"} dicts: the frame model of the recursive call -- GD never recurses into Java. Null is treated as empty (Java never returns null here).'),
        'item_costs': a('Dictionary', FORMULA, 'The item->cost table (Item.cost, Item.java:35, default 1f): the frame model of stack.item.cost for the buildTime sum (UnitType.java:1343).'),
    }
    method_outputs = {
        'requirements': a('Variant', '        return totalRequirements;', 'totalRequirements after this call (UnitType.java:1346): the accumulated stacks, or the memo on the cached branch, or empty on the empty branch.'),
        'total_requirements': a('Variant', '                totalRequirements = total.toArray();', 'The memo after this call (UnitType.java:1340): the accumulated stacks on the computed branch, the previous memo on the cached branch, empty on the empty branch.'),
        'build_time': a('float', FORMULA, 'The buildTime field after this call (UnitType.java:1343): the incoming value plus stack.item.cost * stack.amount per accumulated stack; unchanged on the cached and empty branches.'),
        'branch': a('String', '        if(totalRequirements == null){', 'Which leg ran: "cached" when the memo hit (UnitType.java:1324), "empty" when the getRequirements result was null (UnitType.java:1329-1330), "computed" when stacks were accumulated (UnitType.java:1331-1344).'),
    }
    return method_inputs, method_outputs


def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
    upstream = {}
    for source in SLICE_SOURCES:
        upstream[source] = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
    missing = []
    for expr in EXACT_EXPRS:
        if not any(expr in text for text in upstream.values()):
            missing.append(expr)
    inputs_outputs = definitions()
    total = len(EXACT_EXPRS)
    for keys in inputs_outputs:
        total += len(keys)
        for field, meta in keys.items():
            source = meta['java_source']
            text = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
            if meta['java_expr'] not in text:
                missing.append('%s: %s' % (field, meta['java_expr']))
    if missing:
        for expr in missing:
            print('MISSING: %s' % expr)
        print('%d/%d exprs present' % (total - len(missing), total))
        return 1
    print('%d/%d exprs present' % (total, total))
    return 0


def main():
    symbols = {}
    method_inputs, method_outputs = definitions()

    entries = [
        ('N2662', OWNER, 'source_unit_type_get_total_requirements_state', JAVA_FILE, 'mindustry.type.UnitType', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed UnitType.getTotalRequirements() state from UnitType.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed UnitType.getTotalRequirements() state from UnitType.java.'))
        all_names.extend(names)

    # The N2662 ledger entry is shared by the two bundled
    # methods: merge this method's data into whatever the
    # sibling script already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2662', {})
    source_symbols.upsert_source_slice(GODOT, 'N2662', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.UnitType'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), OWNER),
        exact_exprs=_merge_list(existing.get('exact_exprs', []), EXACT_EXPRS),
        source_symbols=_merge_list(existing.get('source_symbols', []), all_names),
        tests=_merge_list(existing.get('tests', []), TESTS),
        runtime_proof=_merge_combined(existing.get('runtime_proof', ''), PROOF),
        deferred_exprs=_merge_list(existing.get('deferred_exprs', []), DEFERRED),
    ))

    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.write_source_symbol_audit_report(GODOT)
    manifest = json.loads((GODOT / 'src/generated/source_ssot_modules.json').read_text(encoding='utf-8'))
    modules = manifest['modules']
    new_owners = {definition[1] for definition in entries}
    for name, module in modules.items():
        if module.get('canonical_module') == 'api_contracts':
            selected = source_ssot.build_extension_shard(GODOT, name)[module['root_key']]
            if new_owners.intersection(selected):
                optional = module.setdefault('optional_mirror_fields', [])
                if 'return_type' not in optional:
                    optional.append('return_type')
    source_ssot.write_registered_json(GODOT, 'module_manifest', manifest)
    for canonical in ['slice_ledger', 'api_contracts', 'state_schema', 'registry', 'audit_report', 'module_manifest']:
        for name, module in modules.items():
            if module.get('canonical_module') == canonical:
                source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))


if __name__ == '__main__':
    if '--verify' in sys.argv:
        sys.exit(verify())
    main()
