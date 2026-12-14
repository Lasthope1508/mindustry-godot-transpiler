"""Universe.updatePlanet(Planet) (N2774, bundled).

Universe.updatePlanet(Planet) is one of the twelve Universe update +
asset-loader/dispose delegate methods of N2774
(research C8-38 SLOT-A1, Tier A, canonical-only --
no /type/ source in this bundle, nothing mirrors
into the type JSONs).

Frame: private recursive helper: position zeroed, addParentOffset callee-result vector added in GD, parent position added only when parent present, children recursed as descriptors in visited order.

GD home: stem convention -- universe_* in SourceUniverseState.gd, save_preview_loader_* in SourceSaveIOState.gd, map_preview_loader_* in SourceMapsState.gd, data_asset_cache_* in SourceDataAssetState.gd, scripts_* in SourceScriptsState.gd, mods_*/loaded_mod_* in SourceModsState.gd, schematics_* in SourceSchematicState.gd, control_* in SourceGameHeadlessState.gd; inserted in
Java order around existing siblings.
Canonical-only, no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 532b8ef1 (2026-12-14) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator), the
decl+body pair 0-hit in every slice's exact_exprs,
the registry has 0 `source_universe_update_planet_state` symbols,
planned files absent, and the GD symbol 0-hit
before this slice.

Bundled-slice note: this script registers ONLY
Universe.updatePlanet(Planet). The other eleven methods of the
bundle have their own register scripts and merge
into the SAME N2774 ledger entry (combined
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
JAVA_FILE = 'core/src/mindustry/game/Universe.java'
PROOF = '/root/C08UniverseUpdatePlanetProof'
OWNER = 'SourceUniverseState.source_universe_update_planet_state'
TESTS = ['test_c08_universe_update_planet_registration', 'test_all_c08_universe_update_planet_input_evidence_is_exact', 'test_universe_update_planet_state', 'test_reference_graph_and_actual_c08_universe_update_planet']
SLICE_SOURCES = [
    'core/src/mindustry/game/Universe.java',
]
EXACT_EXPRS = ['    private void updatePlanet(Planet planet){', '        planet.position.setZero();', '        planet.addParentOffset(planet.position);', '        if(planet.parent != null){', '            planet.position.add(planet.parent.position);', '        for(Planet child : planet.children){', '            updatePlanet(child);']
JAVA_METHOD = 'Universe.updatePlanet(Planet)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['Universe.updatePlanet(Planet) Windows Godot proof -- debt in GOAL.md section 5: the N2774 proof runs headless on Linux here and waits for a Windows Godot run.', 'Universe.updatePlanet(Planet) is CLEAN, verified FREE-check 6 steps at HEAD 532b8ef1 (2026-12-14): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand forms checked), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_universe_update_planet_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame (research C8-38 SLOT-A1): private recursive helper: position zeroed, addParentOffset callee-result vector added in GD, parent position added only when parent present, children recursed as descriptors in visited order.', "Bundled-slice note: this script registers ONLY Universe.updatePlanet(Planet). The twelve methods of the N2774 bundle (Universe.updateGlobal(), Universe.updatePlanet(Planet), Universe.updateLaunchResources(ItemSeq), SavePreviewLoader.loadAsync(AssetManager, String, Fi, TextureParameter), MapPreviewLoader.loadAsync(AssetManager, String, Fi, TextureParameter), MapPreviewLoader.loadSync(AssetManager, String, Fi, TextureParameter), DataAssetCache.load(), Scripts.dispose(), Mods.loadSync(), Mods.LoadedMod.dispose(), Schematics.loadSync(), Control.loadSync()) have their own register scripts and merge into the SAME N2774 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- universe_* in SourceUniverseState.gd, save_preview_loader_* in SourceSaveIOState.gd, map_preview_loader_* in SourceMapsState.gd, data_asset_cache_* in SourceDataAssetState.gd, scripts_* in SourceScriptsState.gd, mods_*/loaded_mod_* in SourceModsState.gd, schematics_* in SourceSchematicState.gd, control_* in SourceGameHeadlessState.gd; functions inserted in Java order around existing siblings. Canonical-only: no /type/ source in this bundle, no mirror.', 'Universe.updatePlanet(Planet) live side effects are descriptor ops only; no live Universe/loader/cache/mods/schematics/control object is ported.']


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
        'planet_name': a('String', '    private void updatePlanet(Planet planet){', 'Planet name token.'),
        'parent_offset': a('Array', '        planet.addParentOffset(planet.position);', 'addParentOffset callee result vector [x, y, z] added to the zeroed position.'),
        'parent_present': a('bool', '        if(planet.parent != null){', 'planet.parent non-null flag.'),
        'parent_position': a('Array', '            planet.position.add(planet.parent.position);', 'Parent position vector [x, y, z], added only when parent present.'),
        'children': a('Array', '        for(Planet child : planet.children){', 'Child planet names in visited order.'),
    }
    method_outputs = {
        'position': a('Array', '            planet.position.add(planet.parent.position);', 'Zero + parent offset + parent position when present, componentwise.'),
        'ops': a('Array', '            updatePlanet(child);', 'set_zero, add_parent_offset, optional add_parent_position, then update_planet per child.'),
        'children_updated': a('Array', '            updatePlanet(child);', 'Child names recursed into, visited order.'),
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
        ('N2774', OWNER, 'source_universe_update_planet_state', JAVA_FILE, 'mindustry.game.Universe', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Universe.updatePlanet(Planet) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Universe.updatePlanet(Planet) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2774', {})
    source_symbols.upsert_source_slice(GODOT, 'N2774', dict(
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
