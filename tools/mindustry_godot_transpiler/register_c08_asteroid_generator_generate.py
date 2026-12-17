"""AsteroidGenerator.generate() (N2833, bundled).

AsteroidGenerator.generate() is one of the six methods of N2833 (research C8-40 SLOT-B15, Tier B, canonical-only -- no /type/ source in this bundle, nothing mirrors into the type JSONs).

Frame (research C8-40 SLOT-B15): noise/chance-value descriptor confirmed by main thread at numbering N2833; noise/Rand values precomputed, no noise/Rand bit-exact port; no F1-F6, no twin-register.

FREE-check 6 steps at HEAD 744cf50f (2026-12-17): java_method full-form + prefix + bare shorthand (getEmissiveColor/join/connect/joinLiquid/connectLiquid/generate) 0-hit, decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2833 free. No twin; SerpuloPlanetGenerator.getColor(Vec3, Color) twin via N2787 is a different method and is NOT slotted here.

Bundled-slice note: the six N2833 methods (SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color), SerpuloPlanetGenerator.Room.join(int, int, int, int), SerpuloPlanetGenerator.Room.connect(Room), SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int), SerpuloPlanetGenerator.Room.connectLiquid(Room), AsteroidGenerator.generate()) have their own register scripts merging into the SAME N2833 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.

GD home per draft stem: SourcePlanetGeneratorState.gd (getEmissiveColor between getHeight and genTile, Room join/connect/joinLiquid/connectLiquid after Serpulo noise before Tantros block, AsteroidGenerator.generate after asteroid before getSectorSize). Room is a local class inside SerpuloPlanetGenerator.generate, java_method uses the Room qualified form. Canonical-only: no /type/ source, no mirror.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/planet/AsteroidGenerator.java'
PROOF = '/root/C08AsteroidGeneratorGenerateProof'
OWNER = 'SourcePlanetGeneratorState.source_asteroid_generator_generate_state'
PREFIX = 'source_asteroid_generator_generate_state'
TESTS = ['test_c08_asteroid_generator_generate_registration', 'test_all_c08_asteroid_generator_generate_input_evidence_is_exact', 'test_asteroid_generator_generate_state', 'test_reference_graph_and_actual_c08_asteroid_generator_generate']
SLICE_SOURCES = ['core/src/mindustry/maps/planet/AsteroidGenerator.java']
EXACT_EXPRS = ['    public void generate(){', '        seed = state.rules.sector.planet.id;', '        int sx = width/2, sy = height/2;', '        rand = new Rand(seed);', '        tiles.eachTile(t -> t.setFloor(background));', '        asteroid(sx, sy, rand.random(30, 50));', '        int amount = rand.random(min, max);', '        int smalls = rand.random(min, max) * 3;', '        decoration(0.017f);', '        oreAround(Blocks.oreLead, Blocks.stoneWall, 3, 70f, 0.6f * leadScale);', '        int spawnSide = rand.random(3);', '        int sizeOffset = width / 2 - 1;', '        Schematics.placeLaunchLoadout(sx, sy);', '        state.rules.dragMultiplier = 0.7f; //yes, space actually has 0 drag but true 0% drag is very annoying', '        state.rules.borderDarkness = false;', '        state.rules.waves = true;', '        state.rules.hideSpawns = false;', '        state.rules.spawns = Waves.generate(0.5f, rand, false, true, false);']
JAVA_METHOD = 'AsteroidGenerator.generate()'
JAVA_CLASS = 'mindustry.maps.planet.AsteroidGenerator'
DEFERRED = ['AsteroidGenerator.generate() Windows Godot proof -- debt in GOAL.md section 5: the N2833 proof runs headless on Linux here and waits for a Windows Godot run.', 'AsteroidGenerator.generate() FREE-check: FREE-check 6 steps at HEAD 744cf50f (2026-12-17): java_method full-form + prefix + bare shorthand (getEmissiveColor/join/connect/joinLiquid/connectLiquid/generate) 0-hit, decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2833 free. No twin; SerpuloPlanetGenerator.getColor(Vec3, Color) twin via N2787 is a different method and is NOT slotted here.', 'Frame (research C8-40 SLOT-B15): noise/chance-value descriptor confirmed by main thread at numbering N2833; noise/Rand values precomputed, no noise/Rand bit-exact port; no F1-F6, no twin-register.', "Bundled-slice note: the six N2833 methods (SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color), SerpuloPlanetGenerator.Room.join(int, int, int, int), SerpuloPlanetGenerator.Room.connect(Room), SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int), SerpuloPlanetGenerator.Room.connectLiquid(Room), AsteroidGenerator.generate()) have their own register scripts merging into the SAME N2833 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.", 'GD home per draft stem: SourcePlanetGeneratorState.gd (getEmissiveColor between getHeight and genTile, Room join/connect/joinLiquid/connectLiquid after Serpulo noise before Tantros block, AsteroidGenerator.generate after asteroid before getSectorSize). Room is a local class inside SerpuloPlanetGenerator.generate, java_method uses the Room qualified form. Canonical-only: no /type/ source, no mirror.', 'AsteroidGenerator.generate() live side effects are descriptor values only; no live entity/noise object is ported, callee results precomputed.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'planet_id': a('int', '        seed = state.rules.sector.planet.id;', 'Source-backed AsteroidGenerator.generate() field planet_id.'),
        'width': a('int', '        int sx = width/2, sy = height/2;', 'Source-backed AsteroidGenerator.generate() field width.'),
        'height': a('int', '        int sx = width/2, sy = height/2;', 'Source-backed AsteroidGenerator.generate() field height.'),
        'min': a('int', '        int amount = rand.random(min, max);', 'Source-backed AsteroidGenerator.generate() field min.'),
        'max': a('int', '        int amount = rand.random(min, max);', 'Source-backed AsteroidGenerator.generate() field max.'),
        'center_radius': a('int', '        asteroid(sx, sy, rand.random(30, 50));', 'Source-backed AsteroidGenerator.generate() field center_radius.'),
        'asteroids': a('Array', '            asteroid((int)ax, (int)ay, (int)radius);', 'Source-backed AsteroidGenerator.generate() field asteroids.'),
        'small_asteroids': a('Array', '            asteroid((int)ax, (int)ay, (int)radius);', 'Source-backed AsteroidGenerator.generate() field small_asteroids.'),
        'spawn_side': a('int', '        int spawnSide = rand.random(3);', 'Source-backed AsteroidGenerator.generate() field spawn_side.'),
        'sector_planet': a('Variant', '            planet = sector.planet;', 'Source-backed AsteroidGenerator.generate() field sector_planet.'),
        'waves_result': a('Variant', '        state.rules.spawns = Waves.generate(0.5f, rand, false, true, false);', 'Source-backed AsteroidGenerator.generate() field waves_result.'),
        'lead_scale': a('float', '        oreAround(Blocks.oreLead, Blocks.stoneWall, 3, 70f, 0.6f * leadScale);', 'Source-backed AsteroidGenerator.generate() field lead_scale.'),
        'copper_scale': a('float', '        ore(Blocks.oreCopper, Blocks.ferricStone, 5f, 0.8f * copperScale);', 'Source-backed AsteroidGenerator.generate() field copper_scale.'),
        'thorium_scl': a('float', '        ore(Blocks.oreThorium, Blocks.beryllicStone, 4f, 0.9f * thoriumScl);', 'Source-backed AsteroidGenerator.generate() field thorium_scl.'),
        'graphite_scale': a('float', '        wallOre(Blocks.carbonWall, Blocks.graphiticWall, 35f, 0.57f * graphiteScale);', 'Source-backed AsteroidGenerator.generate() field graphite_scale.'),
        'beryllium_scale': a('float', '        wallOre(Blocks.beryllicStoneWall, Blocks.wallOreBeryllium, 50f, 0.62f * berylliumScale);', 'Source-backed AsteroidGenerator.generate() field beryllium_scale.'),
    }
    method_outputs = {
        'seed': a('int', '        seed = state.rules.sector.planet.id;', 'Source-backed AsteroidGenerator.generate() field seed.'),
        'sx': a('int', '        int sx = width/2, sy = height/2;', 'Source-backed AsteroidGenerator.generate() field sx.'),
        'sy': a('int', '        int sx = width/2, sy = height/2;', 'Source-backed AsteroidGenerator.generate() field sy.'),
        'spawn_x': a('int', '        tiles.getn(sizeOffset * Geometry.d8edge[spawnSide].x + width/2, sizeOffset * Geometry.d8edge[spawnSide].y + height/2).setOverlay(Blocks.spawn);', 'Source-backed AsteroidGenerator.generate() field spawn_x.'),
        'spawn_y': a('int', '        tiles.getn(sizeOffset * Geometry.d8edge[spawnSide].x + width/2, sizeOffset * Geometry.d8edge[spawnSide].y + height/2).setOverlay(Blocks.spawn);', 'Source-backed AsteroidGenerator.generate() field spawn_y.'),
        'planet_background': a('Dictionary', '        state.rules.planetBackground = new PlanetParams(){{', 'Source-backed AsteroidGenerator.generate() field planet_background.'),
        'drag_multiplier': a('float', '        state.rules.dragMultiplier = 0.7f; //yes, space actually has 0 drag but true 0% drag is very annoying', 'Source-backed AsteroidGenerator.generate() field drag_multiplier.'),
        'border_darkness': a('bool', '        state.rules.borderDarkness = false;', 'Source-backed AsteroidGenerator.generate() field border_darkness.'),
        'waves': a('bool', '        state.rules.waves = true;', 'Source-backed AsteroidGenerator.generate() field waves.'),
        'hide_spawns': a('bool', '        state.rules.hideSpawns = false;', 'Source-backed AsteroidGenerator.generate() field hide_spawns.'),
        'spawns': a('Variant', '        state.rules.spawns = Waves.generate(0.5f, rand, false, true, false);', 'Source-backed AsteroidGenerator.generate() field spawns.'),
        'ops': a('Array', '        asteroid(sx, sy, rand.random(30, 50));', 'Source-backed AsteroidGenerator.generate() field ops.'),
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
    entries = [('N2833', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2833', {})
    source_symbols.upsert_source_slice(GODOT, 'N2833', dict(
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
