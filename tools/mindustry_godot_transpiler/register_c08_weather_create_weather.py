"""Weather.createWeather(Weather, float, float, float, float) register (N2760, bundled).

Weather.createWeather(Weather, float, float, float, float) (core/src/mindustry/type/Weather.java) is one of the seven bundled Weather entity methods of N2760 (batch C8-56 slice 5/5, research C8-37 SLOT-B3, Tier B, MIRROR).
Entity-frame CONFIRMED by main thread at numbering (precedent B9/A1/B13): entity descriptor {intensity, life, wind} precomputed frame-side; GD decides clamp/delegate/find-first/remove/wind-set, never the live WeatherState entity or Groups.weather.
Frame: delegate sibling create_duration, then wind set on the entity descriptor AFTER create (Java .windVector.set chain); static @Remote entry, frame carries the entity descriptor.

NOT a twin-register: java_method `Weather.createWeather(Weather, float, float, float, float)` is 0-hit in the ledger (exact,
shorthand and raw-type forms, overload create forms checked separately) and
every distinctive body line is 0-hit as a full exact_expr line (only the
class line is shared with N2581/N2583 and dedupes; FREE-check at HEAD
9255b1cb), so the decl+body pair is clean. The registry has 0
`source_weather_create_weather` symbols before this slice. No twin-register needed. One
slice source for the method itself: core/src/mindustry/type/Weather.java.

Bundled-slice note: this script registers ONLY Weather.createWeather(Weather, float, float, float, float). The other
methods of N2760 (Weather.create(); Weather.create(float); Weather.create(float, float); Weather.instance(); Weather.isActive(); Weather.remove(); Weather.createWeather(Weather, float, float, float, float)) have their own register scripts
and merge into the SAME N2760 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. MIRROR: the bundle java_source contains
/type/ (Weather), so after all seven register scripts run, the merged
contract keyed by the "; "-joined godot_owner of ALL bundle owners is
created manually (upsert_source_api_contract + shard rebuild, slices
shard before contracts shard) -- it does not auto-generate from this
script.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Weather.java'
JAVA_CLASS = 'mindustry.type.Weather'
PROOF = '/root/C08WeatherCreateWeatherProof'
OWNER = 'SourceContentRegistryRuntimeState.source_weather_create_weather_state'
PREFIX = 'source_weather_create_weather'
TESTS = ['test_c08_weather_create_weather_registration', 'test_all_c08_weather_create_weather_input_evidence_is_exact', 'test_weather_create_weather_state', 'test_reference_graph_and_actual_c08_weather_create_weather']
SLICE_SOURCES = ['core/src/mindustry/type/Weather.java']
EXACT_EXPRS = ['public class Weather extends UnlockableContent{', '    public static void createWeather(Weather weather, float intensity, float duration, float windX, float windY){', '        weather.create(intensity, duration).windVector.set(windX, windY);', '    }']
JAVA_METHOD = 'Weather.createWeather(Weather, float, float, float, float)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Weather.createWeather(Weather, float, float, float, float) Windows Godot proof -- debt in GOAL.md section 5: the N2760 proof runs headless on Linux here and waits for a Windows Godot run.', 'Weather.createWeather(Weather, float, float, float, float) is CLEAN, verified at HEAD 9255b1cb: java_method exact/shorthand/raw-type 0-hit in the ledger (overload create forms checked separately), every distinctive body line 0-hit as a full exact_expr line (only the class line is shared with N2581/N2583 and dedupes), registry stem source_weather_create_weather 0-hit before this slice. No twin-register needed.', 'Entity-frame CONFIRMED by main thread at numbering (precedent B9/A1/B13): entity descriptor {intensity, life, wind} precomputed frame-side; GD decides clamp/delegate/find-first/remove/wind-set, never the live WeatherState entity or Groups.weather.', 'Frame (C8-37 SLOT-B3): delegate sibling create_duration, then wind set on the entity descriptor AFTER create (Java .windVector.set chain); static @Remote entry, frame carries the entity descriptor. GD returns the result in the Dictionary envelope. Stem by home convention source_weather_create_weather (draft stem weather_create_weather), home SourceContentRegistryRuntimeState.gd (the existing Weather home).', 'The other methods of the N2760 bundle (Weather.create(); Weather.create(float); Weather.create(float, float); Weather.instance(); Weather.isActive(); Weather.remove(); Weather.createWeather(Weather, float, float, float, float)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Weather.createWeather(Weather, float, float, float, float).', 'MIRROR: the bundle java_source contains /type/ (Weather), so after all seven register scripts run, the merged contract keyed by the "; "-joined godot_owner of ALL bundle owners is created manually (upsert_source_api_contract + shard rebuild, slices shard before contracts shard) -- it does not auto-generate from this script.']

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
        'weather': a('Dictionary', '        weather.create(intensity, duration).windVector.set(windX, windY);', 'Weather descriptor; create target by identity.'),
        'intensity': a('float', '        weather.create(intensity, duration).windVector.set(windX, windY);', 'Requested intensity; clamped by the create sibling.'),
        'duration': a('float', '        weather.create(intensity, duration).windVector.set(windX, windY);', 'Life duration.'),
        'wind_x': a('float', '        weather.create(intensity, duration).windVector.set(windX, windY);', 'Wind vector x set after create.'),
        'wind_y': a('float', '        weather.create(intensity, duration).windVector.set(windX, windY);', 'Wind vector y set after create.'),
        'entity': a('Dictionary', '        WeatherState entity = type.get();', 'Entity descriptor precomputed; mutated and returned by identity.'),
    }
    method_outputs = {
        'entity': a('Dictionary', '        weather.create(intensity, duration).windVector.set(windX, windY);', 'The created entity descriptor with wind set, by identity.'),
        'entity_ops': a('Array', '        entity.add();', 'Init/add descriptor ops from the create sibling, before the wind set.'),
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
        ('N2760', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2760', {})
    source_symbols.upsert_source_slice(GODOT, 'N2760', dict(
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
