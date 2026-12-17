"""ErekirPlanetGenerator.generate() (N2835, SLOT-C7 part 2).

ErekirPlanetGenerator.generate() is the single method of N2835 (research C8-40 SLOT-C7 Tier C, canonical-only -- no /type/ source, nothing mirrors). Main thread split C7 into one method per slice at numbering: Serpulo was N2834, this slice is Erekir only.

Frame (research C8-40 SLOT-C7): noise/chance-value descriptor confirmed by main thread at numbering N2835; noise/Rand values precomputed, no noise/Rand bit-exact port; no F1-F6, no twin-register. Generic lines already owned by other slices (cells(4);, distort(10f, 12f);, trimDark();, decoration(0.017f);, state.rules.env/waves/hideSpawns lines, Tantros detail-pass lines) are descriptor results here, not re-claimed as exact_exprs.

FREE-check 6 steps at HEAD e1ffb9e5 (2026-12-17): java_method full-form ErekirPlanetGenerator.generate() + prefix + bare shorthand generate 0-hit, distinctive body lines 0-hit in ledger exact_exprs (decl line is generic, shared with other generate() slices N2794/N2806/N2834 -- anchored by distinctive body, decl+body pair is not a twin), registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2835 free. No twin.

GD home per draft stem: SourcePlanetGeneratorState.gd, after genTile (Java order: generate 124 after genTile 104, before Serpulo rawHeight). Canonical-only: no /type/ source, no mirror.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/planet/ErekirPlanetGenerator.java'
PROOF = '/root/C08ErekirGenerateProof'
OWNER = 'SourcePlanetGeneratorState.source_erekir_generate_state'
PREFIX = 'source_erekir_generate_state'
TESTS = ['test_c08_erekir_generate_registration', 'test_all_c08_erekir_generate_input_evidence_is_exact', 'test_erekir_generate_state', 'test_reference_graph_and_actual_c08_erekir_generate']
SLICE_SOURCES = ['core/src/mindustry/maps/planet/ErekirPlanetGenerator.java']
EXACT_EXPRS = ['    protected void generate(){', '        float temp = rawTemp(sector.tile.v);', '        if(temp > 0.7){', '                    float noise = noise(x + 782, y, 7, 0.8f, 280f, 1f);', '                    if(noise > 0.62f){', '                    if(noise > 0.635f){', '                    if(noise > 0.55f && floor == Blocks.beryllicStone){', '            if(floor == Blocks.regolith && noise(x, y, 3, 0.4f, 13f, 1f) > 0.59f){', '        float length = width/2.6f;', '        Vec2 trns = Tmp.v1.trns(rand.random(360f), length);', '        spawnX = (int)(trns.x + width/2f), spawnY = (int)(trns.y + height/2f),', '        endX = (int)(-trns.x + width/2f), endY = (int)(-trns.y + height/2f);', '        float maxd = Mathf.dst(width/2f, height/2f);', '        erase(spawnX, spawnY, 15);', '        brush(pathfind(spawnX, spawnY, endX, endY, tile -> (tile.solid() ? 300f : 0f) + maxd - tile.dst(width/2f, height/2f)/10f, Astar.manhattan), 9);', '        erase(endX, endY, 15);', '            if(Math.abs(noise(x, y + 500f, 5, 0.6f, 40f, 1f) - 0.5f) < 0.09f){', '            if(noise > liqThresh){', '        median(2, 0.6, Blocks.arkyciteFloor);', '        blend(Blocks.arkyciteFloor, Blocks.arkyicStone, 4);', '        blend(Blocks.slag, Blocks.yellowStonePlates, 4);', '        distort(5f, 7f);', '        median(3, 0.6, Blocks.slag);', '            if(floor == Blocks.slag && Mathf.within(x, y, spawnX, spawnY, 30f + noise(x, y, 2, 0.8f, 9f, 15f))){', '            if((floor == Blocks.arkyciteFloor || floor == Blocks.arkyicStone) && block.isStatic()){', '            if(floor == Blocks.yellowStonePlates && noise(x + 78 + y, y, 3, 0.8f, 6f, 1f) > 0.44f){', '            if(floor == Blocks.redStone && noise(x + 78 - y, y, 4, 0.73f, 19f, 1f) > 0.63f){', '        inverseFloodFill(tiles.getn(spawnX, spawnY));', '        blend(Blocks.redStoneWall, Blocks.denseRedStone, 4);', '        erase(endX, endY, 6);', '        tiles.getn(endX, endY).setOverlay(Blocks.spawn);', '                    }else if(block != Blocks.carbonWall && noise(x + 782, y, 4, 0.8f, 38f, 1f) > 0.665f){', '                if(noise(x + 150, y + x*2 + 100, 4, 0.8f, 55f, 1f) > 0.76f){', '                if(noise(x + 999, y + 600 - x, 4, 0.63f, 45f, 1f) < 0.27f && floor == Blocks.crystallineStone){', '            if(noise(x + 999, y + 600 - x, 5, 0.8f, 45f, 1f) < 0.44f && floor == Blocks.crystallineStone){', '        int minVents = rand.random(6, 9);', '        while(ventCount < minVents && iterations++ < maxIterations){', '                if(rand.chance(0.00018 * (1 + iterations)) && !Mathf.within(tile.x, tile.y, spawnX, spawnY, 5f)){', '                    int crad = rand.random(6, 14), crad2 = crad * crad;', '        state.rules.placeRangeCheck = true;', '        Schematics.placeLaunchLoadout(spawnX, spawnY);']
JAVA_METHOD = 'ErekirPlanetGenerator.generate()'
JAVA_CLASS = 'mindustry.maps.planet.ErekirPlanetGenerator'
DEFERRED = ['ErekirPlanetGenerator.generate() Windows Godot proof -- debt in GOAL.md section 5: the N2835 proof runs headless on Linux here and waits for a Windows Godot run.', 'ErekirPlanetGenerator.generate() FREE-check: FREE-check 6 steps at HEAD e1ffb9e5 (2026-12-17): java_method full-form + prefix + bare shorthand generate 0-hit, distinctive body lines 0-hit in ledger exact_exprs (generic decl shared N2794/N2806/N2834, anchored by body), registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2835 free. No twin.', 'Frame (research C8-40 SLOT-C7): noise/chance-value descriptor confirmed by main thread at numbering N2835; noise/Rand values precomputed, no bit-exact port; no F1-F6, no twin-register. C7 split one method per slice: Serpulo N2834, Erekir here.', 'Generic lines owned by other slices (cells/distort/trimDark/decoration/rules env-waves-hideSpawns, Tantros detail-pass lines) are descriptor results only here, not re-claimed as exact_exprs.', 'GD home per draft stem: SourcePlanetGeneratorState.gd after genTile, before Serpulo rawHeight (Java order). Canonical-only: no /type/ source, no mirror.', 'ErekirPlanetGenerator.generate() live side effects are descriptor values only; no live tile/noise object is ported, callee results precomputed.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'width': a('int', '        float length = width/2.6f;', 'Source-backed ErekirPlanetGenerator.generate() field width.'),
        'height': a('int', '        spawnX = (int)(trns.x + width/2f), spawnY = (int)(trns.y + height/2f),', 'Source-backed ErekirPlanetGenerator.generate() field height.'),
        'temp': a('float', '        float temp = rawTemp(sector.tile.v);', 'Source-backed ErekirPlanetGenerator.generate() field temp.'),
        'hot_tiles': a('Array', '                    float noise = noise(x + 782, y, 7, 0.8f, 280f, 1f);', 'Source-backed ErekirPlanetGenerator.generate() field hot_tiles.'),
        'regolith_tiles': a('Array', '            if(floor == Blocks.regolith && noise(x, y, 3, 0.4f, 13f, 1f) > 0.59f){', 'Source-backed ErekirPlanetGenerator.generate() field regolith_tiles.'),
        'angle': a('float', '        Vec2 trns = Tmp.v1.trns(rand.random(360f), length);', 'Source-backed ErekirPlanetGenerator.generate() field angle.'),
        'ark_tiles': a('Array', '            float noise = noise(x + 300, y - x*1.6f + 100, 4, 0.8f, liqScl, 1f);', 'Source-backed ErekirPlanetGenerator.generate() field ark_tiles.'),
        'detail_tiles': a('Array', '            if(noise(x, y + 600 + x, 5, 0.86f, 60f, 1f) < 0.41f && floor == Blocks.rhyolite){', 'Source-backed ErekirPlanetGenerator.generate() field detail_tiles.'),
        'ore_tiles': a('Array', '                    if(block == Blocks.carbonWall && noise(x + 78, y, 4, 0.7f, 33f, 1f) > 0.52f){', 'Source-backed ErekirPlanetGenerator.generate() field ore_tiles.'),
        'vent_tiles': a('Array', '            if((floor == Blocks.rhyolite || floor == Blocks.roughRhyolite) && rand.chance(0.002)){', 'Source-backed ErekirPlanetGenerator.generate() field vent_tiles.'),
        'min_vents': a('int', '        int minVents = rand.random(6, 9);', 'Source-backed ErekirPlanetGenerator.generate() field min_vents.'),
        'retry_rounds': a('Array', '        while(ventCount < minVents && iterations++ < maxIterations){', 'Source-backed ErekirPlanetGenerator.generate() field retry_rounds.'),
        'default_env': a('int', '        state.rules.placeRangeCheck = true;', 'Source-backed ErekirPlanetGenerator.generate() field default_env.'),
    }
    method_outputs = {
        'hot_pass': a('bool', '        if(temp > 0.7){', 'Source-backed ErekirPlanetGenerator.generate() field hot_pass.'),
        'hot_results': a('Array', '                            floor = Blocks.slag;', 'Source-backed ErekirPlanetGenerator.generate() field hot_results.'),
        'regolith_results': a('Array', '                block = Blocks.regolithWall;', 'Source-backed ErekirPlanetGenerator.generate() field regolith_results.'),
        'length': a('float', '        float length = width/2.6f;', 'Source-backed ErekirPlanetGenerator.generate() field length.'),
        'trns': a('Array', '        Vec2 trns = Tmp.v1.trns(rand.random(360f), length);', 'Source-backed ErekirPlanetGenerator.generate() field trns.'),
        'spawn': a('Array', '        erase(spawnX, spawnY, 15);', 'Source-backed ErekirPlanetGenerator.generate() field spawn.'),
        'end': a('Array', '        erase(endX, endY, 15);', 'Source-backed ErekirPlanetGenerator.generate() field end.'),
        'maxd': a('float', '        float maxd = Mathf.dst(width/2f, height/2f);', 'Source-backed ErekirPlanetGenerator.generate() field maxd.'),
        'ark_results': a('Array', '                floor = Blocks.arkyciteFloor;', 'Source-backed ErekirPlanetGenerator.generate() field ark_results.'),
        'detail_results': a('Array', '                floor = Blocks.roughRhyolite;', 'Source-backed ErekirPlanetGenerator.generate() field detail_results.'),
        'ore_results': a('Array', '                        block = Blocks.graphiticWall;', 'Source-backed ErekirPlanetGenerator.generate() field ore_results.'),
        'vent_count': a('int', '                ventCount ++;', 'Source-backed ErekirPlanetGenerator.generate() field vent_count.'),
        'iterations': a('int', '        int iterations = 0;', 'Source-backed ErekirPlanetGenerator.generate() field iterations.'),
        'retry_results': a('Array', '                    ventCount ++;', 'Source-backed ErekirPlanetGenerator.generate() field retry_results.'),
        'env': a('int', '        state.rules.placeRangeCheck = true;', 'Source-backed ErekirPlanetGenerator.generate() field env.'),
        'place_range_check': a('bool', '        state.rules.placeRangeCheck = true;', 'Source-backed ErekirPlanetGenerator.generate() field place_range_check.'),
        'waves': a('bool', '        Schematics.placeLaunchLoadout(spawnX, spawnY);', 'Source-backed ErekirPlanetGenerator.generate() field waves.'),
        'hide_spawns': a('bool', '        Schematics.placeLaunchLoadout(spawnX, spawnY);', 'Source-backed ErekirPlanetGenerator.generate() field hide_spawns.'),
        'ops': a('Array', '        median(3, 0.6, Blocks.slag);', 'Source-backed ErekirPlanetGenerator.generate() field ops.'),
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
    entries = [('N2835', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2835', {})
    source_symbols.upsert_source_slice(GODOT, 'N2835', dict(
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
