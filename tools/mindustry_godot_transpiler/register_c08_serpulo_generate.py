"""SerpuloPlanetGenerator.generate() (N2834, SLOT-C7 part 1).

SerpuloPlanetGenerator.generate() is the single method of N2834 (research C8-40 SLOT-C7 Tier C, canonical-only -- no /type/ source, nothing mirrors). Main thread split C7 into one method per slice at numbering: this slice is Serpulo only, ErekirPlanetGenerator.generate() goes to a later slice.

Frame (research C8-40 SLOT-C7): noise/chance-value descriptor confirmed by main thread at numbering N2834; noise/Rand values precomputed, no noise/Rand bit-exact port; no F1-F6, no twin-register. Local class Room methods were ported in N2833 and are descriptor results here, not re-claimed.

FREE-check 6 steps at HEAD 7b5dd2fa (2026-12-17): java_method full-form SerpuloPlanetGenerator.generate() + prefix + bare shorthand generate 0-hit, distinctive body lines 0-hit in ledger exact_exprs (decl line is generic, shared with other generate() slices N2794/N2806 -- anchored by distinctive body, decl+body pair is not a twin), registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2834 free. No twin; SerpuloPlanetGenerator.getColor(Vec3, Color) twin via N2787 is a different method and is NOT slotted here.

GD home per draft stem: SourcePlanetGeneratorState.gd, after noise (Java order: generate 243 after noise, before Room join of N2833). Canonical-only: no /type/ source, no mirror.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java'
PROOF = '/root/C08SerpuloGenerateProof'
OWNER = 'SourcePlanetGeneratorState.source_serpulo_generate_state'
PREFIX = 'source_serpulo_generate_state'
TESTS = ['test_c08_serpulo_generate_registration', 'test_all_c08_serpulo_generate_input_evidence_is_exact', 'test_serpulo_generate_state', 'test_reference_graph_and_actual_c08_serpulo_generate']
SLICE_SOURCES = ['core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java']
EXACT_EXPRS = ['    protected void generate(){', '        cells(4);', '        distort(10f, 12f);', '        float constraint = 1.3f;', '        float radius = width / 2f / Mathf.sqrt3;', '        int rooms = rand.random(2, 5);', '        int enemySpawns = rand.random(1, Math.max((int)(sector.threat * 4), 1));', '        float length = width/2.55f - rand.random(13, 23);', '            if(waterTiles <= 4 || (i + angleStep >= 360)){', '        int connections = rand.random(Math.max(rooms - 1, 1), rooms + 3);', '        cells(1);', '        boolean naval = (float)waters / total >= 0.19f;', '        distort(10f, 6f);', '        Seq<Block> ores = Seq.with(Blocks.oreCopper, Blocks.oreLead);', '        float poles = Math.abs(sector.tile.v.y);', '        if(rand.chance(0.25)){', '            frequencies.add(rand.random(-0.1f, 0.01f) - i * 0.01f + poles * 0.04f);', '        trimDark();', '        median(2);', '        inverseFloodFill(tiles.getn(spawn.x, spawn.y));', '        tech();', '        float difficulty = sector.threat;', '        int ruinCount = rand.random(-2, 4);', '        Schematics.placeLaunchLoadout(spawn.x, spawn.y);', '            state.rules.attackMode = sector.info.attack = true;', '            state.rules.winWave = sector.info.winWave = 10 + 5 * (int)Math.max(difficulty * 10, 1);', '        state.rules.waveSpacing = Mathf.lerp(60 * 65 * 2, 60f * 60f * 1f, Math.max(difficulty - waveTimeDec, 0f));', '        state.rules.waves = true;', '        state.rules.env = sector.planet.defaultEnv;', '        state.rules.enemyCoreBuildRadius = 600f;', '        state.rules.spawns = Waves.generate(difficulty, new Rand(sector.id), state.rules.attackMode, state.rules.attackMode && spawner.countGroundSpawns() == 0, naval);']
JAVA_METHOD = 'SerpuloPlanetGenerator.generate()'
JAVA_CLASS = 'mindustry.maps.planet.SerpuloPlanetGenerator'
DEFERRED = ['SerpuloPlanetGenerator.generate() Windows Godot proof -- debt in GOAL.md section 5: the N2834 proof runs headless on Linux here and waits for a Windows Godot run.', 'SerpuloPlanetGenerator.generate() FREE-check: FREE-check 6 steps at HEAD 7b5dd2fa (2026-12-17): java_method full-form + prefix + bare shorthand generate 0-hit, distinctive body lines 0-hit in ledger exact_exprs (generic decl shared N2794/N2806, anchored by body), registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2834 free. No twin; getColor twin via N2787 not slotted.', 'Frame (research C8-40 SLOT-C7): noise/chance-value descriptor confirmed by main thread at numbering N2834; noise/Rand values precomputed, no bit-exact port; no F1-F6, no twin-register. C7 split one method per slice: Serpulo here, Erekir later.', 'Room local-class join/connect/joinLiquid/connectLiquid ported N2834; descriptor results only here, bodies not re-claimed.', 'GD home per draft stem: SourcePlanetGeneratorState.gd after noise, before Room join (Java order). Canonical-only: no /type/ source, no mirror.', 'SerpuloPlanetGenerator.generate() live side effects are descriptor values only; no live tile/noise object is ported, callee results precomputed.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'width': a('int', '        float radius = width / 2f / Mathf.sqrt3;', 'Source-backed SerpuloPlanetGenerator.generate() field width.'),
        'height': a('int', '                midpoint.sub(width/2f, height/2f).limit(width / 2f / Mathf.sqrt3).add(width/2f, height/2f);', 'Source-backed SerpuloPlanetGenerator.generate() field height.'),
        'rooms': a('int', '        int rooms = rand.random(2, 5);', 'Source-backed SerpuloPlanetGenerator.generate() field rooms.'),
        'room_positions': a('Array', '            roomseq.add(new Room((int)rx, (int)ry, (int)rrad));', 'Source-backed SerpuloPlanetGenerator.generate() field room_positions.'),
        'sector_threat': a('float', '        int enemySpawns = rand.random(1, Math.max((int)(sector.threat * 4), 1));', 'Source-backed SerpuloPlanetGenerator.generate() field sector_threat.'),
        'enemy_spawns': a('int', '        int enemySpawns = rand.random(1, Math.max((int)(sector.threat * 4), 1));', 'Source-backed SerpuloPlanetGenerator.generate() field enemy_spawns.'),
        'spawn_candidates': a('Array', '            if(waterTiles <= 4 || (i + angleStep >= 360)){', 'Source-backed SerpuloPlanetGenerator.generate() field spawn_candidates.'),
        'connections': a('int', '        int connections = rand.random(Math.max(rooms - 1, 1), rooms + 3);', 'Source-backed SerpuloPlanetGenerator.generate() field connections.'),
        'connection_pairs': a('Array', '            roomseq.random(rand).connect(roomseq.random(rand));', 'Source-backed SerpuloPlanetGenerator.generate() field connection_pairs.'),
        'total': a('int', '        boolean naval = (float)waters / total >= 0.19f;', 'Source-backed SerpuloPlanetGenerator.generate() field total.'),
        'waters': a('int', '        boolean naval = (float)waters / total >= 0.19f;', 'Source-backed SerpuloPlanetGenerator.generate() field waters.'),
        'seed': a('int', '        if(Simplex.noise3d(seed, 2, 0.5, scl, sector.tile.v.x, sector.tile.v.y, sector.tile.v.z)*nmag + poles > 0.25f*addscl){', 'Source-backed SerpuloPlanetGenerator.generate() field seed.'),
        'sector_id': a('int', '        if(Simplex.noise3d(seed, 2, 0.5, scl, sector.tile.v.x + 2, sector.tile.v.y, sector.tile.v.z)*nmag + poles > 0.7f*addscl && sector.id != 218){', 'Source-backed SerpuloPlanetGenerator.generate() field sector_id.'),
        'poles': a('float', '        float poles = Math.abs(sector.tile.v.y);', 'Source-backed SerpuloPlanetGenerator.generate() field poles.'),
        'coal_noise': a('float', '        if(Simplex.noise3d(seed, 2, 0.5, scl, sector.tile.v.x, sector.tile.v.y, sector.tile.v.z)*nmag + poles > 0.25f*addscl){', 'Source-backed SerpuloPlanetGenerator.generate() field coal_noise.'),
        'titanium_noise': a('float', '        if(Simplex.noise3d(seed, 2, 0.5, scl, sector.tile.v.x + 1, sector.tile.v.y, sector.tile.v.z)*nmag + poles > 0.5f*addscl){', 'Source-backed SerpuloPlanetGenerator.generate() field titanium_noise.'),
        'thorium_noise': a('float', '        if(Simplex.noise3d(seed, 2, 0.5, scl, sector.tile.v.x + 2, sector.tile.v.y, sector.tile.v.z)*nmag + poles > 0.7f*addscl && sector.id != 218){', 'Source-backed SerpuloPlanetGenerator.generate() field thorium_noise.'),
        'scrap_chance': a('bool', '        if(rand.chance(0.25)){', 'Source-backed SerpuloPlanetGenerator.generate() field scrap_chance.'),
        'freq_randoms': a('Array', '            frequencies.add(rand.random(-0.1f, 0.01f) - i * 0.01f + poles * 0.04f);', 'Source-backed SerpuloPlanetGenerator.generate() field freq_randoms.'),
        'ruin_count': a('int', '        int ruinCount = rand.random(-2, 4);', 'Source-backed SerpuloPlanetGenerator.generate() field ruin_count.'),
        'ruin_placed': a('int', '                    placed ++;', 'Source-backed SerpuloPlanetGenerator.generate() field ruin_placed.'),
        'has_enemy_base': a('bool', '        if(sector.hasEnemyBase()){', 'Source-backed SerpuloPlanetGenerator.generate() field has_enemy_base.'),
        'ground_spawns': a('int', '        state.rules.spawns = Waves.generate(difficulty, new Rand(sector.id), state.rules.attackMode, state.rules.attackMode && spawner.countGroundSpawns() == 0, naval);', 'Source-backed SerpuloPlanetGenerator.generate() field ground_spawns.'),
        'default_env': a('int', '        state.rules.env = sector.planet.defaultEnv;', 'Source-backed SerpuloPlanetGenerator.generate() field default_env.'),
        'waves_result': a('Variant', '        state.rules.spawns = Waves.generate(difficulty, new Rand(sector.id), state.rules.attackMode, state.rules.attackMode && spawner.countGroundSpawns() == 0, naval);', 'Source-backed SerpuloPlanetGenerator.generate() field waves_result.'),
    }
    method_outputs = {
        'radius': a('float', '        float radius = width / 2f / Mathf.sqrt3;', 'Source-backed SerpuloPlanetGenerator.generate() field radius.'),
        'roomseq': a('Array', '        Seq<Room> roomseq = new Seq<>();', 'Source-backed SerpuloPlanetGenerator.generate() field roomseq.'),
        'spawn': a('Array', '                roomseq.add(spawn = new Room(cx, cy, rand.random(8, 15)));', 'Source-backed SerpuloPlanetGenerator.generate() field spawn.'),
        'enemies': a('Array', '        Seq<Room> enemies = new Seq<>();', 'Source-backed SerpuloPlanetGenerator.generate() field enemies.'),
        'spawn_attempts': a('int', '        for(int i = 0; i < 360; i+= angleStep){', 'Source-backed SerpuloPlanetGenerator.generate() field spawn_attempts.'),
        'enemy_spawns_max': a('int', '        int enemySpawns = rand.random(1, Math.max((int)(sector.threat * 4), 1));', 'Source-backed SerpuloPlanetGenerator.generate() field enemy_spawns_max.'),
        'connections_min': a('int', '        int connections = rand.random(Math.max(rooms - 1, 1), rooms + 3);', 'Source-backed SerpuloPlanetGenerator.generate() field connections_min.'),
        'connections_max': a('int', '        int connections = rand.random(Math.max(rooms - 1, 1), rooms + 3);', 'Source-backed SerpuloPlanetGenerator.generate() field connections_max.'),
        'naval': a('bool', '        boolean naval = (float)waters / total >= 0.19f;', 'Source-backed SerpuloPlanetGenerator.generate() field naval.'),
        'ores': a('Array', '        Seq<Block> ores = Seq.with(Blocks.oreCopper, Blocks.oreLead);', 'Source-backed SerpuloPlanetGenerator.generate() field ores.'),
        'frequencies': a('Array', '        FloatSeq frequencies = new FloatSeq();', 'Source-backed SerpuloPlanetGenerator.generate() field frequencies.'),
        'thorium_id_checked': a('bool', '        if(Simplex.noise3d(seed, 2, 0.5, scl, sector.tile.v.x + 2, sector.tile.v.y, sector.tile.v.z)*nmag + poles > 0.7f*addscl && sector.id != 218){', 'Source-backed SerpuloPlanetGenerator.generate() field thorium_id_checked.'),
        'ruin_placed_effective': a('int', '            int placed = 0;', 'Source-backed SerpuloPlanetGenerator.generate() field ruin_placed_effective.'),
        'attack_mode': a('bool', '            state.rules.attackMode = sector.info.attack = true;', 'Source-backed SerpuloPlanetGenerator.generate() field attack_mode.'),
        'win_wave': a('int', '            state.rules.winWave = sector.info.winWave = 10 + 5 * (int)Math.max(difficulty * 10, 1);', 'Source-backed SerpuloPlanetGenerator.generate() field win_wave.'),
        'wave_spacing': a('float', '        state.rules.waveSpacing = Mathf.lerp(60 * 65 * 2, 60f * 60f * 1f, Math.max(difficulty - waveTimeDec, 0f));', 'Source-backed SerpuloPlanetGenerator.generate() field wave_spacing.'),
        'waves': a('bool', '        state.rules.waves = true;', 'Source-backed SerpuloPlanetGenerator.generate() field waves.'),
        'env': a('int', '        state.rules.env = sector.planet.defaultEnv;', 'Source-backed SerpuloPlanetGenerator.generate() field env.'),
        'enemy_core_build_radius': a('float', '        state.rules.enemyCoreBuildRadius = 600f;', 'Source-backed SerpuloPlanetGenerator.generate() field enemy_core_build_radius.'),
        'waves_args': a('Array', '        state.rules.spawns = Waves.generate(difficulty, new Rand(sector.id), state.rules.attackMode, state.rules.attackMode && spawner.countGroundSpawns() == 0, naval);', 'Source-backed SerpuloPlanetGenerator.generate() field waves_args.'),
        'ground_spawns_evaluated': a('bool', '        state.rules.spawns = Waves.generate(difficulty, new Rand(sector.id), state.rules.attackMode, state.rules.attackMode && spawner.countGroundSpawns() == 0, naval);', 'Source-backed SerpuloPlanetGenerator.generate() field ground_spawns_evaluated.'),
        'spawns': a('Variant', '        state.rules.spawns = Waves.generate(difficulty, new Rand(sector.id), state.rules.attackMode, state.rules.attackMode && spawner.countGroundSpawns() == 0, naval);', 'Source-backed SerpuloPlanetGenerator.generate() field spawns.'),
        'ops': a('Array', '        cells(4);', 'Source-backed SerpuloPlanetGenerator.generate() field ops.'),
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
    entries = [('N2834', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2834', {})
    source_symbols.upsert_source_slice(GODOT, 'N2834', dict(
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
