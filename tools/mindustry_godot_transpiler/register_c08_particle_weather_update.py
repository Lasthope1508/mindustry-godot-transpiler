"""ParticleWeather.update(WeatherState) (N2848, bundled).

ParticleWeather.update(WeatherState) is one of the six methods of N2848 (research C8-40 SLOT-B21, Tier B, MIRROR): UnitType.setStats(); UnitType.load(); UnitType.getRegionsToOutline(Seq<TextureRegion>); ParticleWeather.load(); ParticleWeather.update(WeatherState); RainWeather.load().
Frame: entity/atlas descriptor confirmed by main thread at numbering N2848 per precedents N2815 entity/atlas, N2842 B19; descriptor values only, no live entity/atlas object is ported; no F1-F6, no twin-register.
FREE-check 6 steps at HEAD c060ac12 (2026-12-18): java_method exact + prefix + shorthand/bare 0-hit for all six, distinctive body lines 0-hit in ledger exact_exprs (generic decl lines owned by other classes are not twins), registry stems 0-hit, planned files absent, GD symbols 0-hit, N2848 free, ledger 2311 / registry 22197 / mirror contracts 122 before slice. No twin.
Bundled-slice note: the six N2848 methods have their own register scripts merging into the SAME N2848 ledger entry (combined fields joined with '; '); merge idempotent and order preserving.
MIRROR bundle: bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.
GD home per draft stem: SourceContentRegistryRuntimeState.gd in Java order.
"""

import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/weather/ParticleWeather.java'
PROOF = '/root/C08ParticleWeatherUpdateProof'
OWNER = 'SourceContentRegistryRuntimeState.source_particle_weather_update_state'
PREFIX = 'source_particle_weather_update_state'
TESTS = ['test_c08_particle_weather_update_registration', 'test_all_c08_particle_weather_update_input_evidence_is_exact', 'test_particle_weather_update_state', 'test_reference_graph_and_actual_c08_particle_weather_update']
SLICE_SOURCES = ['core/src/mindustry/type/weather/ParticleWeather.java']
EXACT_EXPRS = ['        float speed = force * state.intensity * Time.delta;', '        if(speed > 0.001f){', '            float windx = state.windVector.x * speed, windy = state.windVector.y * speed;', '                unit.impulse(windx, windy);']
JAVA_METHOD = 'ParticleWeather.update(WeatherState)'
JAVA_CLASS = 'mindustry.type.weather.ParticleWeather'
DEFERRED = ['ParticleWeather.update(WeatherState) Windows Godot proof -- debt in GOAL.md section 5: the N2848 proof runs headless on Linux here and waits for a Windows Godot run.', 'ParticleWeather.update(WeatherState) FREE-check 6 steps at HEAD c060ac12 (2026-12-18): java_method exact + prefix + shorthand/bare 0-hit, distinctive body lines 0-hit in ledger exact_exprs (generic decl lines owned by other classes are not twins), registry stem 0-hit, planned files absent, GD symbol 0-hit, N2848 free, ledger 2311 / registry 22197 / mirror contracts 122 before slice. No twin.', 'Frame: entity/atlas descriptor confirmed by main thread at numbering N2848 per precedents N2815/N2842; descriptor values only, no live entity/atlas object ported; no F1-F6, no twin-register.', "Bundled-slice note: the six N2848 methods (UnitType.setStats(); UnitType.load(); UnitType.getRegionsToOutline(Seq<TextureRegion>); ParticleWeather.load(); ParticleWeather.update(WeatherState); RainWeather.load()) have their own register scripts merging into the SAME N2848 ledger entry (combined fields joined with '; '); merge idempotent and order preserving.", "MIRROR bundle: bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'ParticleWeather.update(WeatherState) live side effects are descriptor values only.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'force': a('float', '        float speed = force * state.intensity * Time.delta;', 'Source-backed ParticleWeather.update(WeatherState) input force.'),
        'intensity': a('float', '        float speed = force * state.intensity * Time.delta;', 'Source-backed ParticleWeather.update(WeatherState) input intensity.'),
        'time_delta': a('float', '        float speed = force * state.intensity * Time.delta;', 'Source-backed ParticleWeather.update(WeatherState) input time_delta.'),
        'wind_x': a('float', '            float windx = state.windVector.x * speed, windy = state.windVector.y * speed;', 'Source-backed ParticleWeather.update(WeatherState) input wind_x.'),
        'wind_y': a('float', '            float windx = state.windVector.x * speed, windy = state.windVector.y * speed;', 'Source-backed ParticleWeather.update(WeatherState) input wind_y.'),
        'units': a('Array', '                unit.impulse(windx, windy);', 'Source-backed ParticleWeather.update(WeatherState) input units.')
    }
    method_outputs = {
        'speed': a('float', '        float speed = force * state.intensity * Time.delta;', 'Source-backed ParticleWeather.update(WeatherState) output speed.'),
        'windx': a('Variant', '            float windx = state.windVector.x * speed, windy = state.windVector.y * speed;', 'Source-backed ParticleWeather.update(WeatherState) output windx.'),
        'windy': a('Variant', '            float windx = state.windVector.x * speed, windy = state.windVector.y * speed;', 'Source-backed ParticleWeather.update(WeatherState) output windy.'),
        'ops': a('Array', '                unit.impulse(windx, windy);', 'Source-backed ParticleWeather.update(WeatherState) output ops.')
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
    entries = [('N2848', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2848', {})
    source_symbols.upsert_source_slice(GODOT, 'N2848', dict(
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
