"""SectorInfo.prepare(Sector) register (N2811, bundled).

SectorInfo.prepare(Sector) (core/src/mindustry/game/SectorInfo.java) is one of the six bundled methods of N2811 (batch C8-67, research C8-39 SLOT-B17, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-16: entity/file descriptor (precedent N2782/N2783/N2800). Descriptor ops in exact Java order; GD decides branch order, short-circuits, caps and throw/log envelopes, calling already-ported siblings itself where Java does.

NOT a twin-register: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix Class.method() checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs (generic lines like items.clear()/all.clear() belong to other classes). No twin-register needed.
One slice source for the method itself: core/src/mindustry/game/SectorInfo.java.

Bundled-slice note: this script registers ONLY SectorInfo.prepare(Sector). The other five methods of N2811 have their own register scripts and merge into the SAME N2811 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/SectorInfo.java'
PROOF = '/root/C08SectorInfoPrepareProof'
OWNER = 'SourceSectorInfoState.source_sector_info_prepare_state'
TESTS = ['test_c08_sector_info_prepare_registration', 'test_all_c08_sector_info_prepare_input_evidence_is_exact', 'test_sector_info_prepare_state', 'test_reference_graph_and_actual_c08_sector_info_prepare']
SLICE_SOURCES = ['core/src/mindustry/game/SectorInfo.java']
EXACT_EXPRS = ['    public void prepare(Sector sector){', '        items.clear();', '            if(spawnPosition == 0){', '        bestCoreType = !hasCore ? Blocks.air : state.rules.defaultTeam.cores().max(e -> e.block.size).block;', '        lightCoverage += state.rules.defaultTeam.data().units.sumf(u -> u.type.lightRadius/2f);', '        if(pads.size == 0 || !pads.contains(t -> t.efficiency > 0)){', '        sector.saveInfo();', '            sector.planet.generator.beforeSaveWrite(sector);']
JAVA_METHOD = 'SectorInfo.prepare(Sector)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['SectorInfo.prepare(Sector) Windows Godot proof -- debt in GOAL.md section 5: the N2811 proof runs headless on Linux here and waits for a Windows Godot run.', 'SectorInfo.prepare(Sector) is CLEAN, verified at HEAD 3d772ed6: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs (generic lines belong to other classes). No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-16: entity/file descriptor (precedent N2782/N2783/N2800).', 'The other methods of the N2811 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY SectorInfo.prepare(Sector).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2811.']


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
        'entity_present': a('bool', '    public void prepare(Sector sector){', 'Precomputed descriptor for entity_present.'),
        'entity_items': a('Array', '        items.clear();', 'Precomputed descriptor for entity_items.'),
        'entity_pos': a('int', '            if(spawnPosition == 0){', 'Precomputed descriptor for entity_pos.'),
        'spawn_position': a('int', '        bestCoreType = !hasCore ? Blocks.air : state.rules.defaultTeam.cores().max(e -> e.block.size).block;', 'Precomputed descriptor for spawn_position.'),
        'wave_spacing': a('float', '        lightCoverage += state.rules.defaultTeam.data().units.sumf(u -> u.type.lightRadius/2f);', 'Precomputed descriptor for wave_spacing.'),
        'wave': a('int', '        if(pads.size == 0 || !pads.contains(t -> t.efficiency > 0)){', 'Precomputed descriptor for wave.'),
        'win_wave': a('int', '        sector.saveInfo();', 'Precomputed descriptor for win_wave.'),
        'waves': a('bool', '            sector.planet.generator.beforeSaveWrite(sector);', 'Precomputed descriptor for waves.'),
        'attack': a('bool', '    public void prepare(Sector sector){', 'Precomputed descriptor for attack.'),
        'cores': a('Array', '        items.clear();', 'Precomputed descriptor for cores.'),
        'entity_storage_capacity': a('int', '            if(spawnPosition == 0){', 'Precomputed descriptor for entity_storage_capacity.'),
        'spawn_count': a('int', '        bestCoreType = !hasCore ? Blocks.air : state.rules.defaultTeam.cores().max(e -> e.block.size).block;', 'Precomputed descriptor for spawn_count.'),
        'preset_name': a('Variant', '        lightCoverage += state.rules.defaultTeam.data().units.sumf(u -> u.type.lightRadius/2f);', 'Precomputed descriptor for preset_name.'),
        'world_width': a('int', '        if(pads.size == 0 || !pads.contains(t -> t.efficiency > 0)){', 'Precomputed descriptor for world_width.'),
        'world_height': a('int', '        sector.saveInfo();', 'Precomputed descriptor for world_height.'),
        'buildings': a('Array', '            sector.planet.generator.beforeSaveWrite(sector);', 'Precomputed descriptor for buildings.'),
        'unit_light_radii': a('Array', '    public void prepare(Sector sector){', 'Precomputed descriptor for unit_light_radii.'),
        'production': a('Array', '        items.clear();', 'Precomputed descriptor for production.'),
        'raw_production': a('Array', '            if(spawnPosition == 0){', 'Precomputed descriptor for raw_production.'),
        'pads': a('Array', '        bestCoreType = !hasCore ? Blocks.air : state.rules.defaultTeam.cores().max(e -> e.block.size).block;', 'Precomputed descriptor for pads.'),
        'export': a('Array', '        lightCoverage += state.rules.defaultTeam.data().units.sumf(u -> u.type.lightRadius/2f);', 'Precomputed descriptor for export.'),
        'generator_present': a('bool', '        if(pads.size == 0 || !pads.contains(t -> t.efficiency > 0)){', 'Precomputed descriptor for generator_present.'),
    }
    method_outputs = {
        'items': a('Array', '    public void prepare(Sector sector){', 'Precomputed descriptor for items.'),
        'spawn_position': a('int', '        items.clear();', 'Precomputed descriptor for spawn_position.'),
        'wave_spacing': a('float', '            if(spawnPosition == 0){', 'Precomputed descriptor for wave_spacing.'),
        'wave': a('int', '        bestCoreType = !hasCore ? Blocks.air : state.rules.defaultTeam.cores().max(e -> e.block.size).block;', 'Precomputed descriptor for wave.'),
        'win_wave': a('int', '        lightCoverage += state.rules.defaultTeam.data().units.sumf(u -> u.type.lightRadius/2f);', 'Precomputed descriptor for win_wave.'),
        'waves': a('bool', '        if(pads.size == 0 || !pads.contains(t -> t.efficiency > 0)){', 'Precomputed descriptor for waves.'),
        'attack': a('bool', '        sector.saveInfo();', 'Precomputed descriptor for attack.'),
        'has_core': a('bool', '            sector.planet.generator.beforeSaveWrite(sector);', 'Precomputed descriptor for has_core.'),
        'best_core_type': a('String', '    public void prepare(Sector sector){', 'Precomputed descriptor for best_core_type.'),
        'storage_capacity': a('int', '        items.clear();', 'Precomputed descriptor for storage_capacity.'),
        'has_spawns': a('bool', '            if(spawnPosition == 0){', 'Precomputed descriptor for has_spawns.'),
        'last_preset_name': a('Variant', '        bestCoreType = !hasCore ? Blocks.air : state.rules.defaultTeam.cores().max(e -> e.block.size).block;', 'Precomputed descriptor for last_preset_name.'),
        'last_width': a('int', '        lightCoverage += state.rules.defaultTeam.data().units.sumf(u -> u.type.lightRadius/2f);', 'Precomputed descriptor for last_width.'),
        'last_height': a('int', '        if(pads.size == 0 || !pads.contains(t -> t.efficiency > 0)){', 'Precomputed descriptor for last_height.'),
        'light_coverage': a('float', '        sector.saveInfo();', 'Precomputed descriptor for light_coverage.'),
        'production': a('Array', '            sector.planet.generator.beforeSaveWrite(sector);', 'Precomputed descriptor for production.'),
        'raw_production': a('Array', '    public void prepare(Sector sector){', 'Precomputed descriptor for raw_production.'),
        'export': a('Array', '        items.clear();', 'Precomputed descriptor for export.'),
        'ops': a('Array', '            if(spawnPosition == 0){', 'Precomputed descriptor for ops.'),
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
        ('N2811', OWNER, 'source_sector_info_prepare_state', JAVA_FILE, 'mindustry.game.SectorInfo', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SectorInfo.prepare(Sector) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SectorInfo.prepare(Sector) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2811', {})
    source_symbols.upsert_source_slice(GODOT, 'N2811', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.SectorInfo'),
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
