"""World.setSectorRules(Sector,boolean) (N2838, SLOT-B17).

World.setSectorRules(Sector,boolean) is one of six methods of N2838 (research C8-40 SLOT-B17, canonical-only -- no /type/ source, nothing mirrors).

Frame: entity/file descriptor confirmed by main thread at numbering N2838; entities/files/callee results are descriptor values, no live entity is ported; no F1-F6, no twin-register. Generic lines already owned by other slices are descriptor results here, not re-claimed as exact_exprs.

FREE-check 6 steps at HEAD f7ee1a87 (2026-12-17): java_method full-form 0-hit, prefix hits only sibling overloads already ported (World.loadMap(Map) N2776; Control.playMap/playSector shorthand N2737), bare shorthand only other classes, distinctive body lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2838 free. No twin.

GD home per draft stem: SourceWorldState.gd in Java order. Canonical-only: no /type/ source, no mirror. Pins: preset vs planet map name, darkness >= 3 skip, floor/overlay/liquid need static block but wallDrop does not, ObjectSet dedupe then sort by content type then id, limitMapArea saved/restored around scan, applyRules gets !saveInfo, saveInfo only when flag set.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/World.java'
PROOF = '/root/C08WorldSetSectorRulesProof'
OWNER = 'SourceWorldState.source_world_set_sector_rules_state'
PREFIX = 'source_world_set_sector_rules_state'
TESTS = ['test_c08_world_set_sector_rules_registration', 'test_all_c08_world_set_sector_rules_input_evidence_is_exact', 'test_world_set_sector_rules_state', 'test_reference_graph_and_actual_c08_world_set_sector_rules']
SLICE_SOURCES = ['core/src/mindustry/core/World.java']
EXACT_EXPRS = ['    private void setSectorRules(Sector sector, boolean saveInfo){', '        state.map = new Map(StringMap.of("name", sector.preset == null ? sector.planet.localizedName + "; Sector " + sector.id : sector.preset.localizedName));', '        sector.planet.generator.addWeather(sector, state.rules);', '        ObjectSet<UnlockableContent> content = new ObjectSet<>();', '        boolean border = state.rules.limitMapArea;', '        state.rules.limitMapArea = false;', '            if(getDarkness(tile.x, tile.y) >= 3){', '            Liquid liquid = tile.floor().liquidDrop;', '            if(tile.floor().itemDrop != null && tile.block().isStatic()) content.add(tile.floor().itemDrop);', '            if(tile.overlay().itemDrop != null && tile.block().isStatic()) content.add(tile.overlay().itemDrop);', '            if(tile.wallDrop() != null) content.add(tile.wallDrop());', '            if(liquid != null && tile.block().isStatic()) content.add(liquid);', '        state.rules.limitMapArea = border;', '        state.rules.cloudColor = sector.planet.landCloudColor;', '        state.rules.planet = sector.planet;', '        sector.planet.applyRules(state.rules, !saveInfo);', '        sector.info.resources = content.toSeq();', '        sector.info.resources.sort(Structs.comps(Structs.comparing(Content::getContentType), Structs.comparingInt(c -> c.id)));', '            sector.saveInfo();']
JAVA_METHOD = 'World.setSectorRules(Sector,boolean)'
JAVA_CLASS = 'mindustry.core.World'
DEFERRED = ['World.setSectorRules(Sector,boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2838 proof runs headless on Linux here and waits for a Windows Godot run.', 'World.setSectorRules(Sector,boolean) FREE-check: FREE-check 6 steps at HEAD f7ee1a87 (2026-12-17): java_method full-form 0-hit, prefix hits only sibling overloads already ported (World.loadMap(Map) N2776; Control.playMap/playSector shorthand N2737), bare shorthand only other classes, distinctive body lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2838 free. No twin.', 'Frame: entity/file descriptor confirmed by main thread at numbering N2838; entities/files/callee results are descriptor values, no live entity is ported; no F1-F6, no twin-register. Canonical-only: no /type/ source, no mirror.', 'Generic lines owned by other slices are descriptor results only here, not re-claimed as exact_exprs.', 'GD home per draft stem: SourceWorldState.gd in Java order. Canonical-only: no /type/ source, no mirror.', 'World.setSectorRules(Sector,boolean) live side effects are descriptor values only; no live entity/file object is ported, callee results precomputed.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'sector': a('Dictionary', '    private void setSectorRules(Sector sector, boolean saveInfo){', 'Source-backed World.setSectorRules(Sector,boolean) field sector.'),
        'save_info': a('bool', '    private void setSectorRules(Sector sector, boolean saveInfo){', 'Source-backed World.setSectorRules(Sector,boolean) field save_info.'),
        'tiles': a('Array', '            if(getDarkness(tile.x, tile.y) >= 3){', 'Source-backed World.setSectorRules(Sector,boolean) field tiles.'),
        'limit_map_area': a('bool', '        boolean border = state.rules.limitMapArea;', 'Source-backed World.setSectorRules(Sector,boolean) field limit_map_area.'),
    }
    method_outputs = {
        'ops': a('Array', '        sector.planet.generator.addWeather(sector, state.rules);', 'Source-backed World.setSectorRules(Sector,boolean) field ops.'),
        'map_name': a('String', '        state.map = new Map(StringMap.of("name", sector.preset == null ? sector.planet.localizedName + "; Sector " + sector.id : sector.preset.localizedName));', 'Source-backed World.setSectorRules(Sector,boolean) field map_name.'),
        'resources': a('Array', '        sector.info.resources = content.toSeq();', 'Source-backed World.setSectorRules(Sector,boolean) field resources.'),
        'content_seen': a('Array', '        ObjectSet<UnlockableContent> content = new ObjectSet<>();', 'Source-backed World.setSectorRules(Sector,boolean) field content_seen.'),
        'skipped_dark': a('int', '            if(getDarkness(tile.x, tile.y) >= 3){', 'Source-backed World.setSectorRules(Sector,boolean) field skipped_dark.'),
        'limit_map_area': a('bool', '        state.rules.limitMapArea = border;', 'Source-backed World.setSectorRules(Sector,boolean) field limit_map_area.'),
        'cloud_color': a('Variant', '        state.rules.cloudColor = sector.planet.landCloudColor;', 'Source-backed World.setSectorRules(Sector,boolean) field cloud_color.'),
        'env': a('Variant', '        sector.planet.applyRules(state.rules, !saveInfo);', 'Source-backed World.setSectorRules(Sector,boolean) field env.'),
        'apply_rules_generate': a('bool', '        sector.planet.applyRules(state.rules, !saveInfo);', 'Source-backed World.setSectorRules(Sector,boolean) field apply_rules_generate.'),
        'save_info_called': a('bool', '            sector.saveInfo();', 'Source-backed World.setSectorRules(Sector,boolean) field save_info_called.'),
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
    entries = [('N2838', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2838', {})
    source_symbols.upsert_source_slice(GODOT, 'N2838', dict(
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
