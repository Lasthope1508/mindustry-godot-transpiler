"""BlankPlanetGenerator.addWeather(Sector, Rules) register (N2729, bundled).

BlankPlanetGenerator.addWeather(Sector, Rules) (core/src/mindustry/maps/generators/BlankPlanetGenerator.java) is one of the two bundled
methods of N2729 (batch C8-50, C8-35 SLOT-C2, Tier C, CANONICAL-ONLY).
EMPTY-BODY override: the Java body between the decl and the closing brace is empty, so the rules weather list passes through untouched -- no clear, no entries added, same list identity. Register records the empty body explicitly; the decl line is shared with the base PlanetGenerator.addWeather in this same slice and dedupes in exact_exprs (decl+decl pair).

NOT a twin-register: java_method `BlankPlanetGenerator.addWeather(Sector, Rules)` is 0-hit in the ledger (exact, shorthand and raw-type forms); the only body evidence is the decl line, which no earlier slice owns (checked full-line), so the decl+decl pair is clean. The registry has 0 `source_blank_planet_generator_add_weather` symbols before this slice. No twin-register needed.
One slice source for the method itself: core/src/mindustry/maps/generators/BlankPlanetGenerator.java.

Bundled-slice note: this script registers ONLY BlankPlanetGenerator.addWeather(Sector, Rules). The other
method of N2729 (PlanetGenerator.addWeather(Sector, Rules)) has its own register script
and merges into the SAME N2729 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/generators/BlankPlanetGenerator.java'
PROOF = '/root/C08BlankPlanetGeneratorAddWeatherProof'
OWNER = 'SourcePlanetGeneratorState.source_blank_planet_generator_add_weather_state'
TESTS = ['test_c08_blank_planet_generator_add_weather_registration', 'test_all_c08_blank_planet_generator_add_weather_input_evidence_is_exact', 'test_blank_planet_generator_add_weather_state', 'test_reference_graph_and_actual_c08_blank_planet_generator_add_weather']
SLICE_SOURCES = ['core/src/mindustry/maps/generators/BlankPlanetGenerator.java']
EXACT_EXPRS = ['    public void addWeather(Sector sector, Rules rules){']
JAVA_METHOD = 'BlankPlanetGenerator.addWeather(Sector, Rules)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['BlankPlanetGenerator.addWeather(Sector, Rules) Windows Godot proof -- debt in GOAL.md section 5: the N2729 proof runs headless on Linux here and waits for a Windows Godot run.', 'BlankPlanetGenerator.addWeather(Sector, Rules) is CLEAN, verified at HEAD c35fc999: java_method `BlankPlanetGenerator.addWeather(Sector, Rules)` is 0-hit in the ledger (exact, shorthand and raw-type forms) and the decl line is 0-hit as a full exact_expr line in earlier slices, so the decl+decl pair is clean. The registry has 0 `source_blank_planet_generator_add_weather` symbols before this slice. No twin-register needed.', 'EMPTY-BODY override (BlankPlanetGenerator.java:10-13): no statements between decl and closing brace; weather list passes through untouched with same identity. Decl line shared with base PlanetGenerator.addWeather in this same slice, deduped in exact_exprs.', 'The other method of the N2729 bundle (PlanetGenerator.addWeather(Sector, Rules)) is a separate GD function in the same slice, with its own register script -- this script ports ONLY BlankPlanetGenerator.addWeather(Sector, Rules).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2729.']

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
        'weather': a('Array', '    public void addWeather(Sector sector, Rules rules){', 'Rules weather-entry list; empty override body leaves it untouched.'),
    }
    method_outputs = {
        'weather': a('Array', '    public void addWeather(Sector sector, Rules rules){', 'Same weather list identity, no clear and no entries added.'),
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
        ('N2729', OWNER, 'source_blank_planet_generator_add_weather', JAVA_FILE, 'mindustry.maps.generators.BlankPlanetGenerator', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed BlankPlanetGenerator.addWeather(Sector, Rules) state from BlankPlanetGenerator.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed BlankPlanetGenerator.addWeather(Sector, Rules) state from BlankPlanetGenerator.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2729', {})
    source_symbols.upsert_source_slice(GODOT, 'N2729', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.generators.BlankPlanetGenerator'),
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
