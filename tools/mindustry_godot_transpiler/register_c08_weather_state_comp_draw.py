"""Weather.WeatherStateComp.draw() register (N2962, C8-59 SLOT-X5, MIRROR bundle). Ops-descriptor pure-draw frame (precedent MirrorFilter.draw N2923 / Planet.drawClouds N2924 / empty StatusEffect.draw N2950). Weather.java:346-361. Guard weatherAlpha > 0.0001f strict, then drawWeather, then settings showweather, short-circuit in that order (evaluated flags pinned). Registers Layer.weather (130) lambda then Layer.debris (20) lambda; each lambda sets alpha weatherAlpha*opacity*weather.opacityMultiplier, dispatches virtual drawOver/drawUnder(self), then Draw.reset. A null weather only explodes inside a lambda when layers execute (alpha line reads opacityMultiplier first), registration itself succeeds; lambda execution follows layer order debris before weather, a throw skips that lambda reset and later lambdas. FREE-check at HEAD 762fa7739: java_method exact/prefix/bare 0-hit for the four methods (Weather.drawOver/drawUnder prefix only matches RainWeather overrides N2924, not shorthand); characteristic body literals 0-hit in exact_exprs except drawOver/drawUnder declaration lines owner N2924 (RainWeather override site, same literal) and generic closing lines, deferred not re-claimed; registry stems source_weather_draw_over_state/source_weather_draw_under_state/source_particle_weather_draw_over_state/source_weather_state_comp_draw_state and GD symbols 0-hit (rain_weather siblings only); planned register/test/proof files absent; N2962 free in ledger/GOAL/registry/git log, ledger 2425 / registry 26609 before slice. MIRROR bundle: bundle java_source contains /type/ (all four rows), so after all four register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Weather.java'
PROOF = '/root/C08WeatherStateCompDrawProof'
OWNER = 'SourceContentRegistryRuntimeState.source_weather_state_comp_draw_state'
PREFIX = 'source_weather_state_comp_draw_state'
TESTS = ['test_c08_weather_state_comp_draw_registration', 'test_all_c08_weather_state_comp_draw_input_evidence_is_exact', 'test_weather_state_comp_draw_state', 'test_reference_graph_and_actual_c08_weather_state_comp_draw']
SLICE_SOURCES = ['core/src/mindustry/type/Weather.java']
EXACT_EXPRS = ['        public void draw(){', '            if(renderer.weatherAlpha > 0.0001f && renderer.drawWeather && Core.settings.getBool("showweather")){', '                Draw.draw(Layer.weather, () -> {', '                    Draw.alpha(renderer.weatherAlpha * opacity * weather.opacityMultiplier);', '                    weather.drawOver(self());', '                    Draw.reset();', '                Draw.draw(Layer.debris, () -> {', '                    weather.drawUnder(self());']
JAVA_METHOD = 'Weather.WeatherStateComp.draw()'
JAVA_CLASS = 'mindustry.type.Weather.WeatherStateComp'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Weather.WeatherStateComp.draw() Windows Godot proof -- debt in GOAL.md section 5: the N2962 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor pure-draw frame (precedent N2923/N2924/N2950): ops descriptors and callee-result inputs; owned shared lines not re-claimed: drawOver/drawUnder declaration lines (owner N2924) and generic closing lines.', 'Semantics: Weather.java:346-361. Guard weatherAlpha > 0.0001f strict, then drawWeather, then settings showweather, short-circuit in that order (evaluated flags pinned). Registers Layer.weather (130) lambda then Layer.debris (20) lambda; each lambda sets alpha weatherAlpha*opacity*weather.opacityMultiplier, dispatches virtual drawOver/drawUnder(self), then Draw.reset. A null weather only explodes inside a lambda when layers execute (alpha line reads opacityMultiplier first), registration itself succeeds; lambda execution follows layer order debris before weather, a throw skips that lambda reset and later lambdas.', 'Bundled-slice note: the four N2962 methods (Weather.drawOver(WeatherState); Weather.drawUnder(WeatherState); ParticleWeather.drawOver(WeatherState); Weather.WeatherStateComp.draw()) have their own register scripts merging into the SAME N2962 ledger entry; all live in SourceContentRegistryRuntimeState in Java order (empty base pair before drawParticles, ParticleWeather.drawOver after its update, WeatherStateComp.draw after its update); merge idempotent and order preserving. Empty base pair slotted per main-thread approval following the empty StatusEffect.draw(Unit) precedent N2950.', "MIRROR bundle: bundle java_source contains /type/ (all four rows), so after all four register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 762fa7739: java_method exact/prefix/bare 0-hit for the four methods (Weather.drawOver/drawUnder prefix only matches RainWeather overrides N2924, not shorthand); characteristic body literals 0-hit in exact_exprs except drawOver/drawUnder declaration lines owner N2924 (RainWeather override site, same literal) and generic closing lines, deferred not re-claimed; registry stems source_weather_draw_over_state/source_weather_draw_under_state/source_particle_weather_draw_over_state/source_weather_state_comp_draw_state and GD symbols 0-hit (rain_weather siblings only); planned register/test/proof files absent; N2962 free in ledger/GOAL/registry/git log, ledger 2425 / registry 26609 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'weather_alpha': a('float', '            if(renderer.weatherAlpha > 0.0001f && renderer.drawWeather && Core.settings.getBool("showweather")){', 'renderer.weatherAlpha guard and alpha factor.'),
        'draw_weather': a('bool', '            if(renderer.weatherAlpha > 0.0001f && renderer.drawWeather && Core.settings.getBool("showweather")){', 'renderer.drawWeather second guard leg.'),
        'settings_show_weather': a('bool', '            if(renderer.weatherAlpha > 0.0001f && renderer.drawWeather && Core.settings.getBool("showweather")){', 'Core.settings showweather third guard leg.'),
        'opacity': a('float', '                    Draw.alpha(renderer.weatherAlpha * opacity * weather.opacityMultiplier);', 'Entity opacity in lambda alpha.'),
        'weather_null': a('bool', '                    Draw.alpha(renderer.weatherAlpha * opacity * weather.opacityMultiplier);', 'True when weather is null; explodes only inside executed lambda.'),
        'weather_opacity_multiplier': a('float', '                    Draw.alpha(renderer.weatherAlpha * opacity * weather.opacityMultiplier);', 'weather.opacityMultiplier in lambda alpha.'),
        'execute_layers': a('bool', '                Draw.draw(Layer.weather, () -> {', 'True when queued layer lambdas execute after registration.'),
        'draw_over_throws': a('bool', '                    weather.drawOver(self());', 'True when virtual drawOver throws; its reset skipped.'),
        'draw_under_throws': a('bool', '                    weather.drawUnder(self());', 'True when virtual drawUnder throws; its reset and weather lambda skipped.')
    }
    method_outputs = {
        'registered': a('Array', '                Draw.draw(Layer.weather, () -> {', 'Registered [layer, kind] pairs in registration order weather then debris.'),
        'lambda_ops': a('Array', '                    Draw.alpha(renderer.weatherAlpha * opacity * weather.opacityMultiplier);', 'Executed lambda ops in layer order debris then weather.'),
        'alpha': a('Variant', '                    Draw.alpha(renderer.weatherAlpha * opacity * weather.opacityMultiplier);', 'Lambda alpha once computed; null before execution/guard pass.'),
        'draw_weather_read': a('bool', '            if(renderer.weatherAlpha > 0.0001f && renderer.drawWeather && Core.settings.getBool("showweather")){', 'True when second guard leg evaluated.'),
        'settings_read': a('bool', '            if(renderer.weatherAlpha > 0.0001f && renderer.drawWeather && Core.settings.getBool("showweather")){', 'True when settings leg evaluated.'),
        'thrown_error': a('Variant', '        public void draw(){', 'NullPointerException/RuntimeException or null.'),
        'thrown_stage': a('Variant', '        public void draw(){', 'weather_opacity_multiplier/draw_over/draw_under or null.')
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
        ('N2962', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2962', {})
    source_symbols.upsert_source_slice(GODOT, 'N2962', dict(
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
