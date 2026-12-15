"""PlanetGenerator.noise(float, float, double, double, double, double) (N2794, bundled).

PlanetGenerator.noise(float, float, double, double, double, double) is one of the ten methods of N2794
(research C8-39 SLOT-A1, Tier A, canonical-only --
no bundle java_source contains /type/, nothing
mirrors into the type JSONs).

MAIN THREAD XÁC NHẬN descriptor frame khi cấp số
2026-12-15 (tiền lệ file/entity/noise-value
descriptor) -- recorded here and in deferred.

Frame: noise-value precomputed: sector.rect.project(x, y) and the Simplex.noise3d result handed in (bit-exact Simplex stays out, F5-adjacent); GD pins seed 0, 1f / scl inversion and the (float)mag product.

GD home: SourcePlanetGeneratorState.gd, inserted in Java order
between source_blank_planet_generator_add_weather_state and source_planet_generator_get_size_scl_state.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD bc301dad (2026-12-15) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, prefix
Class.method( forms too), the decl+body pair 0-hit
in every slice's exact_exprs, the registry has 0
`source_planet_generator_noise_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
PlanetGenerator.noise(float, float, double, double, double, double). The other nine methods of the bundle
have their own register scripts and merge into the
SAME N2794 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/generators/PlanetGenerator.java'
PROOF = '/root/C08PlanetGeneratorNoiseProof'
OWNER = 'SourcePlanetGeneratorState.source_planet_generator_noise_state'
TESTS = ['test_c08_planet_generator_noise_registration', 'test_all_c08_planet_generator_noise_input_evidence_is_exact', 'test_planet_generator_noise_state', 'test_reference_graph_and_actual_c08_planet_generator_noise']
SLICE_SOURCES = [
    'core/src/mindustry/maps/generators/PlanetGenerator.java',
]
EXACT_EXPRS = ['    protected float noise(float x, float y, double octaves, double falloff, double scl, double mag){', '        Vec3 v = sector.rect.project(x, y);', '        return Simplex.noise3d(0, octaves, falloff, 1f / scl, v.x, v.y, v.z) * (float)mag;']
JAVA_METHOD = 'PlanetGenerator.noise(float, float, double, double, double, double)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['PlanetGenerator.noise(float, float, double, double, double, double) Windows Godot proof -- debt in GOAL.md section 5: the N2794 proof runs headless on Linux here and waits for a Windows Godot run.', 'PlanetGenerator.noise(float, float, double, double, double, double) is CLEAN, verified FREE-check 6 steps at HEAD bc301dad (2026-12-15): java_method 0-hit (whitespace-normalized, `(` terminator, prefix Class.method( forms too), decl+body pair 0-hit in ledger exact_exprs (generic/decl-share lines of other classes are not twins), registry 0 source_planet_generator_noise_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: noise-value precomputed: sector.rect.project(x, y) and the Simplex.noise3d result handed in (bit-exact Simplex stays out, F5-adjacent); GD pins seed 0, 1f / scl inversion and the (float)mag product. MAIN THREAD XÁC NHẬN descriptor frame khi cấp số 2026-12-15 (tiền lệ file/entity/noise-value descriptor) -- recorded here and in deferred. (research C8-39 SLOT-A1)', 'Canonical-only slice: no bundle java_source contains /type/, so nothing mirrors into the type JSONs.', "Bundled-slice note: this script registers ONLY its own method. The other nine methods of the N2794 bundle (UI.loadAnd(String, Runnable), MapObjective.validate(), UI.loadAnd(Runnable), Schematics.loadFile(Fi), BasicGenerator.generate(), PlanetGenerator.getLockedIcon(Sector), BaseGenerator.isTaken(Block, int, int), SerpuloPlanetGenerator.onSectorCaptured(Sector), TimerObjective.update(), PlanetGenerator.noise(float, float, double, double, double, double)) have their own register scripts and merge into the SAME N2794 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: SourcePlanetGeneratorState.gd, inserted in Java order between source_blank_planet_generator_add_weather_state and source_planet_generator_get_size_scl_state. Canonical-only, no mirror.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'x': a('float', '        Vec3 v = sector.rect.project(x, y);', 'Project x.'),
        'y': a('float', '        Vec3 v = sector.rect.project(x, y);', 'Project y.'),
        'octaves': a('float', '        return Simplex.noise3d(0, octaves, falloff, 1f / scl, v.x, v.y, v.z) * (float)mag;', 'Simplex octaves.'),
        'falloff': a('float', '        return Simplex.noise3d(0, octaves, falloff, 1f / scl, v.x, v.y, v.z) * (float)mag;', 'Simplex persistence.'),
        'scl': a('float', '        return Simplex.noise3d(0, octaves, falloff, 1f / scl, v.x, v.y, v.z) * (float)mag;', 'Scale divisor, inverted as 1f / scl.'),
        'mag': a('float', '        return Simplex.noise3d(0, octaves, falloff, 1f / scl, v.x, v.y, v.z) * (float)mag;', 'Magnitude, cast to float in Java.'),
        'projected': a('Vector3', '        Vec3 v = sector.rect.project(x, y);', 'sector.rect.project(x, y) precomputed.'),
        'noise_result': a('float', '        return Simplex.noise3d(0, octaves, falloff, 1f / scl, v.x, v.y, v.z) * (float)mag;', 'Simplex.noise3d result precomputed (noise-value frame).')
    }
    method_outputs = {
        'value': a('float', '        return Simplex.noise3d(0, octaves, falloff, 1f / scl, v.x, v.y, v.z) * (float)mag;', 'noise_result * (float)mag.'),
        'ops': a('Array', '        Vec3 v = sector.rect.project(x, y);', 'Project then simplex_noise3d descriptor ops with seed 0 and 1f / scl.')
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


def main():
    symbols = {}
    method_inputs, method_outputs = definitions()

    entries = [
        ('N2794', OWNER, 'source_planet_generator_noise_state', JAVA_FILE, 'mindustry.maps.generators.PlanetGenerator', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed PlanetGenerator.noise(float, float, double, double, double, double) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed PlanetGenerator.noise(float, float, double, double, double, double) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2794', {})
    source_symbols.upsert_source_slice(GODOT, 'N2794', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.generators.PlanetGenerator'),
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
