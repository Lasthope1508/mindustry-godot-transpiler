"""TechTree.TechNode.setupRequirements(ItemStack[]) register (N2727, bundled).

TechTree.TechNode.setupRequirements(ItemStack[]) (core/src/mindustry/content/TechTree.java) is one of the six bundled
methods of N2727 (batch C8-50, C8-35 SLOT-B13, Tier B, CANONICAL-ONLY).
Frame (draft C8-35 SLOT-B13): requirements descriptor list {item,amount}; finished-amounts list precomputed (settings-read not ported), settings_present flag for the Core.settings == null leg; GD builds finished stacks and the req- settings keys.

NOT a twin-register: java_method `TechTree.TechNode.setupRequirements(ItemStack[])` is 0-hit in the ledger (exact, shorthand, raw-type and inner-class forms) and every distinctive body line is 0-hit as a full exact_expr line, so the decl+body pair is clean. Generic shared lines (reset decl vs N2682 TimerObjective.reset, save() call vs N2696/N2698, Block.setupRequirements shorthand N1304/N1305) are not twins. The registry has 0 `source_tech_node_setup_requirements` symbols before this slice. No twin-register needed.
One slice source for the method itself: core/src/mindustry/content/TechTree.java.

Bundled-slice note: this script registers ONLY TechTree.TechNode.setupRequirements(ItemStack[]). The other
five methods of N2727 (TechTree.TechNode.reset(); MapObjectives.QuadMarker.setColor(int, double); MapObjectives.QuadMarker.setUv(int, double, double); Universe.clearLoadoutInfo(); Universe.getLaunchResources()) have their own register scripts
and merge into the SAME N2727 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/content/TechTree.java'
PROOF = '/root/C08TechNodeSetupRequirementsProof'
OWNER = 'SourceTechTreeState.source_tech_node_setup_requirements_state'
TESTS = ['test_c08_tech_node_setup_requirements_registration', 'test_all_c08_tech_node_setup_requirements_input_evidence_is_exact', 'test_tech_node_setup_requirements_state', 'test_reference_graph_and_actual_c08_tech_node_setup_requirements']
SLICE_SOURCES = ['core/src/mindustry/content/TechTree.java']
EXACT_EXPRS = ['        public void setupRequirements(ItemStack[] requirements){', '            this.requirements = requirements;', '            this.finishedRequirements = new ItemStack[requirements.length];', '            for(int i = 0; i < requirements.length; i++){', '                finishedRequirements[i] = new ItemStack(requirements[i].item, Core.settings == null ? 0 : Core.settings.getInt("req-" + content.name + "-" + requirements[i].item.name));']
JAVA_METHOD = 'TechTree.TechNode.setupRequirements(ItemStack[])'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['TechTree.TechNode.setupRequirements(ItemStack[]) Windows Godot proof -- debt in GOAL.md section 5: the N2727 proof runs headless on Linux here and waits for a Windows Godot run.', 'TechTree.TechNode.setupRequirements(ItemStack[]) is CLEAN, verified at HEAD 826589ae: java_method `TechTree.TechNode.setupRequirements(ItemStack[])` is 0-hit in the ledger (exact, shorthand, raw-type and inner-class forms) and every distinctive body line is 0-hit as a full exact_expr line, so the decl+body pair is clean. Generic shared lines (reset decl vs N2682, save() vs N2696/N2698, Block.setupRequirements N1304/N1305) are not twins. The registry has 0 `source_tech_node_setup_requirements` symbols before this slice. No twin-register needed.', 'Frame (C8-35 SLOT-B13): requirements descriptor list {item,amount}; finished-amounts list precomputed (settings-read not ported), settings_present flag for the Core.settings == null leg; GD builds finished stacks and the req- settings keys.', 'The other five methods of the N2727 bundle (TechTree.TechNode.reset(); MapObjectives.QuadMarker.setColor(int, double); MapObjectives.QuadMarker.setUv(int, double, double); Universe.clearLoadoutInfo(); Universe.getLaunchResources()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY TechTree.TechNode.setupRequirements(ItemStack[]).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2727.']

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
        'requirements': a('Variant', '        public void setupRequirements(ItemStack[] requirements){', 'Requirement stack descriptors {item,amount} in Java array order; null models a null array (NPE).'),
        'content_name': a('String', '                finishedRequirements[i] = new ItemStack(requirements[i].item, Core.settings == null ? 0 : Core.settings.getInt("req-" + content.name + "-" + requirements[i].item.name));', 'content.name used in the settings key.'),
        'settings_present': a('bool', '                finishedRequirements[i] = new ItemStack(requirements[i].item, Core.settings == null ? 0 : Core.settings.getInt("req-" + content.name + "-" + requirements[i].item.name));', 'Core.settings != null; when false every finished amount is 0.'),
        'finished_amounts': a('Array', '                finishedRequirements[i] = new ItemStack(requirements[i].item, Core.settings == null ? 0 : Core.settings.getInt("req-" + content.name + "-" + requirements[i].item.name));', 'Precomputed Core.settings.getInt result per requirement, parallel to requirements; settings read itself is not ported.'),
    }
    method_outputs = {
        'requirements': a('Variant', '            this.requirements = requirements;', 'The requirements field after assignment (deep copy of the frame list).'),
        'finished_requirements': a('Variant', '            this.finishedRequirements = new ItemStack[requirements.length];', 'Finished stack descriptors {item,amount}, one per requirement.'),
        'settings_keys': a('Array', '                finishedRequirements[i] = new ItemStack(requirements[i].item, Core.settings == null ? 0 : Core.settings.getInt("req-" + content.name + "-" + requirements[i].item.name));', 'Settings keys read, in requirement order.'),
        'throws': a('bool', '        public void setupRequirements(ItemStack[] requirements){', 'True when requirements is null (Java NPE at requirements.length).'),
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
        ('N2727', OWNER, 'source_tech_node_setup_requirements', JAVA_FILE, 'mindustry.content.TechTree.TechNode', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TechTree.TechNode.setupRequirements(ItemStack[]) state from TechTree.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TechTree.TechNode.setupRequirements(ItemStack[]) state from TechTree.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2727', {})
    source_symbols.upsert_source_slice(GODOT, 'N2727', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.content.TechTree.TechNode'),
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
