"""ParticleWeather.drawOver(WeatherState) register (N2962, C8-59 SLOT-X5, MIRROR bundle). Ops-descriptor pure-draw frame (precedent MirrorFilter.draw N2923 / Planet.drawClouds N2924 / empty StatusEffect.draw N2950). ParticleWeather.java:54-88. Wind: useWindVector scales state.windVector by baseSpeed*state.intensity, else field xspeed/yspeed; a null state only explodes on the wind-vector leg or inside an enabled drawNoise layer / drawParticles call, otherwise absolute no-op. Noise texture loads lazily: assets.get assignment happens BEFORE setWrap(repeat)/setFilter(linear), so a wrap/filter throw keeps the assigned noise. Each layer calls drawNoise with the ORIGINAL noiseColor while col=Tmp.c1 accumulates mul(noiseLayerColorM) dead, never passed (asymmetric with drawNoiseLayers N2956); layer scale/alpha/speed/offset progress after the call. drawParticles forwards 16 args verbatim. Descriptor layer list capped at 10000 with loop_truncated (deviation in DEFERRED). FREE-check at HEAD 762fa7739: java_method exact/prefix/bare 0-hit for the four methods (Weather.drawOver/drawUnder prefix only matches RainWeather overrides N2924, not shorthand); characteristic body literals 0-hit in exact_exprs except drawOver/drawUnder declaration lines owner N2924 (RainWeather override site, same literal) and generic closing lines, deferred not re-claimed; registry stems source_weather_draw_over_state/source_weather_draw_under_state/source_particle_weather_draw_over_state/source_weather_state_comp_draw_state and GD symbols 0-hit (rain_weather siblings only); planned register/test/proof files absent; N2962 free in ledger/GOAL/registry/git log, ledger 2425 / registry 26609 before slice. MIRROR bundle: bundle java_source contains /type/ (all four rows), so after all four register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/weather/ParticleWeather.java'
PROOF = '/root/C08ParticleWeatherDrawOverProof'
OWNER = 'SourceContentRegistryRuntimeState.source_particle_weather_draw_over_state'
PREFIX = 'source_particle_weather_draw_over_state'
TESTS = ['test_c08_particle_weather_draw_over_registration', 'test_all_c08_particle_weather_draw_over_input_evidence_is_exact', 'test_particle_weather_draw_over_state', 'test_reference_graph_and_actual_c08_particle_weather_draw_over']
SLICE_SOURCES = ['core/src/mindustry/type/weather/ParticleWeather.java']
EXACT_EXPRS = ['        float windx, windy;', '        if(useWindVector){', '            float speed = baseSpeed * state.intensity;', '            windx = state.windVector.x * speed;', '            windy = state.windVector.y * speed;', '            windx = this.xspeed;', '            windy = this.yspeed;', '        if(drawNoise){', '            if(noise == null){', '                noise = Core.assets.get("sprites/" + noisePath + ".png", Texture.class);', '                noise.setWrap(TextureWrap.repeat);', '                noise.setFilter(TextureFilter.linear);', '            float sspeed = 1f, sscl = 1f, salpha = 1f, offset = 0f;', '            Color col = Tmp.c1.set(noiseColor);', '            for(int i = 0; i < noiseLayers; i++){', '                drawNoise(noise, noiseColor, noiseScale * sscl, state.opacity * salpha * opacityMultiplier, sspeed * (useWindVector ? 1f : baseSpeed), state.intensity, windx, windy, offset);', '                sspeed *= noiseLayerSpeedM;', '                salpha *= noiseLayerAlphaM;', '                sscl *= noiseLayerSclM;', '                offset += 0.29f;', '                col.mul(noiseLayerColorM);', '        if(drawParticles){', '            drawParticles(region, color, sizeMin, sizeMax, density, state.intensity, state.opacity, windx, windy, minAlpha, maxAlpha, sinSclMin, sinSclMax, sinMagMin, sinMagMax, randomParticleRotation);']
JAVA_METHOD = 'ParticleWeather.drawOver(WeatherState)'
JAVA_CLASS = 'mindustry.type.weather.ParticleWeather'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['ParticleWeather.drawOver(WeatherState) Windows Godot proof -- debt in GOAL.md section 5: the N2962 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor pure-draw frame (precedent N2923/N2924/N2950): ops descriptors and callee-result inputs; owned shared lines not re-claimed: drawOver/drawUnder declaration lines (owner N2924) and generic closing lines.', 'Semantics: ParticleWeather.java:54-88. Wind: useWindVector scales state.windVector by baseSpeed*state.intensity, else field xspeed/yspeed; a null state only explodes on the wind-vector leg or inside an enabled drawNoise layer / drawParticles call, otherwise absolute no-op. Noise texture loads lazily: assets.get assignment happens BEFORE setWrap(repeat)/setFilter(linear), so a wrap/filter throw keeps the assigned noise. Each layer calls drawNoise with the ORIGINAL noiseColor while col=Tmp.c1 accumulates mul(noiseLayerColorM) dead, never passed (asymmetric with drawNoiseLayers N2956); layer scale/alpha/speed/offset progress after the call. drawParticles forwards 16 args verbatim. Descriptor layer list capped at 10000 with loop_truncated (deviation in DEFERRED).', 'Deviation: descriptor layer list capped at 10000 entries; noiseLayers above the cap sets loop_truncated instead of iterating the full Java count. Counts at or below the cap are exact.', 'Bundled-slice note: the four N2962 methods (Weather.drawOver(WeatherState); Weather.drawUnder(WeatherState); ParticleWeather.drawOver(WeatherState); Weather.WeatherStateComp.draw()) have their own register scripts merging into the SAME N2962 ledger entry; all live in SourceContentRegistryRuntimeState in Java order (empty base pair before drawParticles, ParticleWeather.drawOver after its update, WeatherStateComp.draw after its update); merge idempotent and order preserving. Empty base pair slotted per main-thread approval following the empty StatusEffect.draw(Unit) precedent N2950.', "MIRROR bundle: bundle java_source contains /type/ (all four rows), so after all four register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 762fa7739: java_method exact/prefix/bare 0-hit for the four methods (Weather.drawOver/drawUnder prefix only matches RainWeather overrides N2924, not shorthand); characteristic body literals 0-hit in exact_exprs except drawOver/drawUnder declaration lines owner N2924 (RainWeather override site, same literal) and generic closing lines, deferred not re-claimed; registry stems source_weather_draw_over_state/source_weather_draw_under_state/source_particle_weather_draw_over_state/source_weather_state_comp_draw_state and GD symbols 0-hit (rain_weather siblings only); planned register/test/proof files absent; N2962 free in ledger/GOAL/registry/git log, ledger 2425 / registry 26609 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'use_wind_vector': a('bool', '        if(useWindVector){', 'Selects windVector leg versus field xspeed/yspeed.'),
        'base_speed': a('float', '            float speed = baseSpeed * state.intensity;', 'Wind speed scale; also drawNoise speed factor when not wind-vector.'),
        'state_null': a('bool', '            float speed = baseSpeed * state.intensity;', 'True when state is null; explodes only where state fields are read.'),
        'state_intensity': a('float', '            float speed = baseSpeed * state.intensity;', 'state.intensity for wind speed and both callee calls.'),
        'wind_vector_x': a('float', '            windx = state.windVector.x * speed;', 'state.windVector.x scaled by speed.'),
        'wind_vector_y': a('float', '            windy = state.windVector.y * speed;', 'state.windVector.y scaled by speed.'),
        'xspeed': a('float', '            windx = this.xspeed;', 'Field wind x when not useWindVector.'),
        'yspeed': a('float', '            windy = this.yspeed;', 'Field wind y when not useWindVector.'),
        'draw_noise': a('bool', '        if(drawNoise){', 'Enables the noise texture/layer leg.'),
        'noise_null': a('bool', '            if(noise == null){', 'True when noise texture not yet loaded; triggers lazy assets.get.'),
        'assets_null': a('bool', '                noise = Core.assets.get("sprites/" + noisePath + ".png", Texture.class);', 'True when Core.assets is null; explodes at get before assignment.'),
        'noise_path': a('String', '                noise = Core.assets.get("sprites/" + noisePath + ".png", Texture.class);', 'noisePath inside sprites/<path>.png asset key.'),
        'noise_token': a('String', '                noise = Core.assets.get("sprites/" + noisePath + ".png", Texture.class);', 'Texture token returned by assets.get, assigned before wrap/filter.'),
        'assets_get_throws': a('bool', '                noise = Core.assets.get("sprites/" + noisePath + ".png", Texture.class);', 'True when assets.get throws; noise stays null.'),
        'set_wrap_throws': a('bool', '                noise.setWrap(TextureWrap.repeat);', 'True when setWrap throws after assignment; filter never runs.'),
        'set_filter_throws': a('bool', '                noise.setFilter(TextureFilter.linear);', 'True when setFilter throws after assignment and wrap.'),
        'noise_color_null': a('bool', '            Color col = Tmp.c1.set(noiseColor);', 'True when noiseColor is null; explodes at Tmp.c1.set after load ops.'),
        'noise_color': a('Color', '            Color col = Tmp.c1.set(noiseColor);', 'Original noise color passed to every drawNoise layer unchanged.'),
        'prior_c1': a('Color', '            Color col = Tmp.c1.set(noiseColor);', 'Prior Tmp.c1 kept when noise leg is off or set explodes.'),
        'noise_layers': a('int', '            for(int i = 0; i < noiseLayers; i++){', 'Layer loop count; nonpositive still loads texture and sets col.'),
        'noise_scale': a('float', '                drawNoise(noise, noiseColor, noiseScale * sscl, state.opacity * salpha * opacityMultiplier, sspeed * (useWindVector ? 1f : baseSpeed), state.intensity, windx, windy, offset);', 'Base noise scale multiplied by progressing sscl.'),
        'state_opacity': a('float', '                drawNoise(noise, noiseColor, noiseScale * sscl, state.opacity * salpha * opacityMultiplier, sspeed * (useWindVector ? 1f : baseSpeed), state.intensity, windx, windy, offset);', 'state.opacity in layer alpha.'),
        'opacity_multiplier': a('float', '                drawNoise(noise, noiseColor, noiseScale * sscl, state.opacity * salpha * opacityMultiplier, sspeed * (useWindVector ? 1f : baseSpeed), state.intensity, windx, windy, offset);', 'Inherited opacityMultiplier in layer alpha.'),
        'noise_layer_speed_m': a('float', '                sspeed *= noiseLayerSpeedM;', 'sspeed multiplier after each layer.'),
        'noise_layer_alpha_m': a('float', '                salpha *= noiseLayerAlphaM;', 'salpha multiplier after each layer.'),
        'noise_layer_scl_m': a('float', '                sscl *= noiseLayerSclM;', 'sscl multiplier after each layer.'),
        'noise_layer_color_m': a('float', '                col.mul(noiseLayerColorM);', 'Dead col accumulation multiplier, never passed to drawNoise.'),
        'draw_noise_throws': a('bool', '                drawNoise(noise, noiseColor, noiseScale * sscl, state.opacity * salpha * opacityMultiplier, sspeed * (useWindVector ? 1f : baseSpeed), state.intensity, windx, windy, offset);', 'True when first drawNoise callee throws; progression after it skipped.'),
        'draw_particles': a('bool', '        if(drawParticles){', 'Enables the drawParticles forward.'),
        'region': a('Variant', '            drawParticles(region, color, sizeMin, sizeMax, density, state.intensity, state.opacity, windx, windy, minAlpha, maxAlpha, sinSclMin, sinSclMax, sinMagMin, sinMagMax, randomParticleRotation);', 'Particle region token forwarded first.'),
        'color': a('Variant', '            drawParticles(region, color, sizeMin, sizeMax, density, state.intensity, state.opacity, windx, windy, minAlpha, maxAlpha, sinSclMin, sinSclMax, sinMagMin, sinMagMax, randomParticleRotation);', 'Particle color token forwarded second.'),
        'size_min': a('float', '            drawParticles(region, color, sizeMin, sizeMax, density, state.intensity, state.opacity, windx, windy, minAlpha, maxAlpha, sinSclMin, sinSclMax, sinMagMin, sinMagMax, randomParticleRotation);', 'sizeMin forwarded.'),
        'size_max': a('float', '            drawParticles(region, color, sizeMin, sizeMax, density, state.intensity, state.opacity, windx, windy, minAlpha, maxAlpha, sinSclMin, sinSclMax, sinMagMin, sinMagMax, randomParticleRotation);', 'sizeMax forwarded.'),
        'density': a('float', '            drawParticles(region, color, sizeMin, sizeMax, density, state.intensity, state.opacity, windx, windy, minAlpha, maxAlpha, sinSclMin, sinSclMax, sinMagMin, sinMagMax, randomParticleRotation);', 'density forwarded.'),
        'min_alpha': a('float', '            drawParticles(region, color, sizeMin, sizeMax, density, state.intensity, state.opacity, windx, windy, minAlpha, maxAlpha, sinSclMin, sinSclMax, sinMagMin, sinMagMax, randomParticleRotation);', 'minAlpha forwarded after wind.'),
        'max_alpha': a('float', '            drawParticles(region, color, sizeMin, sizeMax, density, state.intensity, state.opacity, windx, windy, minAlpha, maxAlpha, sinSclMin, sinSclMax, sinMagMin, sinMagMax, randomParticleRotation);', 'maxAlpha forwarded.'),
        'sin_scl_min': a('float', '            drawParticles(region, color, sizeMin, sizeMax, density, state.intensity, state.opacity, windx, windy, minAlpha, maxAlpha, sinSclMin, sinSclMax, sinMagMin, sinMagMax, randomParticleRotation);', 'sinSclMin forwarded.'),
        'sin_scl_max': a('float', '            drawParticles(region, color, sizeMin, sizeMax, density, state.intensity, state.opacity, windx, windy, minAlpha, maxAlpha, sinSclMin, sinSclMax, sinMagMin, sinMagMax, randomParticleRotation);', 'sinSclMax forwarded.'),
        'sin_mag_min': a('float', '            drawParticles(region, color, sizeMin, sizeMax, density, state.intensity, state.opacity, windx, windy, minAlpha, maxAlpha, sinSclMin, sinSclMax, sinMagMin, sinMagMax, randomParticleRotation);', 'sinMagMin forwarded.'),
        'sin_mag_max': a('float', '            drawParticles(region, color, sizeMin, sizeMax, density, state.intensity, state.opacity, windx, windy, minAlpha, maxAlpha, sinSclMin, sinSclMax, sinMagMin, sinMagMax, randomParticleRotation);', 'sinMagMax forwarded.'),
        'random_particle_rotation': a('bool', '            drawParticles(region, color, sizeMin, sizeMax, density, state.intensity, state.opacity, windx, windy, minAlpha, maxAlpha, sinSclMin, sinSclMax, sinMagMin, sinMagMax, randomParticleRotation);', 'randomParticleRotation forwarded last.'),
        'draw_particles_throws': a('bool', '            drawParticles(region, color, sizeMin, sizeMax, density, state.intensity, state.opacity, windx, windy, minAlpha, maxAlpha, sinSclMin, sinSclMax, sinMagMin, sinMagMax, randomParticleRotation);', 'True when drawParticles callee throws after noise leg.')
    }
    method_outputs = {
        'ops': a('Array', '                noise = Core.assets.get("sprites/" + noisePath + ".png", Texture.class);', 'assets_get/set_wrap/set_filter then draw_noise per layer then draw_particles.'),
        'windx': a('Variant', '            windx = state.windVector.x * speed;', 'Computed wind x; null when wind leg explodes.'),
        'windy': a('Variant', '            windy = state.windVector.y * speed;', 'Computed wind y; null when wind leg explodes.'),
        'noise': a('Variant', '                noise = Core.assets.get("sprites/" + noisePath + ".png", Texture.class);', 'Noise texture token after call; assignment survives wrap/filter throw.'),
        'noise_assigned': a('bool', '                noise = Core.assets.get("sprites/" + noisePath + ".png", Texture.class);', 'True when this call assigned noise from assets.get.'),
        'layers': a('Array', '                drawNoise(noise, noiseColor, noiseScale * sscl, state.opacity * salpha * opacityMultiplier, sspeed * (useWindVector ? 1f : baseSpeed), state.intensity, windx, windy, offset);', 'Per-layer drawNoise args plus dead col after mul.'),
        'c1': a('Color', '            Color col = Tmp.c1.set(noiseColor);', 'Tmp.c1 after dead accumulation; prior when noise leg off.'),
        'draw_particles_args': a('Variant', '            drawParticles(region, color, sizeMin, sizeMax, density, state.intensity, state.opacity, windx, windy, minAlpha, maxAlpha, sinSclMin, sinSclMax, sinMagMin, sinMagMax, randomParticleRotation);', '16 forwarded args or null when leg off/exploded before.'),
        'loop_truncated': a('bool', '            for(int i = 0; i < noiseLayers; i++){', 'True when noiseLayers exceeds the 10000 descriptor cap.'),
        'thrown_error': a('Variant', '    public void drawOver(WeatherState state){', 'NullPointerException/RuntimeException or null.'),
        'thrown_stage': a('Variant', '    public void drawOver(WeatherState state){', 'state_intensity_wind/assets_get/set_wrap/set_filter/noise_color_set/state_opacity/draw_noise/state_intensity_particles/draw_particles or null.')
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
