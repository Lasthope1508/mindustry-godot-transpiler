"""ErekirPlanetGenerator.genTile(Vec3, TileGen) (N2805, bundled).

ErekirPlanetGenerator.genTile(Vec3, TileGen) is one of the six methods of N2805
(research C8-39 SLOT-B10, canonical-only --
maps/planet/ has no /type/, nothing mirrors
into the type JSONs).

MAIN THREAD XÁC NHẬN conditional noise-value descriptor frame khi cấp số 2026-12-16 (noise-value precomputed, tiền lệ N2785-N2787) -- recorded here and in deferred. SerpuloPlanetGenerator.getColor(Vec3, Color) LOẠI khỏi slot (twin qua N2787), không đụng.

Frame: noise/chance-value descriptor; chance short-circuit, ridged strict thresholds, carbon after wall.

GD home: stem convention -- SourcePlanetGeneratorState.gd
in Java order erekir genTile 104 after rawTemp 60, serpulo rawHeight 67 before onSectorCaptured 72, serpulo getHeight 127/genTile 182/getBlock 194/noise 237 after getLockedText 110 before Tantros getHeight.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 6a44188f (2026-12-16) verified the
java_method exact 0-hit in the ledger
(whitespace-normalized, `(` terminator, prefix
0-hit), the decl+body pair 0-hit in every
slice's exact_exprs (decl hits are other
classes: Erekir rawHeight/getHeight N2787,
PlanetGenerator.noise N2794), the registry has 0
`source_erekir_planet_generator_gen_tile_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
ErekirPlanetGenerator.genTile(Vec3, TileGen). The other methods of the bundle have their
own register scripts and merge into the SAME
N2805 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/planet/ErekirPlanetGenerator.java'
PROOF = '/root/C08ErekirPlanetGeneratorGenTileProof'
OWNER = 'SourcePlanetGeneratorState.source_erekir_planet_generator_gen_tile_state'
TESTS = ['test_c08_erekir_planet_generator_gen_tile_registration', 'test_all_c08_erekir_planet_generator_gen_tile_input_evidence_is_exact', 'test_erekir_planet_generator_gen_tile_state', 'test_reference_graph_and_actual_c08_erekir_planet_generator_gen_tile']
SLICE_SOURCES = [
    'core/src/mindustry/maps/planet/ErekirPlanetGenerator.java',
]
EXACT_EXPRS = ['    public void genTile(Vec3 position, TileGen tile){', '        tile.floor = getBlock(position);', '        if(tile.floor == Blocks.rhyolite && rand.chance(0.01)){', '            tile.floor = Blocks.rhyoliteCrater;', '        tile.block = tile.floor.asFloor().wall;', '        if(Ridged.noise3d(seed + 1, position.x, position.y, position.z, 2, airScl) > airThresh){', '        if(Ridged.noise3d(seed + 2, position.x, position.y + 4f, position.z, 3, 6f) > 0.6){', '            tile.floor = Blocks.carbonStone;']
JAVA_METHOD = 'ErekirPlanetGenerator.genTile(Vec3, TileGen)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ErekirPlanetGenerator.genTile(Vec3, TileGen) Windows Godot proof -- debt in GOAL.md section 5: the N2805 proof runs headless on Linux here and waits for a Windows Godot run.', 'ErekirPlanetGenerator.genTile(Vec3, TileGen) is CLEAN, verified FREE-check 6 steps at HEAD 6a44188f (2026-12-16): java_method exact 0-hit (whitespace-normalized, `(` terminator, prefix 0-hit), decl+body pair 0-hit in ledger exact_exprs (decl hits other classes Erekir N2787 / PlanetGenerator.noise N2794), registry 0 source_erekir_planet_generator_gen_tile_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed. SerpuloPlanetGenerator.getColor(Vec3, Color) excluded from slot (twin via N2787).', 'Frame: noise/chance-value descriptor; chance short-circuit, ridged strict thresholds, carbon after wall. MAIN THREAD XÁC NHẬN conditional noise-value descriptor frame khi cấp số 2026-12-16 (noise-value precomputed, tiền lệ N2785-N2787) -- recorded here and in deferred. (research C8-39 SLOT-B10)', 'Canonical-only slice: maps/planet/ has no /type/ segment, so nothing mirrors into the type JSONs.', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2805 bundle (SerpuloPlanetGenerator.rawHeight(Vec3), SerpuloPlanetGenerator.getHeight(Vec3), ErekirPlanetGenerator.genTile(Vec3, TileGen), SerpuloPlanetGenerator.genTile(Vec3, TileGen), SerpuloPlanetGenerator.getBlock(Vec3, boolean), SerpuloPlanetGenerator.noise(float, float, double, double, double, double)) have their own register scripts and merge into the SAME N2805 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; '); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- SourcePlanetGeneratorState.gd in Java order erekir genTile 104 after rawTemp 60, serpulo rawHeight 67 before onSectorCaptured 72, serpulo getHeight 127/genTile 182/getBlock 194/noise 237 after getLockedText 110 before Tantros getHeight. Canonical-only: no /type/, no mirror.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'seed': a('int', '        if(Ridged.noise3d(seed + 1, position.x, position.y, position.z, 2, airScl) > airThresh){', 'Generator seed descriptor.'),
        'position': a('Vector3', '        tile.floor = getBlock(position);', 'Tile position.'),
        'block': a('String', '        tile.floor = getBlock(position);', 'getBlock callee result token.'),
        'floor_wall': a('String', '        tile.block = tile.floor.asFloor().wall;', 'Wall of the getBlock floor.'),
        'crater_wall': a('String', '        tile.block = tile.floor.asFloor().wall;', 'Wall of rhyoliteCrater.'),
        'chance_result': a('bool', '        if(tile.floor == Blocks.rhyolite && rand.chance(0.01)){', 'Precomputed rand.chance(0.01).'),
        'air_thresh': a('float', '        if(Ridged.noise3d(seed + 1, position.x, position.y, position.z, 2, airScl) > airThresh){', 'airThresh static (0.13f).'),
        'air_scl': a('float', '        if(Ridged.noise3d(seed + 1, position.x, position.y, position.z, 2, airScl) > airThresh){', 'airScl static (14).'),
        'ridged_air': a('float', '        if(Ridged.noise3d(seed + 1, position.x, position.y, position.z, 2, airScl) > airThresh){', 'Precomputed Ridged air value.'),
        'ridged_carbon': a('float', '        if(Ridged.noise3d(seed + 2, position.x, position.y + 4f, position.z, 3, 6f) > 0.6){', 'Precomputed Ridged carbon value.'),
    }
    method_outputs = {
        'floor': a('String', '            tile.floor = Blocks.carbonStone;', 'Final tile floor token.'),
        'block': a('String', '        tile.block = tile.floor.asFloor().wall;', 'Final tile block token.'),
        'chance_checked': a('bool', '        if(tile.floor == Blocks.rhyolite && rand.chance(0.01)){', 'Chance leg evaluated (rhyolite only).'),
        'ops': a('Array', '        tile.floor = getBlock(position);', 'Descriptor ops.'),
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
        ('N2805', OWNER, 'source_erekir_planet_generator_gen_tile_state', JAVA_FILE, 'mindustry.maps.planet.ErekirPlanetGenerator', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ErekirPlanetGenerator.genTile(Vec3, TileGen) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ErekirPlanetGenerator.genTile(Vec3, TileGen) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2805', {})
    source_symbols.upsert_source_slice(GODOT, 'N2805', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.planet.ErekirPlanetGenerator'),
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
