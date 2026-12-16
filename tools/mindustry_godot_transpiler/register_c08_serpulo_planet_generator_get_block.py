"""SerpuloPlanetGenerator.getBlock(Vec3, boolean) (N2805, bundled).

SerpuloPlanetGenerator.getBlock(Vec3, boolean) is one of the six methods of N2805
(research C8-39 SLOT-B10, canonical-only --
maps/planet/ has no /type/, nothing mirrors
into the type JSONs).

MAIN THREAD XÁC NHẬN conditional noise-value descriptor frame khi cấp số 2026-12-16 (noise-value precomputed, tiền lệ N2785-N2787) -- recorded here and in deferred. SerpuloPlanetGenerator.getColor(Vec3, Color) LOẠI khỏi slot (twin qua N2787), không đụng.

Frame: noise-value descriptor; arr/tars tokens, row clamp column-count bug, visual metal freq legs.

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
`source_serpulo_planet_generator_get_block_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
SerpuloPlanetGenerator.getBlock(Vec3, boolean). The other methods of the bundle have their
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
JAVA_FILE = 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java'
PROOF = '/root/C08SerpuloPlanetGeneratorGetBlockProof'
OWNER = 'SourcePlanetGeneratorState.source_serpulo_planet_generator_get_block_state'
TESTS = ['test_c08_serpulo_planet_generator_get_block_registration', 'test_all_c08_serpulo_planet_generator_get_block_input_evidence_is_exact', 'test_serpulo_planet_generator_get_block_state', 'test_reference_graph_and_actual_c08_serpulo_planet_generator_get_block']
SLICE_SOURCES = [
    'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java',
]
EXACT_EXPRS = ['    Block getBlock(Vec3 position, boolean visualOnly){', '        float height = rawHeight(position);', '        float px = position.x * scl, py = position.y * scl, pz = position.z * scl;', '        float temp = Mathf.clamp(Math.abs(py * 2f) / (rad));', '        float tnoise = Simplex.noise3d(seed, 7, 0.56, 1f/3f, px, py + 999f - 0.1f, pz);', '        temp = Mathf.lerp(temp, tnoise, 0.5f);', '        height *= 1.2f;', '        float tar = Simplex.noise3d(seed, 4, 0.55f, 1f/2f, px, py + 999f, pz) * 0.3f + position.dst(0, 0, 1f) * 0.2f;', '        Block res = arr[Mathf.clamp((int)(temp * arr.length), 0, arr[0].length - 1)][Mathf.clamp((int)(height * arr[0].length), 0, arr[0].length - 1)];', '        if(tar > 0.5f){', '            return tars.get(res, res);', '        if(visualOnly && position.within(basePos, 0.65f)){', '            float dst = 999f;', '                    dst = Math.min(dst, position.dst(sector.tile.v));', '                if(dst*0.85f + Simplex.noise3d(seed, 3, 0.4, 5.5f, position.x, position.y + 200f, position.z)*0.015f + ((basePos.dst(position) + 0.00f) % freq < freq/2f ? 1f : 0f) * 0.07f < 0.15f){', '                    return ((basePos.dst(position) + 0.01f) % freq2 < freq2*0.65f) ? Blocks.metalFloor : Blocks.darkPanel6;']
JAVA_METHOD = 'SerpuloPlanetGenerator.getBlock(Vec3, boolean)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['SerpuloPlanetGenerator.getBlock(Vec3, boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2805 proof runs headless on Linux here and waits for a Windows Godot run.', 'SerpuloPlanetGenerator.getBlock(Vec3, boolean) is CLEAN, verified FREE-check 6 steps at HEAD 6a44188f (2026-12-16): java_method exact 0-hit (whitespace-normalized, `(` terminator, prefix 0-hit), decl+body pair 0-hit in ledger exact_exprs (decl hits other classes Erekir N2787 / PlanetGenerator.noise N2794), registry 0 source_serpulo_planet_generator_get_block_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed. SerpuloPlanetGenerator.getColor(Vec3, Color) excluded from slot (twin via N2787).', 'Frame: noise-value descriptor; arr/tars tokens, row clamp column-count bug, visual metal freq legs. MAIN THREAD XÁC NHẬN conditional noise-value descriptor frame khi cấp số 2026-12-16 (noise-value precomputed, tiền lệ N2785-N2787) -- recorded here and in deferred. (research C8-39 SLOT-B10)', 'Canonical-only slice: maps/planet/ has no /type/ segment, so nothing mirrors into the type JSONs.', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2805 bundle (SerpuloPlanetGenerator.rawHeight(Vec3), SerpuloPlanetGenerator.getHeight(Vec3), ErekirPlanetGenerator.genTile(Vec3, TileGen), SerpuloPlanetGenerator.genTile(Vec3, TileGen), SerpuloPlanetGenerator.getBlock(Vec3, boolean), SerpuloPlanetGenerator.noise(float, float, double, double, double, double)) have their own register scripts and merge into the SAME N2805 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; '); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- SourcePlanetGeneratorState.gd in Java order erekir genTile 104 after rawTemp 60, serpulo rawHeight 67 before onSectorCaptured 72, serpulo getHeight 127/genTile 182/getBlock 194/noise 237 after getLockedText 110 before Tantros getHeight. Canonical-only: no /type/, no mirror.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'seed': a('int', '        float tnoise = Simplex.noise3d(seed, 7, 0.56, 1f/3f, px, py + 999f - 0.1f, pz);', 'Generator seed descriptor.'),
        'scl': a('float', '        float px = position.x * scl, py = position.y * scl, pz = position.z * scl;', 'Position scale field (5f).'),
        'position': a('Vector3', '        float px = position.x * scl, py = position.y * scl, pz = position.z * scl;', 'Sample position.'),
        'raw_height': a('float', '        float height = rawHeight(position);', 'rawHeight callee result.'),
        'tnoise': a('float', '        float tnoise = Simplex.noise3d(seed, 7, 0.56, 1f/3f, px, py + 999f - 0.1f, pz);', 'Precomputed temp noise.'),
        'tar_noise': a('float', '        float tar = Simplex.noise3d(seed, 4, 0.55f, 1f/2f, px, py + 999f, pz) * 0.3f + position.dst(0, 0, 1f) * 0.2f;', 'Precomputed tar noise.'),
        'arr': a('Array', '        Block res = arr[Mathf.clamp((int)(temp * arr.length), 0, arr[0].length - 1)][Mathf.clamp((int)(height * arr[0].length), 0, arr[0].length - 1)];', 'Terrain token grid.'),
        'tars': a('Dictionary', '            return tars.get(res, res);', 'Tar replacement map.'),
        'visual_only': a('bool', '        if(visualOnly && position.within(basePos, 0.65f)){', 'visualOnly flag.'),
        'base_pos': a('Vector3', '        if(visualOnly && position.within(basePos, 0.65f)){', 'Megabase position.'),
        'sectors': a('Array', '                    dst = Math.min(dst, position.dst(sector.tile.v));', 'Sector descriptors.'),
        'metal_noise': a('float', '                if(dst*0.85f + Simplex.noise3d(seed, 3, 0.4, 5.5f, position.x, position.y + 200f, position.z)*0.015f + ((basePos.dst(position) + 0.00f) % freq < freq/2f ? 1f : 0f) * 0.07f < 0.15f){', 'Precomputed metal noise.'),
    }
    method_outputs = {
        'block': a('String', '                    return ((basePos.dst(position) + 0.01f) % freq2 < freq2*0.65f) ? Blocks.metalFloor : Blocks.darkPanel6;', 'Result block token.'),
        'temp': a('float', '        temp = Mathf.lerp(temp, tnoise, 0.5f);', 'Lerped temperature.'),
        'height': a('float', '        height *= 1.2f;', 'Scaled clamped height.'),
        'tar': a('float', '        float tar = Simplex.noise3d(seed, 4, 0.55f, 1f/2f, px, py + 999f, pz) * 0.3f + position.dst(0, 0, 1f) * 0.2f;', 'Tar value.'),
        'row': a('int', '        Block res = arr[Mathf.clamp((int)(temp * arr.length), 0, arr[0].length - 1)][Mathf.clamp((int)(height * arr[0].length), 0, arr[0].length - 1)];', 'Arr row index.'),
        'col': a('int', '        Block res = arr[Mathf.clamp((int)(temp * arr.length), 0, arr[0].length - 1)][Mathf.clamp((int)(height * arr[0].length), 0, arr[0].length - 1)];', 'Arr column index.'),
        'res': a('String', '        Block res = arr[Mathf.clamp((int)(temp * arr.length), 0, arr[0].length - 1)][Mathf.clamp((int)(height * arr[0].length), 0, arr[0].length - 1)];', 'Arr cell before branches.'),
        'dst': a('float', '            float dst = 999f;', 'Nearest enemy sector distance.'),
        'metal_checked': a('bool', '        if(visualOnly && position.within(basePos, 0.65f)){', 'Metal leg evaluated.'),
        'throws': a('String', '        Block res = arr[Mathf.clamp((int)(temp * arr.length), 0, arr[0].length - 1)][Mathf.clamp((int)(height * arr[0].length), 0, arr[0].length - 1)];', 'Array index failure descriptor.'),
        'ops': a('Array', '        float height = rawHeight(position);', 'Descriptor ops.'),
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
        ('N2805', OWNER, 'source_serpulo_planet_generator_get_block_state', JAVA_FILE, 'mindustry.maps.planet.SerpuloPlanetGenerator', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SerpuloPlanetGenerator.getBlock(Vec3, boolean) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SerpuloPlanetGenerator.getBlock(Vec3, boolean) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2805', {})
    source_symbols.upsert_source_slice(GODOT, 'N2805', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.planet.SerpuloPlanetGenerator'),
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
