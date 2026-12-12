"""Universe.clearLoadoutInfo() register (N2727, bundled).

Universe.clearLoadoutInfo() (core/src/mindustry/game/Universe.java) is one of the six bundled
methods of N2727 (batch C8-50, C8-35 SLOT-B13, Tier B, CANONICAL-ONLY).
Frame (draft C8-35 SLOT-B13): current field descriptors in, cleared fields + settings-remove descriptor list out; the settings removal itself is not ported.

NOT a twin-register: java_method `Universe.clearLoadoutInfo()` is 0-hit in the ledger (exact, shorthand, raw-type and inner-class forms) and every distinctive body line is 0-hit as a full exact_expr line, so the decl+body pair is clean. Generic shared lines (reset decl vs N2682 TimerObjective.reset, save() call vs N2696/N2698, Block.setupRequirements shorthand N1304/N1305) are not twins. The registry has 0 `source_universe_clear_loadout_info` symbols before this slice. No twin-register needed.
One slice source for the method itself: core/src/mindustry/game/Universe.java.

Bundled-slice note: this script registers ONLY Universe.clearLoadoutInfo(). The other
five methods of N2727 (TechTree.TechNode.setupRequirements(ItemStack[]); TechTree.TechNode.reset(); MapObjectives.QuadMarker.setColor(int, double); MapObjectives.QuadMarker.setUv(int, double, double); Universe.getLaunchResources()) have their own register scripts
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
JAVA_FILE = 'core/src/mindustry/game/Universe.java'
PROOF = '/root/C08UniverseClearLoadoutInfoProof'
OWNER = 'SourceUniverseState.source_universe_clear_loadout_info_state'
TESTS = ['test_c08_universe_clear_loadout_info_registration', 'test_all_c08_universe_clear_loadout_info_input_evidence_is_exact', 'test_universe_clear_loadout_info_state', 'test_reference_graph_and_actual_c08_universe_clear_loadout_info']
SLICE_SOURCES = ['core/src/mindustry/game/Universe.java']
EXACT_EXPRS = ['    public void clearLoadoutInfo(){', '        lastLoadout = null;', '        lastLaunchResources = new ItemSeq();', '        Core.settings.remove("launch-resources-seq");', '        Core.settings.remove("lastloadout-core-shard");', '        Core.settings.remove("lastloadout-core-nucleus");', '        Core.settings.remove("lastloadout-core-foundation");']
JAVA_METHOD = 'Universe.clearLoadoutInfo()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Universe.clearLoadoutInfo() Windows Godot proof -- debt in GOAL.md section 5: the N2727 proof runs headless on Linux here and waits for a Windows Godot run.', 'Universe.clearLoadoutInfo() is CLEAN, verified at HEAD 826589ae: java_method `Universe.clearLoadoutInfo()` is 0-hit in the ledger (exact, shorthand, raw-type and inner-class forms) and every distinctive body line is 0-hit as a full exact_expr line, so the decl+body pair is clean. Generic shared lines (reset decl vs N2682, save() vs N2696/N2698, Block.setupRequirements N1304/N1305) are not twins. The registry has 0 `source_universe_clear_loadout_info` symbols before this slice. No twin-register needed.', 'Frame (C8-35 SLOT-B13): current field descriptors in, cleared fields + settings-remove descriptor list out; the settings removal itself is not ported.', 'The other five methods of the N2727 bundle (TechTree.TechNode.setupRequirements(ItemStack[]); TechTree.TechNode.reset(); MapObjectives.QuadMarker.setColor(int, double); MapObjectives.QuadMarker.setUv(int, double, double); Universe.getLaunchResources()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Universe.clearLoadoutInfo().', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2727.']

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
        'last_loadout': a('Variant', '        lastLoadout = null;', 'Current lastLoadout descriptor (any value; Java overwrites it).'),
        'last_launch_resources': a('Variant', '        lastLaunchResources = new ItemSeq();', 'Current lastLaunchResources descriptor (any value; Java replaces it).'),
    }
    method_outputs = {
        'last_loadout': a('Variant', '        lastLoadout = null;', 'Always null after the call.'),
        'last_launch_resources': a('Dictionary', '        lastLaunchResources = new ItemSeq();', 'A fresh empty ItemSeq descriptor {values: []}.'),
        'settings_removed': a('Array', '        Core.settings.remove("launch-resources-seq");', 'Settings keys removed, in Java order (descriptor; settings write not ported).'),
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
        ('N2727', OWNER, 'source_universe_clear_loadout_info', JAVA_FILE, 'mindustry.game.Universe', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Universe.clearLoadoutInfo() state from Universe.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Universe.clearLoadoutInfo() state from Universe.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2727', {})
    source_symbols.upsert_source_slice(GODOT, 'N2727', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.Universe'),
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
