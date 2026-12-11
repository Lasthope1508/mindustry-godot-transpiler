"""TechTree.node(UnlockableContent, ItemStack[], Seq<Objective>, Runnable) register (N2705, bundled).

TechTree.node(UnlockableContent, ItemStack[], Seq<Objective>, Runnable) is one of the six bundled TechTree core + TechNode traversal methods of N2705 (batch C8-45, C8-34 SLOT-B5, Tier B, canonical-only).
Frame (draft C8-34 SLOT-B5): the content descriptor, explicit requirements, objectives Seq or null, children token, precomputed constructor objectives and the flattened context descriptor; GD returns the built node descriptor.
Flattened-traversal frame (draft C8-34 section 6.2) APPROVED by the main thread for N2705: flattened node list {parent, children, content, objectives, database_tabs, shown_planets}, context stack descriptor, children_run flag instead of invoking a real Runnable.

NOT a twin-register: java_method `TechTree.node(UnlockableContent, ItemStack[], Seq<Objective>, Runnable)` is 0-hit in the ledger and the distinctive decl/body lines are 0-hit in ledger exact_exprs (main-thread FREE-check plus body-literal check at HEAD eb4c6411). One slice source for the method itself: core/src/mindustry/content/TechTree.java.

Bundled-slice note: this script registers ONLY TechTree.node(UnlockableContent, ItemStack[], Seq<Objective>, Runnable). The other five methods of N2705 (TechTree.nodeRoot(String, UnlockableContent, boolean, Runnable), TechTree.TechNode.each(Cons<TechNode>), TechTree.TechNode.addDatabaseTab(UnlockableContent), TechTree.TechNode.addPlanet(Planet), TechTree.TechNode.remove()) have their own register scripts and merge into the SAME N2705 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. Canonical-only: java_source content/TechTree.java has no /type/, so no type mirror contract.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/content/TechTree.java'
JAVA_CLASS = 'mindustry.content.TechTree'
PROOF = '/root/C08TechTreeNodeFullProof'
OWNER = 'SourceTechTreeState.source_tech_tree_node_full_state'
PREFIX = 'source_tech_tree_node_full'
TESTS = ['test_c08_tech_tree_node_full_registration', 'test_all_c08_tech_tree_node_full_input_evidence_is_exact', 'test_tech_tree_node_full_state', 'test_reference_graph_and_actual_c08_tech_tree_node_full']
SLICE_SOURCES = ['core/src/mindustry/content/TechTree.java']
EXACT_EXPRS = ['    public static TechNode node(UnlockableContent content, ItemStack[] requirements, Seq<Objective> objectives, Runnable children){', '        TechNode node = new TechNode(context, content, requirements);', '        if(objectives != null){', '            node.objectives.addAll(objectives);', '        if(context != null && context.content instanceof SectorPreset preset && !node.objectives.contains(o -> o instanceof SectorComplete sc && sc.preset == preset)){', '            node.objectives.insert(0, new SectorComplete(preset));', '        TechNode prev = context;', '        context = node;', '        children.run();', '        context = prev;', '        return node;']
JAVA_METHOD = 'TechTree.node(UnlockableContent, ItemStack[], Seq<Objective>, Runnable)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['TechTree.node(UnlockableContent, ItemStack[], Seq<Objective>, Runnable) Windows Godot proof -- debt in GOAL.md section 5: the N2705 proof runs headless on Linux here and waits for a Windows Godot run.', 'TechTree.node(UnlockableContent, ItemStack[], Seq<Objective>, Runnable) is CLEAN, verified at HEAD eb4c6411: java_method `TechTree.node(UnlockableContent, ItemStack[], Seq<Objective>, Runnable)` is 0-hit in the ledger, the distinctive decl/body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_tech_tree_node_full` symbols before this slice. No twin-register needed.', 'Flattened-traversal frame (draft C8-34 section 6.2) APPROVED by the main thread for N2705: flattened node list {parent, children, content, objectives, database_tabs, shown_planets}, context stack descriptor, children_run flag instead of invoking a real Runnable.', 'Frame (C8-34 SLOT-B5): the content descriptor, explicit requirements, objectives Seq or null, children token, precomputed constructor objectives and the flattened context descriptor; GD returns the built node descriptor. GD returns the result in the Dictionary envelope and never mutates frame inputs.', 'TRAP: SectorComplete is inserted at index 0 only when the context content is a SectorPreset AND no SectorComplete for that same preset is already present; null objectives add nothing but the insertion rule still applies.', 'The other five methods of the N2705 bundle (TechTree.nodeRoot(String, UnlockableContent, boolean, Runnable), TechTree.TechNode.each(Cons<TechNode>), TechTree.TechNode.addDatabaseTab(UnlockableContent), TechTree.TechNode.addPlanet(Planet), TechTree.TechNode.remove()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY TechTree.node(UnlockableContent, ItemStack[], Seq<Objective>, Runnable).', 'Canonical-only bundle: java_source is content/TechTree.java (no /type/), so no type mirror contract is created for N2705.']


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
        'content': a('Variant', '    public static TechNode node(UnlockableContent content, ItemStack[] requirements, Seq<Objective> objectives, Runnable children){', 'The content descriptor argument.'),
        'requirements': a('Array', '    public static TechNode node(UnlockableContent content, ItemStack[] requirements, Seq<Objective> objectives, Runnable children){', 'The explicit ItemStack requirements argument.'),
        'objectives': a('Variant', '        if(objectives != null){', 'The objectives Seq argument, or null.'),
        'children': a('Variant', '        children.run();', 'The children Runnable token, run with this node as context.'),
        'ctor_objectives': a('Array', '        TechNode node = new TechNode(context, content, requirements);', 'The precomputed constructor objectives (Research dependencies); the TechNode constructor itself is out of scope.'),
        'context': a('Dictionary', '        if(context != null && context.content instanceof SectorPreset preset && !node.objectives.contains(o -> o instanceof SectorComplete sc && sc.preset == preset)){', 'The flattened context descriptor {present, content, is_sector_preset}.'),
    }
    method_outputs = {
        'content': a('Variant', '        TechNode node = new TechNode(context, content, requirements);', 'The content descriptor of the built node.'),
        'requirements': a('Array', '    public static TechNode node(UnlockableContent content, ItemStack[] requirements, Seq<Objective> objectives, Runnable children){', 'The explicit requirements passed to the constructor.'),
        'objectives': a('Array', '            node.objectives.insert(0, new SectorComplete(preset));', 'Constructor objectives plus the argument objectives, with SectorComplete inserted at index 0 when the sector-parent rule fires.'),
        'children': a('Variant', '        children.run();', 'The children token run under this node as context.'),
        'children_run': a('bool', '        children.run();', 'Children run exactly once; pinned true.'),
        'sector_complete_inserted': a('bool', '            node.objectives.insert(0, new SectorComplete(preset));', 'Whether the missing sector parent dependency was inserted.'),
        'context_restored': a('bool', '        context = prev;', 'The previous context is restored after children run; pinned true.'),
    }
    return method_inputs, method_outputs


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

    entries = [
        ('N2705', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2705', {})
    source_symbols.upsert_source_slice(GODOT, 'N2705', dict(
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
