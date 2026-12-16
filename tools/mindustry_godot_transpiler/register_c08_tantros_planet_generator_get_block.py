"""TantrosPlanetGenerator.getBlock(Vec3) (N2806, bundled).

TantrosPlanetGenerator.getBlock(Vec3) is one of the six methods of N2806
(research C8-39 SLOT-B11, canonical-only --
maps/planet/ has no /type/, nothing mirrors
into the type JSONs).

MAIN THREAD XÁC NHẬN conditional noise/chance-value descriptor frame khi cấp số 2026-12-16 (noise/chance-value precomputed, tiền lệ N2785-N2787, N2804/N2805) -- recorded here and in deferred.

Frame: noise-value descriptor; temp at doubled coords, row clamp column-count bound throws past single row.

GD home: stem convention -- SourcePlanetGeneratorState.gd in Java order erekir getBlock 64 after rawTemp 60 before genTile 104, tantros getColor 33 after getHeight 28 before getSizeScl 39, tantros genTile 49/generate 66/rawHeight 84/getBlock 88 after addWeather 44 before BasicGenerator.generate(Tiles, WorldParams) 32. Canonical-only: no /type/, no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD d17a0761 (2026-12-16) verified the
java_method exact 0-hit in the ledger
(whitespace-normalized, `(` terminator, prefix
0-hit), the decl+body pair 0-hit in every
slice's exact_exprs (decl hits are other
classes: Erekir getColor N2787, genTile N2805,
BasicGenerator generate N2794, rawHeight
N2787/N2805), the registry has 0
`source_tantros_planet_generator_get_block_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice.
SerpuloPlanetGenerator.getColor(Vec3, Color) is a
different class (twin via N2787), not touched.

Bundled-slice note: this script registers ONLY
TantrosPlanetGenerator.getBlock(Vec3). The other methods of the bundle have their
own register scripts and merge into the SAME
N2806 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/planet/TantrosPlanetGenerator.java'
PROOF = '/root/C08TantrosPlanetGeneratorGetBlockProof'
OWNER = 'SourcePlanetGeneratorState.source_tantros_planet_generator_get_block_state'
TESTS = ['test_c08_tantros_planet_generator_get_block_registration', 'test_all_c08_tantros_planet_generator_get_block_input_evidence_is_exact', 'test_tantros_planet_generator_get_block_state', 'test_reference_graph_and_actual_c08_tantros_planet_generator_get_block']
SLICE_SOURCES = [
    'core/src/mindustry/maps/planet/TantrosPlanetGenerator.java',
]
EXACT_EXPRS = ['    Block getBlock(Vec3 position){', '        float height = rawHeight(position);', '        Tmp.v31.set(position);', '        position = Tmp.v33.set(position).scl(2f);', '        float temp = Simplex.noise3d(seed, 8, 0.6, 1f/2f, position.x, position.y + 99f, position.z);', '        height *= 1.2f;', '        height = Mathf.clamp(height);', '        return arr[Mathf.clamp((int)(temp * arr.length), 0, arr[0].length - 1)][Mathf.clamp((int)(height * arr[0].length), 0, arr[0].length - 1)];']
JAVA_METHOD = 'TantrosPlanetGenerator.getBlock(Vec3)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['TantrosPlanetGenerator.getBlock(Vec3) Windows Godot proof -- debt in GOAL.md section 5: the N2806 proof runs headless on Linux here and waits for a Windows Godot run.', 'TantrosPlanetGenerator.getBlock(Vec3) is CLEAN, verified FREE-check 6 steps at HEAD d17a0761 (2026-12-16): java_method exact 0-hit (whitespace-normalized, `(` terminator, prefix 0-hit), decl+body pair 0-hit in ledger exact_exprs (decl hits other classes Erekir getColor N2787 / genTile N2805 / BasicGenerator generate N2794 / rawHeight N2787+N2805), registry 0 stem symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed. SerpuloPlanetGenerator.getColor(Vec3, Color) is a different class (twin via N2787), not touched.', 'Frame: noise-value descriptor; temp at doubled coords, row clamp column-count bound throws past single row. MAIN THREAD XÁC NHẬN conditional noise/chance-value descriptor frame khi cấp số 2026-12-16 (noise/chance-value precomputed, tiền lệ N2785-N2787, N2804/N2805) -- recorded here and in deferred. (research C8-39 SLOT-B11)', 'Canonical-only slice: maps/planet/ has no /type/ segment, so nothing mirrors into the type JSONs.', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2806 bundle (TantrosPlanetGenerator.getColor(Vec3, Color), TantrosPlanetGenerator.genTile(Vec3, TileGen), TantrosPlanetGenerator.generate(), TantrosPlanetGenerator.rawHeight(Vec3), TantrosPlanetGenerator.getBlock(Vec3), ErekirPlanetGenerator.getBlock(Vec3)) have their own register scripts and merge into the SAME N2806 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; '); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- SourcePlanetGeneratorState.gd in Java order erekir getBlock 64 after rawTemp 60 before genTile 104, tantros getColor 33 after getHeight 28 before getSizeScl 39, tantros genTile 49/generate 66/rawHeight 84/getBlock 88 after addWeather 44 before BasicGenerator.generate(Tiles, WorldParams) 32. Canonical-only: no /type/, no mirror.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'seed': a('int', '        float temp = Simplex.noise3d(seed, 8, 0.6, 1f/2f, position.x, position.y + 99f, position.z);', 'Generator seed descriptor.'),
        'position': a('Vector3', '        float height = rawHeight(position);', 'Sample position.'),
        'raw_height': a('float', '        float height = rawHeight(position);', 'rawHeight callee result.'),
        'temp_noise': a('float', '        float temp = Simplex.noise3d(seed, 8, 0.6, 1f/2f, position.x, position.y + 99f, position.z);', 'Precomputed temp noise.'),
        'arr': a('Array', '        return arr[Mathf.clamp((int)(temp * arr.length), 0, arr[0].length - 1)][Mathf.clamp((int)(height * arr[0].length), 0, arr[0].length - 1)];', 'Terrain token grid.'),
    }
    method_outputs = {
        'block': a('String', '        return arr[Mathf.clamp((int)(temp * arr.length), 0, arr[0].length - 1)][Mathf.clamp((int)(height * arr[0].length), 0, arr[0].length - 1)];', 'Result block token.'),
        'row': a('int', '        return arr[Mathf.clamp((int)(temp * arr.length), 0, arr[0].length - 1)][Mathf.clamp((int)(height * arr[0].length), 0, arr[0].length - 1)];', 'Arr row index.'),
        'col': a('int', '        return arr[Mathf.clamp((int)(temp * arr.length), 0, arr[0].length - 1)][Mathf.clamp((int)(height * arr[0].length), 0, arr[0].length - 1)];', 'Arr column index.'),
        'height': a('float', '        height *= 1.2f;', 'Scaled clamped height.'),
        'temp': a('float', '        float temp = Simplex.noise3d(seed, 8, 0.6, 1f/2f, position.x, position.y + 99f, position.z);', 'Temp noise value.'),
        'throws': a('String', '        return arr[Mathf.clamp((int)(temp * arr.length), 0, arr[0].length - 1)][Mathf.clamp((int)(height * arr[0].length), 0, arr[0].length - 1)];', 'Array index failure descriptor.'),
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
        ('N2806', OWNER, 'source_tantros_planet_generator_get_block_state', JAVA_FILE, 'mindustry.maps.planet.TantrosPlanetGenerator', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TantrosPlanetGenerator.getBlock(Vec3) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TantrosPlanetGenerator.getBlock(Vec3) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2806', {})
    source_symbols.upsert_source_slice(GODOT, 'N2806', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.planet.TantrosPlanetGenerator'),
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
