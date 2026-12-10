"""Register UnitType.researchRequirements() (N2661, bundled).

UnitType.researchRequirements() (UnitType.java:1408-1430) is the
fifth of the five bundled methods of N2661 (batch C8-37
SLOT-B10, Tier B: net/misc x5):
    @Override
    public ItemStack[] researchRequirements(){
        if(cachedRequirements != null){
            return cachedRequirements;
        }

        ItemStack[] stacks = getRequirements(null, null);

        if(stacks != null){
            ItemStack[] out = new ItemStack[stacks.length];
            for(int i = 0; i < out.length; i++){
                out[i] = new ItemStack(stacks[i].item, UI.roundAmount((int)(stacks[i].amount * researchCostMultiplier)));
            }

            //remove zero-requirements for automatic unlocks
            out = Structs.filter(ItemStack.class, out, stack -> stack.amount > 0);

            cachedRequirements = out;

            return out;
        }

        return super.researchRequirements();
    }
on `public class UnitType extends UnlockableContent implements Senseable`
(UnitType.java:43).
Frame (C8-30 SLOT-B10): the frame supplies the memoized
cachedRequirements (null when not yet computed), the precomputed
getRequirements(null, null) stacks (null when there are none),
the researchCostMultiplier field (UnitType.java:112, default 50)
and the precomputed super result for the fallback leg. GD
returns the requirements plus the updated memo plus the branch
("cached" / "computed" / "fallback") in the envelope. The
per-stack rounding reuses SourceUIState.source_ui_round_amount_state
(N2641) -- GD calls it, it is not re-ported. The zero filter
runs AFTER rounding, in order. The super fallback result is
never cached (Java returns it without assigning the memo).
GD home: SourceUnitTypeState.gd (mirror -- the
java_source contains "/type/", so the merged
contract mirrors into the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 46d47f99 (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, "(" terminator), the registry has
no sibling symbol for this method and the GD
symbol is 0-hit before this slice. The
exact_expr hit on N1310/N1311/N1312 is decl-share only:
those slices are Block.researchRequirements(),
a different class with Block-specific body
lines (`if(researchCost != null) return researchCost;`,
`return ItemStack.empty;`, the requirements-array
loop) -- the UnitType body lines are 0-hit
there. The fallback `return super.researchRequirements();`
calls the twin-pending UnlockableContent super;
the frame takes that result precomputed and
GD never calls super.

Bundled-slice note: this script registers ONLY
UnitType.researchRequirements(). The other four methods of
the bundle have their own register scripts and
merge into the SAME N2661 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent
and order preserving, so the scripts run in
bundle order and any single run leaves the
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
PROOF = '/root/C08UnitTypeResearchRequirementsProof'
OWNER = 'SourceUnitTypeState.source_unit_type_research_requirements_state'
TESTS = [
    'test_c08_unit_type_research_requirements_registration',
    'test_all_c08_unit_type_research_requirements_input_evidence_is_exact',
    'test_unit_type_research_requirements_state',
    'test_reference_graph_and_actual_c08_unit_type_research_requirements'
]
# The slice sources the N2661 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/type/UnitType.java',
]
DECL = '    public ItemStack[] researchRequirements(){'
FORMULA = '            return out;'
EXACT_EXPRS = [
    '    public ItemStack[] researchRequirements(){',
    '        if(cachedRequirements != null){',
    '            return cachedRequirements;',
    '        ItemStack[] stacks = getRequirements(null, null);',
    '        if(stacks != null){',
    '                out[i] = new ItemStack(stacks[i].item, UI.roundAmount((int)(stacks[i].amount * researchCostMultiplier)));',
    '            out = Structs.filter(ItemStack.class, out, stack -> stack.amount > 0);',
    '            cachedRequirements = out;',
    '            return out;',
    '        return super.researchRequirements();',
    'public class UnitType extends UnlockableContent implements Senseable{',
]
JAVA_METHOD = 'UnitType.researchRequirements()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'UnitType.researchRequirements() Windows Godot proof -- debt in GOAL.md section 5: the N2661 proof runs headless on Linux here and waits for a Windows Godot run.',
    'UnitType.researchRequirements() is CLEAN, verified by the main thread (2026-12-10, HEAD 46d47f99): java_method 0-hit (whitespace-normalized, "(" terminator), the registry has no sibling symbol and the GD symbol is 0-hit. The exact_expr hit on N1310/N1311/N1312 is decl-share only: those slices are Block.researchRequirements(), a different class with Block-specific body lines -- the UnitType body lines are 0-hit there. The fallback `return super.researchRequirements();` calls the twin-pending UnlockableContent super; the frame takes that result precomputed and GD never calls super. No twin-register needed.',
    'Frame (C8-30 SLOT-B10): the frame supplies cached_requirements (the memo, null when not yet computed), stacks (the precomputed getRequirements(null, null) result, null when there are none), research_cost_multiplier (UnitType.java:112, default 50) and super_requirements (the precomputed UnlockableContent.researchRequirements() fallback). getRequirements itself lives in C8-30 SLOT-C1, not here; GD never calls it or super.',
    'Bundled-slice note: this script registers ONLY UnitType.researchRequirements(). The other four methods of the N2661 bundle have their own register scripts and merge into the SAME N2661 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'Mirror (bundle-level): the N2661 java_source contains "/type/" (UnitType.java), so the merged contract keyed by the "; "-joined godot_owner mirrors into source_modules/type_api_contracts.json and the N2661 ledger entry mirrors into source_modules/type_slices.json (the N2656 precedent).',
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
        'cached_requirements': a('Variant', '        if(cachedRequirements != null){', 'The memoized cachedRequirements field (UnitType.java:1409), null when not yet computed: the frame model of the memo -- GD is stateless, so the memo travels in and out.'),
        'stacks': a('Variant', '        ItemStack[] stacks = getRequirements(null, null);', 'The precomputed getRequirements(null, null) result (UnitType.java:1413), an Array of {"item", "amount"} dicts or null: the frame model of the requirements search, which lives in C8-30 SLOT-C1.'),
        'research_cost_multiplier': a('float', '                out[i] = new ItemStack(stacks[i].item, UI.roundAmount((int)(stacks[i].amount * researchCostMultiplier)));', 'The researchCostMultiplier field (UnitType.java:112, default 50): the multiplier for the cost of research in the tech tree.'),
        'super_requirements': a('Variant', '        return super.researchRequirements();', 'The precomputed UnlockableContent.researchRequirements() fallback result (UnitType.java:1429), an Array of {"item", "amount"} dicts or null: the twin-pending super is never called from GD.'),
    }
    method_outputs = {
        'requirements': a('Variant', FORMULA, 'out (UnitType.java:1426): the rounded, zero-filtered requirements -- or the cached value on the cached branch, or the super result on the fallback branch.'),
        'cached_requirements': a('Variant', '            cachedRequirements = out;', 'The memo after this call (UnitType.java:1424): out on the computed branch, the previous memo on the cached branch, null on the fallback branch (Java returns the super result without caching it).'),
        'branch': a('String', '        if(cachedRequirements != null){', 'Which leg ran: "cached" when the memo hit (UnitType.java:1409), "computed" when stacks were rounded and filtered (UnitType.java:1415-1426), "fallback" when stacks were null (UnitType.java:1429).'),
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
        ('N2661', OWNER, 'source_unit_type_research_requirements_state', JAVA_FILE, 'mindustry.type.UnitType', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed UnitType.researchRequirements() state from UnitType.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed UnitType.researchRequirements() state from UnitType.java.'))
        all_names.extend(names)

    # The N2661 ledger entry is shared by the five bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2661', {})
    source_symbols.upsert_source_slice(GODOT, 'N2661', dict(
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
