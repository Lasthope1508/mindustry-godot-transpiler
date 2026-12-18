"""ErekirTechTree.load() (N2845, C8-40 SLOT-C10 part 2, canonical-only).

Main thread split SLOT-C10 into two slices (Tier C heavy, C7/C9 precedent): N2845 = SectorPresets.load() done; N2845 = ErekirTechTree.load() only. SerpuloTechTree/UnitTypes load (C11) not here.
Frame: assign-list descriptor confirmed by main thread at numbering N2845 per createBaseContent precedent (N2812), B20 N2843, C10 part 1 N2845; TechTree traversal approved 2026-12-11 (N2705); 152 nodes (1 root + 133 node + 18 nodeProduce, 116 objectives) in exact Java preorder as descriptor values, node/objective lambda bodies descriptor-result only, no gameplay body ported; no F1-F6, no twin-register.
FREE-check 6 steps at HEAD aec414dc (2026-12-18): java_method exact + prefix ErekirTechTree.load( + shorthand/bare 0-hit (rebalance/rebalanceBullet separate methods N2802/N2724; call-site ErekirTechTree.load(); is dependency evidence in N2812, not claimed), distinctive body lines 0-hit in ledger exact_exprs (generic decl shared, decl+body pair decides, not twin), registry stem 0-hit, planned files absent, GD symbol absent, N2845 free, ledger 2308 / registry 22161 before slice. No twin, no shorthand-credit.
Canonical-only: java_source has no /type/, mirror JSONs untouched.
GD home per draft: SourceTechTreeState.gd, appended after rebalance.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/content/ErekirTechTree.java'
PROOF = '/root/C08ErekirTechTreeLoadProof'
OWNER = 'SourceTechTreeState.source_erekir_tech_tree_load_state'
PREFIX = 'source_erekir_tech_tree_load_state'
TESTS = ['test_c08_erekir_tech_tree_load_registration', 'test_all_c08_erekir_tech_tree_load_input_evidence_is_exact', 'test_erekir_tech_tree_load_state', 'test_reference_graph_and_actual_c08_erekir_tech_tree_load']
SLICE_SOURCES = ['core/src/mindustry/content/ErekirTechTree.java']
EXACT_EXPRS = ['    public static void load(){', '        rebalance();', '        Seq<Objective> erekirSector = Seq.with(new OnPlanet(Planets.erekir));', '        for(var item : content.items()) costMultipliers.put(item, 0.9f);', '        costMultipliers.put(Items.oxide, 0.5f);', '        costMultipliers.put(Items.phaseFabric, 0.2f);', '        Planets.erekir.techTree = nodeRoot("erekir", coreBastion, true, () -> {', '            context().researchCostMultipliers = costMultipliers;', '            node(duct, erekirSector, () -> {', '            node(onset, () -> {', '            nodeProduce(Items.beryllium, () -> {']
JAVA_METHOD = 'ErekirTechTree.load()'
JAVA_CLASS = 'mindustry.content.ErekirTechTree'
DEFERRED = ['ErekirTechTree.load() Windows Godot proof -- debt in GOAL.md section 5: the N2845 proof runs headless on Linux here and waits for a Windows Godot run.', 'ErekirTechTree.load() FREE-check 6 steps at HEAD aec414dc (2026-12-18): java_method exact + prefix ErekirTechTree.load( + shorthand/bare 0-hit (rebalance/rebalanceBullet are separate methods owned by N2802/N2724, only the rebalance() call line here), distinctive body lines 0-hit in ledger exact_exprs (generic decl shared, decl+body pair decides, not a twin), registry stem source_erekir_tech_tree_load 0-hit, planned files absent, GD symbol absent, N2845 free, ledger 2308 / registry 22161 before slice. No twin, no shorthand-credit.', 'Dependency evidence not re-claimed: call-site ErekirTechTree.load(); owned by N2812 createBaseContent; rebalance() declaration/body owned by N2802, only its call line inside this body is claimed here.', 'Frame: assign-list descriptor confirmed by main thread at numbering N2845 per createBaseContent precedent (N2812), B20 N2843 and C10 part 1 N2845; TechTree traversal approved 2026-12-11 (N2705); 152 nodes in exact Java preorder with kind/parent/objective descriptor pairs, node/objective lambda bodies descriptor-result only, no gameplay body ported; no F1-F6, no twin-register.', 'SLOT-C10 split by main thread: N2845 SectorPresets.load() done, N2845 ErekirTechTree.load() only; SerpuloTechTree/UnitTypes load are C11, not here.', 'Canonical-only: java_source has no /type/, mirror JSONs untouched.', 'ErekirTechTree.load() live side effects are descriptor values only; a throw at a node leg skips later legs and the techTree assignment.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'throw_at': a('int', '    public static void load(){', 'Source-backed ErekirTechTree.load() input throw_at.'),
        'error': a('Object', '    public static void load(){', 'Source-backed ErekirTechTree.load() input error.')
    }
    method_outputs = {
        'assignments': a('Seq', '        Planets.erekir.techTree = nodeRoot("erekir", coreBastion, true, () -> {', 'Source-backed ErekirTechTree.load() output assignments.'),
        'kinds': a('Seq', '            nodeProduce(Items.beryllium, () -> {', 'Source-backed ErekirTechTree.load() output kinds.'),
        'parents': a('Seq', '            node(duct, erekirSector, () -> {', 'Source-backed ErekirTechTree.load() output parents.'),
        'objectives': a('Seq', '        Seq<Objective> erekirSector = Seq.with(new OnPlanet(Planets.erekir));', 'Source-backed ErekirTechTree.load() output objectives.'),
        'root_name': a('String', '        Planets.erekir.techTree = nodeRoot("erekir", coreBastion, true, () -> {', 'Source-backed ErekirTechTree.load() output root_name.'),
        'root_content': a('UnlockableContent', '        Planets.erekir.techTree = nodeRoot("erekir", coreBastion, true, () -> {', 'Source-backed ErekirTechTree.load() output root_content.'),
        'root_flag': a('boolean', '        Planets.erekir.techTree = nodeRoot("erekir", coreBastion, true, () -> {', 'Source-backed ErekirTechTree.load() output root_flag.'),
        'rebalance_called': a('boolean', '        rebalance();', 'Source-backed ErekirTechTree.load() output rebalance_called.'),
        'cost_default': a('float', '        for(var item : content.items()) costMultipliers.put(item, 0.9f);', 'Source-backed ErekirTechTree.load() output cost_default.'),
        'cost_overrides': a('Seq', '        costMultipliers.put(Items.oxide, 0.5f);', 'Source-backed ErekirTechTree.load() output cost_overrides.'),
        'context_cost_assigned': a('boolean', '            context().researchCostMultipliers = costMultipliers;', 'Source-backed ErekirTechTree.load() output context_cost_assigned.'),
        'tech_tree_assigned': a('boolean', '        Planets.erekir.techTree = nodeRoot("erekir", coreBastion, true, () -> {', 'Source-backed ErekirTechTree.load() output tech_tree_assigned.'),
        'throws': a('boolean', '    public static void load(){', 'Source-backed ErekirTechTree.load() output throws.'),
        'completed': a('int', '    public static void load(){', 'Source-backed ErekirTechTree.load() output completed.')
    }
    return method_inputs, method_outputs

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


def verify():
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
    entries = [('N2845', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        all_names.extend(names)
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2845', {})
    source_symbols.upsert_source_slice(GODOT, 'N2845', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), JAVA_CLASS),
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
