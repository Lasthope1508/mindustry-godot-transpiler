"""Weather.drawNoiseLayers(Texture,Color,float,float,float,float,float,float,int,float,float,float,float) register (N2956, C8-58 SLOT-X4, MIRROR bundle). Ops-descriptor pure-draw frame (precedent MirrorFilter.draw N2923 / Planet.drawClouds N2924): draw_noise markers plus callee ops, real float32 accumulation in GD. Semantics: col = Tmp.c1.set(color), each layer drawNoise(noise, col, noisescl*sscl, salpha*opacity, sspeed*baseSpeed, intensity, vwindx, vwindy, offset) with the same col object, then sspeed/salpha/sscl multiply, offset += 0.29, col.mul(layerColorM) rgb only with clamp so tint accumulates; layers <= 0 still sets col and emits nothing; color null explodes at the set keeping prior Tmp color; a drawNoise explosion stops before that layer's multipliers and mul. FREE-check at HEAD 0b23c837: java_method exact/prefix/bare 0-hit for Weather.drawNoiseLayers/Weather.drawNoise/drawNoiseLayers/drawNoise; all characteristic body literals 0-hit in exact_exprs (closing braces generic owner N2497 deferred); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2956 free in ledger/GOAL/registry/git log, ledger 2419 / registry 26257 before slice. MIRROR bundle: bundle java_source contains /type/ (both rows, same Weather.java), so after both register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Weather.java'
PROOF = '/root/C08WeatherDrawNoiseLayersProof'
OWNER = 'SourceContentRegistryRuntimeState.source_weather_draw_noise_layers_state'
PREFIX = 'source_weather_draw_noise_layers_state'
TESTS = ['test_c08_weather_draw_noise_layers_registration', 'test_all_c08_weather_draw_noise_layers_input_evidence_is_exact', 'test_weather_draw_noise_layers_state', 'test_reference_graph_and_actual_c08_weather_draw_noise_layers']
SLICE_SOURCES = ['core/src/mindustry/type/Weather.java']
EXACT_EXPRS = ['    public static void drawNoiseLayers(Texture noise, Color color, float noisescl, float opacity, float baseSpeed, float intensity, float vwindx, float vwindy,', '                                       int layers, float layerSpeedM , float layerAlphaM, float layerSclM, float layerColorM){', '        float sspeed = 1f, sscl = 1f, salpha = 1f, offset = 0f;', '        Color col = Tmp.c1.set(color);', '        for(int i = 0; i < layers; i++){', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', '            sspeed *= layerSpeedM;', '            salpha *= layerAlphaM;', '            sscl *= layerSclM;', '            offset += 0.29f;', '            col.mul(layerColorM);']
JAVA_METHOD = 'Weather.drawNoiseLayers(Texture,Color,float,float,float,float,float,float,int,float,float,float,float)'
JAVA_CLASS = 'mindustry.type.Weather'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Weather.drawNoiseLayers(Texture,Color,float,float,float,float,float,float,int,float,float,float,float) Windows Godot proof -- debt in GOAL.md section 5: the N2956 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor pure-draw frame (precedent N2923/N2924): ops descriptors with real arc alpha/tint/region math in GD; owned generic lines not re-claimed: closing brace lines (owner N2497).', 'Semantics: same col object forwarded each layer, tint accumulates through col.mul rgb-only clamp; multipliers and offset update after each completed layer only; layers <= 0 sets col with no ops; color null before loop; callee explosion keeps partial multipliers and unmulled col.', 'Bundled-slice note: the two N2956 methods (Weather.drawNoiseLayers(Texture,Color,float,float,float,float,float,float,int,float,float,float,float); Weather.drawNoise(Texture,Color,float,float,float,float,float,float,float)) have their own register scripts merging into the SAME N2956 ledger entry; both live in SourceContentRegistryRuntimeState in Java order (drawNoiseLayers 237 before drawNoise 251, after RainWeather.drawUnder in this home); merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/ (both rows, same Weather.java), so after both register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 0b23c837: java_method exact/prefix/bare 0-hit for Weather.drawNoiseLayers/Weather.drawNoise/drawNoiseLayers/drawNoise; all characteristic body literals 0-hit in exact_exprs (closing braces generic owner N2497 deferred); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2956 free in ledger/GOAL/registry/git log, ledger 2419 / registry 26257 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'noise_null': a('bool', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'True when noise texture is null; explodes inside the first drawNoise region set.'),
        'noise_width': a('int', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Noise texture width forwarded to drawNoise.'),
        'noise_height': a('int', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Noise texture height forwarded to drawNoise.'),
        'color_null': a('bool', '        Color col = Tmp.c1.set(color);', 'True when color is null; explodes at Tmp.c1.set before the loop.'),
        'color': a('Color', '        Color col = Tmp.c1.set(color);', 'Color copied into Tmp.c1, then mulled per layer.'),
        'noisescl': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Base noise scale, multiplied by sscl per layer.'),
        'opacity': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Base opacity, multiplied by salpha per layer.'),
        'base_speed': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Base speed, multiplied by sspeed per layer.'),
        'intensity': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Intensity forwarded unchanged.'),
        'vwindx': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Wind x forwarded unchanged.'),
        'vwindy': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Wind y forwarded unchanged.'),
        'layers': a('int', '        for(int i = 0; i < layers; i++){', 'Layer count; zero or negative emits nothing but col is set.'),
        'layer_speed_m': a('float', '            sspeed *= layerSpeedM;', 'Speed multiplier after each layer.'),
        'layer_alpha_m': a('float', '            salpha *= layerAlphaM;', 'Alpha multiplier after each layer.'),
        'layer_scl_m': a('float', '            sscl *= layerSclM;', 'Scale multiplier after each layer.'),
        'layer_color_m': a('float', '            col.mul(layerColorM);', 'Color rgb multiplier after each layer, alpha kept, clamped.'),
        'time': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Time.time read inside drawNoise.'),
        'camera_null': a('bool', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'True when Core.camera is null; explodes at bounds in drawNoise.'),
        'camera_x': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Camera position x.'),
        'camera_y': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Camera position y.'),
        'camera_width': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Camera width.'),
        'camera_height': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Camera height.'),
        'prior_color': a('Color', '        Color col = Tmp.c1.set(color);', 'Prior Tmp.c1 kept when color is null.'),
        'prior_u': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Prior Tmp.tr1 u carried into the first layer.'),
        'prior_v': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Prior Tmp.tr1 v.'),
        'prior_u2': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Prior Tmp.tr1 u2.'),
        'prior_v2': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Prior Tmp.tr1 v2.'),
        'prior_width': a('int', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Prior Tmp.tr1 width.'),
        'prior_height': a('int', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Prior Tmp.tr1 height.'),
        'prior_texture_null': a('bool', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Prior Tmp.tr1 texture presence.'),
    }
    method_outputs = {
        'ops': a('Array', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'draw_noise markers plus callee alpha/tint/rect ops per layer.'),
        'col': a('Color', '            col.mul(layerColorM);', 'Tmp.c1 final after per-layer mul, or prior on color null.'),
        'sspeed': a('float', '            sspeed *= layerSpeedM;', 'Final speed multiplier, partial on explosion.'),
        'sscl': a('float', '            sscl *= layerSclM;', 'Final scale multiplier.'),
        'salpha': a('float', '            salpha *= layerAlphaM;', 'Final alpha multiplier.'),
        'offset': a('float', '            offset += 0.29f;', 'Final offset after completed layers.'),
        'layers_done': a('int', '        for(int i = 0; i < layers; i++){', 'Completed drawNoise calls.'),
        'region_u': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Tmp.tr1 u after the last layer.'),
        'region_v': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Tmp.tr1 v after the last layer.'),
        'region_u2': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Tmp.tr1 u2 after the last layer.'),
        'region_v2': a('float', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Tmp.tr1 v2 after the last layer.'),
        'region_width': a('int', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Tmp.tr1 width after the last layer.'),
        'region_height': a('int', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Tmp.tr1 height after the last layer.'),
        'texture_null': a('bool', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Tmp.tr1 texture presence after the last layer.'),
        'alpha_byte': a('Variant', '            drawNoise(noise, col, noisescl * sscl, salpha * opacity, sspeed * baseSpeed, intensity, vwindx, vwindy, offset);', 'Last alpha byte set, null when no layer ran.'),
        'thrown_error': a('Variant', '    public static void drawNoiseLayers(Texture noise, Color color, float noisescl, float opacity, float baseSpeed, float intensity, float vwindx, float vwindy,', 'NullPointerException or null.'),
        'thrown_stage': a('Variant', '    public static void drawNoiseLayers(Texture noise, Color color, float noisescl, float opacity, float baseSpeed, float intensity, float vwindx, float vwindy,', 'color_set/camera_bounds/region_set or null.'),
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
        ('N2956', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2956', {})
    source_symbols.upsert_source_slice(GODOT, 'N2956', dict(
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
