"""SerpuloTechTree.load() (N2846, C8-40 SLOT-C11 part 1, canonical-only).

Main thread split SLOT-C11 into two slices (Tier C heavy, C7/C9/C10 precedent): N2846 = SerpuloTechTree.load() only; UnitTypes.load() is the next slice, not here.
Frame: assign-list descriptor confirmed by main thread at numbering N2846 per B20 N2843, C10 N2844/N2845 ErekirTechTree.load precedent; TechTree traversal approved 2026-12-11 (N2705); 223 nodes (1 root + 202 node + 20 nodeProduce, 189 objectives on 69 nodes, max depth 11) in exact Java preorder as descriptor values, node/objective lambda bodies descriptor-result only, no gameplay body ported; no rebalance/cost-multiplier/context preamble in this body (unlike Erekir); no F1-F6, no twin-register.
FREE-check 6 steps at HEAD a5598701 (2026-12-18): java_method exact + prefix SerpuloTechTree.load( + shorthand/bare 0-hit (call-site SerpuloTechTree.load(); is dependency evidence in N2812, not claimed; serpulo_tech_tree_load leg string in createBaseContent descriptor is not a GD symbol), distinctive body lines 0-hit in ledger exact_exprs (generic decl shared, decl+body pair decides, not twin), registry stem 0-hit, planned files absent, GD symbol absent, N2846 free, ledger 2309 / registry 22177 before slice. No twin, no shorthand-credit.
Canonical-only: java_source has no /type/, mirror JSONs untouched.
GD home per draft: SourceTechTreeState.gd, appended after ErekirTechTree.load.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/content/SerpuloTechTree.java'
PROOF = '/root/C08SerpuloTechTreeLoadProof'
OWNER = 'SourceTechTreeState.source_serpulo_tech_tree_load_state'
PREFIX = 'source_serpulo_tech_tree_load_state'
TESTS = ['test_c08_serpulo_tech_tree_load_registration', 'test_all_c08_serpulo_tech_tree_load_input_evidence_is_exact', 'test_serpulo_tech_tree_load_state', 'test_reference_graph_and_actual_c08_serpulo_tech_tree_load']
SLICE_SOURCES = ['core/src/mindustry/content/SerpuloTechTree.java']
EXACT_EXPRS = ['    public static void load(){', '        Planets.serpulo.techTree = nodeRoot("serpulo", coreShard, () -> {', '            node(conveyor, () -> {', '                        node(advancedLaunchPad, Seq.with(new SectorComplete(extractionOutpost)), () -> {', '            node(coreFoundation, () -> {', '            node(mechanicalDrill, () -> {', '            node(duo, () -> {', '            node(groundFactory, () -> {', '            node(groundZero, () -> {', '            nodeProduce(Items.copper, () -> {']
JAVA_METHOD = 'SerpuloTechTree.load()'
JAVA_CLASS = 'mindustry.content.SerpuloTechTree'
DEFERRED = ['SerpuloTechTree.load() Windows Godot proof -- debt in GOAL.md section 5: the N2846 proof runs headless on Linux here and waits for a Windows Godot run.', 'SerpuloTechTree.load() FREE-check 6 steps at HEAD a5598701 (2026-12-18): java_method exact + prefix SerpuloTechTree.load( + shorthand/bare 0-hit, distinctive body lines 0-hit in ledger exact_exprs (generic decl shared, decl+body pair decides, not a twin), registry stem source_serpulo_tech_tree_load 0-hit, planned files absent, GD symbol absent, N2846 free, ledger 2309 / registry 22177 before slice. No twin, no shorthand-credit.', 'Dependency evidence not re-claimed: call-site SerpuloTechTree.load(); owned by N2812 createBaseContent.', 'Frame: assign-list descriptor confirmed by main thread at numbering N2846 per B20 N2843 and C10 N2844/N2845 precedent; TechTree traversal approved 2026-12-11 (N2705); 223 nodes in exact Java preorder with kind/parent/objective descriptor pairs, node/objective lambda bodies descriptor-result only, no gameplay body ported; no F1-F6, no twin-register.', 'SLOT-C11 split by main thread: N2846 SerpuloTechTree.load() only; UnitTypes.load() is the next slice, not here.', 'Canonical-only: java_source has no /type/, mirror JSONs untouched.', 'SerpuloTechTree.load() live side effects are descriptor values only; a throw at a node leg skips later legs and the techTree assignment (assigned only after nodeRoot returns).']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'throw_at': a('int', '    public static void load(){', 'Source-backed SerpuloTechTree.load() input throw_at.'),
        'error': a('Object', '    public static void load(){', 'Source-backed SerpuloTechTree.load() input error.')
    }
    method_outputs = {
        'assignments': a('Seq', '        Planets.serpulo.techTree = nodeRoot("serpulo", coreShard, () -> {', 'Source-backed SerpuloTechTree.load() output assignments.'),
        'kinds': a('Seq', '            nodeProduce(Items.copper, () -> {', 'Source-backed SerpuloTechTree.load() output kinds.'),
        'parents': a('Seq', '            node(conveyor, () -> {', 'Source-backed SerpuloTechTree.load() output parents.'),
        'objectives': a('Seq', '                        node(advancedLaunchPad, Seq.with(new SectorComplete(extractionOutpost)), () -> {', 'Source-backed SerpuloTechTree.load() output objectives.'),
        'root_name': a('String', '        Planets.serpulo.techTree = nodeRoot("serpulo", coreShard, () -> {', 'Source-backed SerpuloTechTree.load() output root_name.'),
        'root_content': a('UnlockableContent', '        Planets.serpulo.techTree = nodeRoot("serpulo", coreShard, () -> {', 'Source-backed SerpuloTechTree.load() output root_content.'),
        'tech_tree_assigned': a('boolean', '        Planets.serpulo.techTree = nodeRoot("serpulo", coreShard, () -> {', 'Source-backed SerpuloTechTree.load() output tech_tree_assigned.'),
        'throws': a('boolean', '    public static void load(){', 'Source-backed SerpuloTechTree.load() output throws.'),
        'completed': a('int', '    public static void load(){', 'Source-backed SerpuloTechTree.load() output completed.')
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
    entries = [('N2846', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2846', {})
    source_symbols.upsert_source_slice(GODOT, 'N2846', dict(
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
