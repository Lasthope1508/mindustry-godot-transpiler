"""TechTree.nodeProduce(UnlockableContent, Runnable) register (N2701, bundled).

TechTree.nodeProduce(UnlockableContent, Runnable) is one of the thirteen bundled type/content
delegates + setters methods of N2701 (batch C8-45,
C8-34 SLOT-A4, Tier A, MIRROR).
Frame (draft C8-34 SLOT-A4): the content descriptor, children token and precomputed research requirements; GD returns the descriptor with the fresh empty objectives list this overload creates (Produce is appended by the downstream overload).

NOT a twin-register: java_method `TechTree.nodeProduce(UnlockableContent, Runnable)` is 0-hit in
the ledger and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (main-thread FREE-check plus
body-literal check at HEAD 36c901d3). One slice source
for the method itself: core/src/mindustry/content/TechTree.java.

Bundled-slice note: this script registers ONLY
TechTree.nodeProduce(UnlockableContent, Runnable). The other twelve methods of N2701 (Planet.applyRules(Rules), Planet.preset(int, SectorPreset), Planet.getSector(Ray), StatusEffect.init(Runnable), ItemSeq.iterator(), MapLocales.containsProperty(String, String), TechTree.nodeRoot(String, UnlockableContent, Runnable), TechTree.node(UnlockableContent, Runnable), TechTree.node(UnlockableContent, ItemStack[], Runnable), TechTree.node(UnlockableContent, Seq<Objective>, Runnable), TechTree.node(UnlockableContent), TechTree.nodeProduce(UnlockableContent, Seq<Objective>, Runnable))
have their own register scripts and merge into the SAME
N2701 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in draft order. MIRROR bundle: mirror is bundle-level (java_source bundle contains /type/), so all 13 owners of N2701, including this content/ owner, join the merged type mirror contract keyed by the joined godot_owner.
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
PROOF = '/root/C08TechTreeNodeProduceProof'
OWNER = 'SourceTechTreeState.source_tech_tree_node_produce_state'
PREFIX = 'source_tech_tree_node_produce'
TESTS = ['test_c08_tech_tree_node_produce_registration', 'test_all_c08_tech_tree_node_produce_input_evidence_is_exact', 'test_tech_tree_node_produce_state', 'test_reference_graph_and_actual_c08_tech_tree_node_produce']
SLICE_SOURCES = ['core/src/mindustry/content/TechTree.java']
EXACT_EXPRS = ['    public static TechNode nodeProduce(UnlockableContent content, Runnable children){', '        return nodeProduce(content, new Seq<>(), children);']
JAVA_METHOD = 'TechTree.nodeProduce(UnlockableContent, Runnable)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['TechTree.nodeProduce(UnlockableContent, Runnable) Windows Godot proof -- debt in GOAL.md section 5: the N2701 proof runs headless on Linux here and waits for a Windows Godot run.', 'TechTree.nodeProduce(UnlockableContent, Runnable) is CLEAN, verified at HEAD 36c901d3: java_method `TechTree.nodeProduce(UnlockableContent, Runnable)` is 0-hit in the ledger, the distinctive decl/body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_tech_tree_node_produce` symbols before this slice. No twin-register needed.', 'Frame (C8-34 SLOT-A4): the content descriptor, children token and precomputed research requirements; GD returns the descriptor with the fresh empty objectives list this overload creates (Produce is appended by the downstream overload). GD returns the result in the Dictionary envelope and never mutates frame inputs.', 'TRAP: objectives start EMPTY here; the Produce append happens in nodeProduce(content, objectives, children), not this delegate.', 'The other twelve methods of the N2701 bundle (Planet.applyRules(Rules), Planet.preset(int, SectorPreset), Planet.getSector(Ray), StatusEffect.init(Runnable), ItemSeq.iterator(), MapLocales.containsProperty(String, String), TechTree.nodeRoot(String, UnlockableContent, Runnable), TechTree.node(UnlockableContent, Runnable), TechTree.node(UnlockableContent, ItemStack[], Runnable), TechTree.node(UnlockableContent, Seq<Objective>, Runnable), TechTree.node(UnlockableContent), TechTree.nodeProduce(UnlockableContent, Seq<Objective>, Runnable)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY TechTree.nodeProduce(UnlockableContent, Runnable).', 'MIRROR bundle: mirror is bundle-level (java_source bundle contains /type/), so all 13 owners of N2701, including this content/ owner, join the merged type mirror contract keyed by the joined godot_owner.']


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
        'content': a('Variant', '    public static TechNode nodeProduce(UnlockableContent content, Runnable children){', 'The content descriptor argument.'),
        'children': a('Variant', '        return nodeProduce(content, new Seq<>(), children);', 'The children Runnable token.'),
        'research_requirements': a('Array', '        return nodeProduce(content, new Seq<>(), children);', 'The precomputed researchRequirements the downstream overload resolves (twin callee N1311/12, body not quoted).'),
    }
    method_outputs = {
        'content': a('Variant', '        return nodeProduce(content, new Seq<>(), children);', 'The content descriptor forwarded.'),
        'requirements': a('Array', '        return nodeProduce(content, new Seq<>(), children);', 'The precomputed research requirements.'),
        'objectives': a('Array', '        return nodeProduce(content, new Seq<>(), children);', 'The fresh empty objectives Seq this overload creates.'),
        'children': a('Variant', '        return nodeProduce(content, new Seq<>(), children);', 'The children token forwarded.'),
        'children_run': a('bool', '        return nodeProduce(content, new Seq<>(), children);', 'The core node builder runs children; pinned true.'),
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
        ('N2701', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2701', {})
    source_symbols.upsert_source_slice(GODOT, 'N2701', dict(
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
