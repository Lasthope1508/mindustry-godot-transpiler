"""Register UnitType.getRequirements(UnitType[], float[]) (N2662, bundled).

UnitType.getRequirements(UnitType[], float[]) (UnitType.java:1350-1398)
is the second of the two bundled methods of N2662 (batch C8-37
SLOT-C1, Tier C: UnitType requirements chain x2):
    public @Nullable ItemStack[] getRequirements(@Nullable UnitType[] prevReturn, @Nullable float[] timeReturn){
        //find reconstructor
        var rec = (Reconstructor)content.blocks().find(b -> b instanceof Reconstructor re && re.upgrades.contains(u -> u[1] == this));

        if(rec != null && rec.findConsumer(i -> i instanceof ConsumeItems) instanceof ConsumeItems ci){
            if(prevReturn != null){
                prevReturn[0] = rec.upgrades.find(u -> u[1] == this)[0];
            }
            if(timeReturn != null){
                timeReturn[0] = rec.constructTime;
            }
            return ci.items;
        }else{
            //find a factory
            var factory = (UnitFactory)content.blocks().find(u -> u instanceof UnitFactory uf && uf.plans.contains(p -> p.unit == this));
            if(factory != null){

                var plan = factory.plans.find(p -> p.unit == this);
                if(timeReturn != null){
                    timeReturn[0] = plan.time;
                }
                return plan.requirements;
            }else{
                //find an assembler
                var assembler = (UnitAssembler)content.blocks().find(u -> u instanceof UnitAssembler a && a.plans.contains(p -> p.unit == this));
                if(assembler != null){
                    var plan = assembler.plans.find(p -> p.unit == this);

                    if(timeReturn != null){
                        timeReturn[0] = plan.time;
                    }
                    ItemSeq reqs = new ItemSeq();
                    for(var bstack : plan.requirements){
                        if(bstack.item instanceof Block block){
                            for(var stack : block.requirements){
                                reqs.add(stack.item, stack.amount * bstack.amount);
                            }
                        }else if(bstack.item instanceof UnitType unit){
                            for(var stack : unit.getTotalRequirements()){
                                reqs.add(stack.item, stack.amount * bstack.amount);
                            }
                        }
                    }
                    return reqs.toArray();
                }
            }
        }
        return null;
    }
on `public class UnitType extends UnlockableContent implements Senseable`
(UnitType.java:43).
Frame (C8-30 SLOT-C1): the frame supplies the precomputed block
lookup -- which kind matched ("reconstructor" / "factory" /
"assembler" / "none") and its data: the reconstructor prev unit
+ constructTime + ConsumeItems items; or the factory/assembler
plan time + plan requirements. The content.blocks() search
itself is NOT ported here. Assembler plan entries are
PayloadStacks (PayloadStack.java:8: item is
UnlockableContent, so a Block or a UnitType): each entry
carries {"item", "amount", "kind", "requirements"} where
"requirements" is the precomputed expansion -- block.requirements
(Block.java:356) for a Block entry, the unit's precomputed
getTotalRequirements() for a UnitType entry -- and GD expands
them through the same ItemSeq accumulation as
getTotalRequirements (the N2658 precedent). An entry whose
item is neither a Block nor a UnitType is skipped, exactly
as Java falls through both instanceof checks. GD home:
SourceUnitTypeState.gd (mirror -- the java_source
contains "/type/", so the merged contract mirrors
into the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD aabfca61 (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, "(" terminator), the registry has
no sibling symbol for this method and the GD
symbol is 0-hit before this slice. The
exact_expr hit on N2661 is evidence-only:
N2661 quotes only the call lines
`firstRequirements = getRequirements(null, null);`
and `ItemStack[] stacks = getRequirements(null, null);`
inside getFirstRequirements / researchRequirements
-- it calls getRequirements, it does not port
its body (the decl+return pair
`public @Nullable ItemStack[] getRequirements(...){` /
`return null;` is 0-hit).

Bundled-slice note: this script registers ONLY
UnitType.getRequirements(UnitType[], float[]). The other
method of the bundle has its own register script and
merges into the SAME N2662 ledger entry (combined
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
PROOF = '/root/C08UnitTypeGetRequirementsProof'
OWNER = 'SourceUnitTypeState.source_unit_type_get_requirements_state'
TESTS = [
    'test_c08_unit_type_get_requirements_registration',
    'test_all_c08_unit_type_get_requirements_input_evidence_is_exact',
    'test_unit_type_get_requirements_state',
    'test_reference_graph_and_actual_c08_unit_type_get_requirements'
]
# The slice sources the N2662 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/type/UnitType.java',
]
DECL = '    public @Nullable ItemStack[] getRequirements(@Nullable UnitType[] prevReturn, @Nullable float[] timeReturn){'
FORMULA = '                    return reqs.toArray();'
EXACT_EXPRS = [
    '    public @Nullable ItemStack[] getRequirements(@Nullable UnitType[] prevReturn, @Nullable float[] timeReturn){',
    '        var rec = (Reconstructor)content.blocks().find(b -> b instanceof Reconstructor re && re.upgrades.contains(u -> u[1] == this));',
    '        if(rec != null && rec.findConsumer(i -> i instanceof ConsumeItems) instanceof ConsumeItems ci){',
    '                prevReturn[0] = rec.upgrades.find(u -> u[1] == this)[0];',
    '                timeReturn[0] = rec.constructTime;',
    '            return ci.items;',
    '            var factory = (UnitFactory)content.blocks().find(u -> u instanceof UnitFactory uf && uf.plans.contains(p -> p.unit == this));',
    '                    timeReturn[0] = plan.time;',
    '                return plan.requirements;',
    '                var assembler = (UnitAssembler)content.blocks().find(u -> u instanceof UnitAssembler a && a.plans.contains(p -> p.unit == this));',
    '                    ItemSeq reqs = new ItemSeq();',
    '                        if(bstack.item instanceof Block block){',
    '                                reqs.add(stack.item, stack.amount * bstack.amount);',
    '                        }else if(bstack.item instanceof UnitType unit){',
    '                    return reqs.toArray();',
    '        return null;',
    'public class UnitType extends UnlockableContent implements Senseable{',
]
JAVA_METHOD = 'UnitType.getRequirements(UnitType[], float[])'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 6 entries.
DEFERRED = [
    'UnitType.getRequirements(UnitType[], float[]) Windows Godot proof -- debt in GOAL.md section 5: the N2662 proof runs headless on Linux here and waits for a Windows Godot run.',
    'UnitType.getRequirements(UnitType[], float[]) is CLEAN, verified by the main thread (2026-12-10, HEAD aabfca61): java_method 0-hit (whitespace-normalized, "(" terminator), the registry has no sibling symbol and the GD symbol is 0-hit. The exact_expr hit on N2661 is evidence-only: N2661 quotes only the call lines `firstRequirements = getRequirements(null, null);` and `ItemStack[] stacks = getRequirements(null, null);` inside getFirstRequirements / researchRequirements. The decl+return pair is 0-hit. No twin-register needed.',
    'Frame (C8-30 SLOT-C1): the frame supplies the precomputed block lookup -- lookup_kind ("reconstructor" / "factory" / "assembler" / "none") and its data: the reconstructor prev unit + constructTime + ConsumeItems items, or the factory/assembler plan time + plan requirements. The content.blocks() search itself is NOT ported here; GD never calls it.',
    'Frame (assembler expansion): assembler plan entries are PayloadStacks (PayloadStack.java:8, item is UnlockableContent): each entry carries {"item", "amount", "kind", "requirements"} where "requirements" is the precomputed expansion -- block.requirements (Block.java:356) for a Block entry, the unit\'s precomputed getTotalRequirements() for a UnitType entry. An entry whose item is neither a Block nor a UnitType is skipped, exactly as Java falls through both instanceof checks (UnitType.java:1383-1391).',
    'Bundled-slice note: this script registers ONLY UnitType.getRequirements(UnitType[], float[]). The other method of the N2662 bundle has its own register script and merges into the SAME N2662 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'Mirror (bundle-level): the N2662 java_source contains "/type/" (UnitType.java), so the merged contract keyed by the "; "-joined godot_owner mirrors into source_modules/type_api_contracts.json and the N2662 ledger entry mirrors into source_modules/type_slices.json (the N2656 precedent). ORDER NOTE (ItemSeq.toArray, ItemSeq.java:58-71): see the getTotalRequirements deferred entry -- the assembler accumulation also preserves first-seen (add) order and skips zero totals, because the GD frame carries no item-id table.',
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
        'lookup_kind': a('String', '        var rec = (Reconstructor)content.blocks().find(b -> b instanceof Reconstructor re && re.upgrades.contains(u -> u[1] == this));', 'Which block lookup matched (UnitType.java:1352-1376): "reconstructor" when a Reconstructor with a ConsumeItems consumer was found, "factory" for a UnitFactory plan, "assembler" for a UnitAssembler plan, "none" when nothing matched.'),
        'prev_unit': a('Variant', '                prevReturn[0] = rec.upgrades.find(u -> u[1] == this)[0];', 'The reconstructor upgrade predecessor (UnitType.java:1356): the unit-type name string from rec.upgrades.find(u -> u[1] == this)[0], or null on the factory/assembler/none branches.'),
        'construct_time': a('float', '                timeReturn[0] = rec.constructTime;', 'The reconstructor constructTime (UnitType.java:1359): the time for the reconstructor branch.'),
        'consumer_items': a('Variant', '            return ci.items;', 'The ConsumeItems items (UnitType.java:1361): the precomputed ci.items, an Array of {"item", "amount"} dicts, for the reconstructor branch.'),
        'plan_time': a('float', '                    timeReturn[0] = plan.time;', 'The plan time (UnitType.java:1368/1380): plan.time for the factory/assembler branch.'),
        'plan_requirements': a('Array', '                return plan.requirements;', 'The plan requirements (UnitType.java:1370/1381): the precomputed plan.requirements, an Array of {"item", "amount"} dicts -- on the assembler branch each entry also carries "kind" ("block" / "unit") and the precomputed "requirements" expansion.'),
    }
    method_outputs = {
        'requirements': a('Variant', FORMULA, 'The requirements (UnitType.java:1361/1370/1393/1397): ci.items on the reconstructor branch, plan.requirements on the factory branch, the accumulated expansion on the assembler branch, null on the none branch.'),
        'prev_unit': a('Variant', '                prevReturn[0] = rec.upgrades.find(u -> u[1] == this)[0];', 'The prevReturn[0] out-param after this call (UnitType.java:1356): the reconstructor predecessor, or null on every other branch (Java only writes it on the reconstructor leg).'),
        'time': a('float', '                    timeReturn[0] = plan.time;', 'The timeReturn[0] out-param after this call (UnitType.java:1359/1368/1380): constructTime on the reconstructor branch, plan.time on the factory/assembler branches, 0.0 on the none branch (the caller initializes it to 0f and Java never writes it).'),
        'branch': a('String', '        if(rec != null && rec.findConsumer(i -> i instanceof ConsumeItems) instanceof ConsumeItems ci){', 'Which leg ran: "reconstructor" (UnitType.java:1354), "factory" (UnitType.java:1364), "assembler" (UnitType.java:1375), "none" (UnitType.java:1397).'),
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
        ('N2662', OWNER, 'source_unit_type_get_requirements_state', JAVA_FILE, 'mindustry.type.UnitType', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed UnitType.getRequirements(UnitType[], float[]) state from UnitType.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed UnitType.getRequirements(UnitType[], float[]) state from UnitType.java.'))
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
