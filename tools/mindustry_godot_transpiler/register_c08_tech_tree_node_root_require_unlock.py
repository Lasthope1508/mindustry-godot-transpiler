"""TechTree.nodeRoot(String, UnlockableContent, boolean, Runnable) register (N2705, bundled).

TechTree.nodeRoot(String, UnlockableContent, boolean, Runnable) is one of the six bundled TechTree core + TechNode traversal methods of N2705 (batch C8-45, C8-34 SLOT-B5, Tier B, canonical-only).
Frame (draft C8-34 SLOT-B5): the root name, content descriptor, requireUnlock flag, children token, precomputed research requirements and the flattened roots list; GD returns the root descriptor plus the roots list with it appended.
Flattened-traversal frame (draft C8-34 section 6.2) APPROVED by the main thread for N2705: flattened node list {parent, children, content, objectives, database_tabs, shown_planets}, context stack descriptor, children_run flag instead of invoking a real Runnable.

NOT a twin-register: java_method `TechTree.nodeRoot(String, UnlockableContent, boolean, Runnable)` is 0-hit in the ledger and the distinctive decl/body lines are 0-hit in ledger exact_exprs (main-thread FREE-check plus body-literal check at HEAD eb4c6411). One slice source for the method itself: core/src/mindustry/content/TechTree.java.

Bundled-slice note: this script registers ONLY TechTree.nodeRoot(String, UnlockableContent, boolean, Runnable). The other five methods of N2705 (TechTree.node(UnlockableContent, ItemStack[], Seq<Objective>, Runnable), TechTree.TechNode.each(Cons<TechNode>), TechTree.TechNode.addDatabaseTab(UnlockableContent), TechTree.TechNode.addPlanet(Planet), TechTree.TechNode.remove()) have their own register scripts and merge into the SAME N2705 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. Canonical-only: java_source content/TechTree.java has no /type/, so no type mirror contract.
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
PROOF = '/root/C08TechTreeNodeRootRequireUnlockProof'
OWNER = 'SourceTechTreeState.source_tech_tree_node_root_require_unlock_state'
PREFIX = 'source_tech_tree_node_root_require_unlock'
TESTS = ['test_c08_tech_tree_node_root_require_unlock_registration', 'test_all_c08_tech_tree_node_root_require_unlock_input_evidence_is_exact', 'test_tech_tree_node_root_require_unlock_state', 'test_reference_graph_and_actual_c08_tech_tree_node_root_require_unlock']
SLICE_SOURCES = ['core/src/mindustry/content/TechTree.java']
EXACT_EXPRS = ['    public static TechNode nodeRoot(String name, UnlockableContent content, boolean requireUnlock, Runnable children){', '        var root = node(content, content.researchRequirements(), children);', '        root.name = name;', '        root.requiresUnlock = requireUnlock;', '        roots.add(root);', '        return root;']
JAVA_METHOD = 'TechTree.nodeRoot(String, UnlockableContent, boolean, Runnable)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['TechTree.nodeRoot(String, UnlockableContent, boolean, Runnable) Windows Godot proof -- debt in GOAL.md section 5: the N2705 proof runs headless on Linux here and waits for a Windows Godot run.', 'TechTree.nodeRoot(String, UnlockableContent, boolean, Runnable) is CLEAN, verified at HEAD eb4c6411: java_method `TechTree.nodeRoot(String, UnlockableContent, boolean, Runnable)` is 0-hit in the ledger, the distinctive decl/body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_tech_tree_node_root_require_unlock` symbols before this slice. No twin-register needed.', 'Flattened-traversal frame (draft C8-34 section 6.2) APPROVED by the main thread for N2705: flattened node list {parent, children, content, objectives, database_tabs, shown_planets}, context stack descriptor, children_run flag instead of invoking a real Runnable.', 'Frame (C8-34 SLOT-B5): the root name, content descriptor, requireUnlock flag, children token, precomputed research requirements and the flattened roots list; GD returns the root descriptor plus the roots list with it appended. GD returns the result in the Dictionary envelope and never mutates frame inputs.', 'TRAP: name and requiresUnlock are assigned AFTER the core builder runs children, and the root is appended to roots only after that; requireUnlock is the caller flag here, not hard-coded false as in the three-arg delegate N2701.', 'The other five methods of the N2705 bundle (TechTree.node(UnlockableContent, ItemStack[], Seq<Objective>, Runnable), TechTree.TechNode.each(Cons<TechNode>), TechTree.TechNode.addDatabaseTab(UnlockableContent), TechTree.TechNode.addPlanet(Planet), TechTree.TechNode.remove()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY TechTree.nodeRoot(String, UnlockableContent, boolean, Runnable).', 'Canonical-only bundle: java_source is content/TechTree.java (no /type/), so no type mirror contract is created for N2705.']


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
        'name': a('String', '    public static TechNode nodeRoot(String name, UnlockableContent content, boolean requireUnlock, Runnable children){', 'The root name argument.'),
        'content': a('Variant', '    public static TechNode nodeRoot(String name, UnlockableContent content, boolean requireUnlock, Runnable children){', 'The content descriptor argument.'),
        'require_unlock': a('bool', '    public static TechNode nodeRoot(String name, UnlockableContent content, boolean requireUnlock, Runnable children){', 'The requireUnlock flag argument.'),
        'children': a('Variant', '        var root = node(content, content.researchRequirements(), children);', 'The children Runnable token, run inside the core node builder.'),
        'research_requirements': a('Array', '        var root = node(content, content.researchRequirements(), children);', 'The precomputed researchRequirements of the content (twin callee N1311/12, body not quoted).'),
        'roots': a('Array', '        roots.add(root);', 'The flattened roots list before this root is appended.'),
    }
    method_outputs = {
        'name': a('String', '        root.name = name;', 'The root name assigned after construction.'),
        'content': a('Variant', '        var root = node(content, content.researchRequirements(), children);', 'The content descriptor of the root node.'),
        'require_unlock': a('bool', '        root.requiresUnlock = requireUnlock;', 'The requiresUnlock flag assigned from the argument.'),
        'requirements': a('Array', '        var root = node(content, content.researchRequirements(), children);', 'The precomputed research requirements passed to the core builder.'),
        'children': a('Variant', '        var root = node(content, content.researchRequirements(), children);', 'The children token forwarded to the core builder.'),
        'children_run': a('bool', '        var root = node(content, content.researchRequirements(), children);', 'The core node builder runs children; pinned true.'),
        'roots': a('Array', '        roots.add(root);', 'The roots list with the new root appended last; input list untouched.'),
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
