"""PlanetGenerator.generate(Tiles,Sector,WorldParams) register (N2922, C8-51 SLOT-B1, canonical-only maps/). Descriptor frame. Semantics: assignment order tiles, seed=params.seedOffset+baseSeed (int wrap), sector=sec, width=tiles.width, height=tiles.height, rand.setSeed(sec.id+params.seedOffset+baseSeed) recomputed with int wrap (not the seed field). Explosion order: params null at seedOffset after tiles assigned; tiles null at tiles.width after tiles/seed/sector assigned; sec null at sec.id after width/height assigned. Row loop y outer x inner reuses one TileGen reset to stone/air/air per cell (TileGen.reset), position=sector.rect.project(x/(float)tiles.width, y/(float)tiles.height) float division with no 0.5 offset through the shared SectorRect.result vector overwritten each cell, virtual genTile(position, gen) callee-result per cell in row order, then tiles.set(x, y, new Tile(x, y, gen.floor, gen.overlay, gen.block)) overlay before block. genTile throw keeps earlier cells, current cell unset, final call skipped. Width/height zero or negative runs no cells but the final generate(tiles, params) (BasicGenerator.generate N2804 callee-result) is unconditional. SUBSTRING TRAP: PlanetGenerator.generate(Tiles, Sector, WorldParams) is a substring of BlankPlanetGenerator.generate(Tiles, Sector, WorldParams) ported at N2785 (override, different body); anchored exact/prefix java_method is 0-hit, NOT a twin, NOT shorthand-credit. Owned literal lines deferred, not re-claimed: declaration, this.tiles/this.sector/setSeed/generate(tiles, params) lines owner N2785, this.width/this.height owner N2804, inner for-x line owner N2725. FREE-check at HEAD 7c1bb225: java_method exact/prefix-anchored/shorthand 0-hit (substring hit only N2785), characteristic body literals 0-hit in exact_exprs except the owned lines above, registry stem and GD symbol 0-hit, planned register/test/proof files absent, N2922 free in ledger/GOAL/registry/git log, ledger 2385 / registry 24890 before slice. Canonical-only: maps/generators has no /type/ segment, no mirror contract hand-added (batch mirror comes from other slots, main thread runs it at batch end)."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/generators/PlanetGenerator.java'
PROOF = '/root/C08PlanetGeneratorGenerateTilesProof'
OWNER = 'SourcePlanetGeneratorState.source_planet_generator_generate_tiles_state'
PREFIX = 'source_planet_generator_generate_tiles_state'
TESTS = ['test_c08_planet_generator_generate_tiles_registration', 'test_all_c08_planet_generator_generate_tiles_input_evidence_is_exact', 'test_planet_generator_generate_tiles_state', 'test_reference_graph_and_actual_c08_planet_generator_generate_tiles']
SLICE_SOURCES = ['core/src/mindustry/maps/generators/PlanetGenerator.java']
EXACT_EXPRS = ['        this.seed = params.seedOffset + baseSeed;', '        TileGen gen = new TileGen();', '        for(int y = 0; y < height; y++){', '                gen.reset();', '                Vec3 position = sector.rect.project(x / (float)tiles.width, y / (float)tiles.height);', '                genTile(position, gen);', '                tiles.set(x, y, new Tile(x, y, gen.floor, gen.overlay, gen.block));']
JAVA_METHOD = 'PlanetGenerator.generate(Tiles,Sector,WorldParams)'
JAVA_CLASS = 'mindustry.maps.generators.PlanetGenerator'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['PlanetGenerator.generate(Tiles,Sector,WorldParams) Windows Godot proof -- debt in GOAL.md section 5: the N2922 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame (main-thread confirmed precedent): genTile virtual and generate(Tiles, WorldParams) are callee-result ops per cell/call; TileGen.reset modeled floor stone/block air/overlay air; sector.rect.project callee-result with shared result vector overwritten each cell.', 'SUBSTRING TRAP: PlanetGenerator.generate(Tiles, Sector, WorldParams) is a substring of BlankPlanetGenerator.generate(Tiles, Sector, WorldParams) ported at N2785 (override, different body); anchored exact/prefix java_method 0-hit, not a twin, not shorthand-credit.', 'Owned literal lines deferred, not re-claimed: declaration line, this.tiles = tiles;, this.sector = sec;, this.rand.setSeed(sec.id + params.seedOffset + baseSeed); and generate(tiles, params); owner N2785; this.width = tiles.width; and this.height = tiles.height; owner N2804; inner for-x line owner N2725.', 'Semantics: assignment order tiles, seed (int wrap), sector, width, height, rand reseeded recomputed; params null explodes at seedOffset after tiles assigned, tiles null at tiles.width after tiles/seed/sector, sec null at sec.id after width/height; row loop reset/project/genTile/tiles.set floor-overlay-block; genTile throw keeps earlier cells and skips the unconditional final generate; zero/negative dims still call it.', 'Canonical-only: maps/generators has no /type/ segment, no mirror contract hand-added for this slice; batch mirror comes from other C8-51 slots and runs at batch end by the main thread.', 'FREE-check at HEAD 7c1bb225: java_method exact/prefix-anchored/shorthand 0-hit (substring hit only N2785), characteristic body literals 0-hit in exact_exprs except owned lines deferred above, registry stem and GD symbol 0-hit, planned files absent, N2922 free in ledger/GOAL/registry/git log, ledger 2385 / registry 24890 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'tiles_null': a('bool', '        this.width = tiles.width;', 'True for a null tiles; reading tiles.width throws after tiles/seed/sector assigned.'),
        'tiles_token': a('Variant', '        this.tiles = tiles;', 'Tiles identity token assigned to the tiles field first.'),
        'tiles_width': a('int', '        this.width = tiles.width;', 'Tiles width assigned to the width field and used as the project divisor.'),
        'tiles_height': a('int', '        this.height = tiles.height;', 'Tiles height assigned to the height field and used as the project divisor.'),
        'sec_null': a('bool', '        this.rand.setSeed(sec.id + params.seedOffset + baseSeed);', 'True for a null sec; reading sec.id throws after width/height assigned.'),
        'sec_token': a('Variant', '        this.sector = sec;', 'Sector identity token assigned to the sector field.'),
        'sec_id': a('int', '        this.rand.setSeed(sec.id + params.seedOffset + baseSeed);', 'Sector id in the recomputed rand seed sum.'),
        'rect_null': a('bool', '                Vec3 position = sector.rect.project(x / (float)tiles.width, y / (float)tiles.height);', 'True for a null sector.rect; project throws at the first cell after gen reset.'),
        'params_null': a('bool', '        this.seed = params.seedOffset + baseSeed;', 'True for null params; reading seedOffset throws after tiles assigned.'),
        'params_seed_offset': a('int', '        this.seed = params.seedOffset + baseSeed;', 'WorldParams seedOffset in both seed sums, int wrap.'),
        'base_seed': a('int', '        this.seed = params.seedOffset + baseSeed;', 'PlanetGenerator baseSeed field in both seed sums, int wrap.'),
        'tiles_before': a('Variant', '        this.tiles = tiles;', 'Tiles field value before the call, kept only before the first assignment.'),
        'seed_before': a('int', '        this.seed = params.seedOffset + baseSeed;', 'Seed field value before the call, kept when params is null.'),
        'sector_before': a('Variant', '        this.sector = sec;', 'Sector field value before the call, kept when params is null.'),
        'width_before': a('int', '        this.width = tiles.width;', 'Width field value before the call, kept on early throws.'),
        'height_before': a('int', '        this.height = tiles.height;', 'Height field value before the call, kept on early throws.'),
        'rect_project_results': a('Array', '                Vec3 position = sector.rect.project(x / (float)tiles.width, y / (float)tiles.height);', 'Per-cell sector.rect.project callee results in row order; the Java result vector is shared and overwritten each cell.'),
        'gen_tile_results': a('Array', '                genTile(position, gen);', 'Per-cell virtual genTile callee results in row order: floor/overlay/block after the hook, or a throws flag; missing entries are the empty base hook leaving stone/air/air.'),
        'final_generate_throws': a('bool', '        generate(tiles, params);', 'True when the unconditional final two-arg generate callee throws.'),
    }
    method_outputs = {
        'tiles_after': a('Variant', '        this.tiles = tiles;', 'Tiles field after the call or partial assignment.'),
        'seed_after': a('int', '        this.seed = params.seedOffset + baseSeed;', 'Seed field after the call, int wrapped, or the before value on params null.'),
        'sector_after': a('Variant', '        this.sector = sec;', 'Sector field after the call or partial assignment.'),
        'width_after': a('int', '        this.width = tiles.width;', 'Width field after the call or partial assignment.'),
        'height_after': a('int', '        this.height = tiles.height;', 'Height field after the call or partial assignment.'),
        'rand_seed': a('Variant', '        this.rand.setSeed(sec.id + params.seedOffset + baseSeed);', 'Recomputed rand seed int wrapped, null when setSeed was not reached.'),
        'ops': a('Array', '                genTile(position, gen);', 'Ordered assignment, reset, project, genTile, tiles.set and final generate ops.'),
        'cells': a('Array', '                tiles.set(x, y, new Tile(x, y, gen.floor, gen.overlay, gen.block));', 'Tiles actually set in row order with floor, overlay, block in that order.'),
        'final_shared_position': a('Variant', '                Vec3 position = sector.rect.project(x / (float)tiles.width, y / (float)tiles.height);', 'Last shared rect result position snapshot, null when no cell projected.'),
        'final_generate_called': a('bool', '        generate(tiles, params);', 'True when the unconditional final two-arg generate was reached.'),
        'thrown_error': a('Variant', '                genTile(position, gen);', 'NullPointerException, GenTileThrow or GenerateThrow token, else null.'),
        'thrown_stage': a('Variant', '                genTile(position, gen);', 'params_seed_offset, tiles_width, sec_id, sector_rect_project, gen_tile or generate_tiles_params.'),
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
    entries = [
        ('N2922', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2922', {})
    source_symbols.upsert_source_slice(GODOT, 'N2922', dict(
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
