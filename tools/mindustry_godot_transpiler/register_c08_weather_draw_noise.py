"""Weather.drawNoise(Texture,Color,float,float,float,float,float,float,float) register (N2956, C8-58 SLOT-X4, MIRROR bundle). Ops-descriptor pure-draw frame (precedent MirrorFilter.draw N2923 / Planet.drawClouds N2924): alpha/tint/rect ops descriptors, real arc Draw.alpha byte clamp, Draw.tint alpha-byte, TextureRegion set/scroll and Camera bounds in GD. Semantics: Draw.alpha(opacity) clamped byte first, Draw.tint(color) rgb with that alpha, neither reset at the end; speed/wind/scale/scroll float32 stepwise, scale Inf at noisescl 0; texture assigned before camera bounds so camera null explodes after the swap; noise null explodes inside region set reading texture.width keeping prior uv/size; scroll wraps uv by Java remainder, rect height negative. FREE-check at HEAD 0b23c837: java_method exact/prefix/bare 0-hit for Weather.drawNoiseLayers/Weather.drawNoise/drawNoiseLayers/drawNoise; all characteristic body literals 0-hit in exact_exprs (closing braces generic owner N2497 deferred); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2956 free in ledger/GOAL/registry/git log, ledger 2419 / registry 26257 before slice. MIRROR bundle: bundle java_source contains /type/ (both rows, same Weather.java), so after both register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Weather.java'
PROOF = '/root/C08WeatherDrawNoiseProof'
OWNER = 'SourceContentRegistryRuntimeState.source_weather_draw_noise_state'
PREFIX = 'source_weather_draw_noise_state'
TESTS = ['test_c08_weather_draw_noise_registration', 'test_all_c08_weather_draw_noise_input_evidence_is_exact', 'test_weather_draw_noise_state', 'test_reference_graph_and_actual_c08_weather_draw_noise']
SLICE_SOURCES = ['core/src/mindustry/type/Weather.java']
EXACT_EXPRS = ['    public static void drawNoise(Texture noise, Color color, float noisescl, float opacity, float baseSpeed, float intensity, float vwindx, float vwindy, float offset){', '        Draw.alpha(opacity);', '        Draw.tint(color);', '        float speed = baseSpeed * intensity;', '        float windx = vwindx * speed, windy = vwindy * speed;', '        float scale = 1f / noisescl;', '        float scroll = Time.time * scale + offset;', '        Tmp.tr1.texture = noise;', '        Core.camera.bounds(Tmp.r1);', '        Tmp.tr1.set(Tmp.r1.x*scale, Tmp.r1.y*scale, (Tmp.r1.x + Tmp.r1.width)*scale, (Tmp.r1.y + Tmp.r1.height)*scale);', '        Tmp.tr1.scroll(-windx * scroll, -windy * scroll);', '        Draw.rect(Tmp.tr1, Core.camera.position.x, Core.camera.position.y, Core.camera.width, -Core.camera.height);']
JAVA_METHOD = 'Weather.drawNoise(Texture,Color,float,float,float,float,float,float,float)'
JAVA_CLASS = 'mindustry.type.Weather'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Weather.drawNoise(Texture,Color,float,float,float,float,float,float,float) Windows Godot proof -- debt in GOAL.md section 5: the N2956 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor pure-draw frame (precedent N2923/N2924): ops descriptors with real arc alpha/tint/region math in GD; owned generic lines not re-claimed: closing brace lines (owner N2497).', 'Semantics: alpha byte clamp truncates, tint alpha is byte/255, no alpha/tint reset; texture swap before bounds; noise null inside region set keeps prior uv/size; scroll Java-remainder wrap; rect height negated; noisescl 0 gives Inf scale and NaN region.', 'Bundled-slice note: the two N2956 methods (Weather.drawNoiseLayers(Texture,Color,float,float,float,float,float,float,int,float,float,float,float); Weather.drawNoise(Texture,Color,float,float,float,float,float,float,float)) have their own register scripts merging into the SAME N2956 ledger entry; both live in SourceContentRegistryRuntimeState in Java order (drawNoiseLayers 237 before drawNoise 251, after RainWeather.drawUnder in this home); merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/ (both rows, same Weather.java), so after both register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 0b23c837: java_method exact/prefix/bare 0-hit for Weather.drawNoiseLayers/Weather.drawNoise/drawNoiseLayers/drawNoise; all characteristic body literals 0-hit in exact_exprs (closing braces generic owner N2497 deferred); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2956 free in ledger/GOAL/registry/git log, ledger 2419 / registry 26257 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'noise_null': a('bool', '        Tmp.tr1.texture = noise;', 'True when noise texture is null; assigned, then explodes in region set.'),
        'noise_width': a('int', '        Tmp.tr1.set(Tmp.r1.x*scale, Tmp.r1.y*scale, (Tmp.r1.x + Tmp.r1.width)*scale, (Tmp.r1.y + Tmp.r1.height)*scale);', 'Noise texture width for region size and scroll wrap.'),
        'noise_height': a('int', '        Tmp.tr1.set(Tmp.r1.x*scale, Tmp.r1.y*scale, (Tmp.r1.x + Tmp.r1.width)*scale, (Tmp.r1.y + Tmp.r1.height)*scale);', 'Noise texture height.'),
        'color_null': a('bool', '        Draw.tint(color);', 'True when color is null; explodes at tint after alpha.'),
        'color': a('Color', '        Draw.tint(color);', 'Tint rgb; alpha comes from the alpha byte.'),
        'noisescl': a('float', '        float scale = 1f / noisescl;', 'Noise scale; scale = 1/noisescl, zero gives Inf.'),
        'opacity': a('float', '        Draw.alpha(opacity);', 'Opacity clamped to a byte, truncating.'),
        'base_speed': a('float', '        float speed = baseSpeed * intensity;', 'Base speed times intensity.'),
        'intensity': a('float', '        float speed = baseSpeed * intensity;', 'Intensity multiplier.'),
        'vwindx': a('float', '        float windx = vwindx * speed, windy = vwindy * speed;', 'Wind x factor.'),
        'vwindy': a('float', '        float windx = vwindx * speed, windy = vwindy * speed;', 'Wind y factor.'),
        'offset': a('float', '        float scroll = Time.time * scale + offset;', 'Scroll offset added after time*scale.'),
        'time': a('float', '        float scroll = Time.time * scale + offset;', 'Time.time.'),
        'camera_null': a('bool', '        Core.camera.bounds(Tmp.r1);', 'True when Core.camera is null; explodes at bounds after texture assign.'),
        'camera_x': a('float', '        Draw.rect(Tmp.tr1, Core.camera.position.x, Core.camera.position.y, Core.camera.width, -Core.camera.height);', 'Camera position x.'),
        'camera_y': a('float', '        Draw.rect(Tmp.tr1, Core.camera.position.x, Core.camera.position.y, Core.camera.width, -Core.camera.height);', 'Camera position y.'),
        'camera_width': a('float', '        Draw.rect(Tmp.tr1, Core.camera.position.x, Core.camera.position.y, Core.camera.width, -Core.camera.height);', 'Camera width.'),
        'camera_height': a('float', '        Draw.rect(Tmp.tr1, Core.camera.position.x, Core.camera.position.y, Core.camera.width, -Core.camera.height);', 'Camera height, rect height negated.'),
        'prior_u': a('float', '        Tmp.tr1.set(Tmp.r1.x*scale, Tmp.r1.y*scale, (Tmp.r1.x + Tmp.r1.width)*scale, (Tmp.r1.y + Tmp.r1.height)*scale);', 'Prior Tmp.tr1 u kept on explosion before set.'),
        'prior_v': a('float', '        Tmp.tr1.set(Tmp.r1.x*scale, Tmp.r1.y*scale, (Tmp.r1.x + Tmp.r1.width)*scale, (Tmp.r1.y + Tmp.r1.height)*scale);', 'Prior Tmp.tr1 v.'),
        'prior_u2': a('float', '        Tmp.tr1.set(Tmp.r1.x*scale, Tmp.r1.y*scale, (Tmp.r1.x + Tmp.r1.width)*scale, (Tmp.r1.y + Tmp.r1.height)*scale);', 'Prior Tmp.tr1 u2.'),
        'prior_v2': a('float', '        Tmp.tr1.set(Tmp.r1.x*scale, Tmp.r1.y*scale, (Tmp.r1.x + Tmp.r1.width)*scale, (Tmp.r1.y + Tmp.r1.height)*scale);', 'Prior Tmp.tr1 v2.'),
        'prior_width': a('int', '        Tmp.tr1.set(Tmp.r1.x*scale, Tmp.r1.y*scale, (Tmp.r1.x + Tmp.r1.width)*scale, (Tmp.r1.y + Tmp.r1.height)*scale);', 'Prior Tmp.tr1 width.'),
        'prior_height': a('int', '        Tmp.tr1.set(Tmp.r1.x*scale, Tmp.r1.y*scale, (Tmp.r1.x + Tmp.r1.width)*scale, (Tmp.r1.y + Tmp.r1.height)*scale);', 'Prior Tmp.tr1 height.'),
        'prior_texture_null': a('bool', '        Tmp.tr1.texture = noise;', 'Prior Tmp.tr1 texture presence kept on tint explosion.'),
    }
    method_outputs = {
        'ops': a('Array', '        Draw.rect(Tmp.tr1, Core.camera.position.x, Core.camera.position.y, Core.camera.width, -Core.camera.height);', 'alpha, tint, rect ops in Java order, no reset.'),
        'alpha_byte': a('int', '        Draw.alpha(opacity);', 'int(clamp(opacity)*255) truncating, NaN gives 0.'),
        'tint_color': a('Variant', '        Draw.tint(color);', 'Color rgb with alpha byte/255, null on color null.'),
        'speed': a('Variant', '        float speed = baseSpeed * intensity;', 'baseSpeed*intensity float32, null before tint.'),
        'windx': a('Variant', '        float windx = vwindx * speed, windy = vwindy * speed;', 'vwindx*speed float32.'),
        'windy': a('Variant', '        float windx = vwindx * speed, windy = vwindy * speed;', 'vwindy*speed float32.'),
        'scale': a('Variant', '        float scale = 1f / noisescl;', '1/noisescl float32, Inf at zero.'),
        'scroll': a('Variant', '        float scroll = Time.time * scale + offset;', 'time*scale+offset float32 stepwise.'),
        'bounds': a('Variant', '        Core.camera.bounds(Tmp.r1);', 'Camera bounds rect array, null on camera null or earlier.'),
        'region_u': a('float', '        Tmp.tr1.scroll(-windx * scroll, -windy * scroll);', 'Tmp.tr1 u after set and scroll wrap.'),
        'region_v': a('float', '        Tmp.tr1.scroll(-windx * scroll, -windy * scroll);', 'Tmp.tr1 v after set and scroll wrap.'),
        'region_u2': a('float', '        Tmp.tr1.scroll(-windx * scroll, -windy * scroll);', 'Tmp.tr1 u2 after scroll.'),
        'region_v2': a('float', '        Tmp.tr1.scroll(-windx * scroll, -windy * scroll);', 'Tmp.tr1 v2 after scroll.'),
        'region_width': a('int', '        Tmp.tr1.set(Tmp.r1.x*scale, Tmp.r1.y*scale, (Tmp.r1.x + Tmp.r1.width)*scale, (Tmp.r1.y + Tmp.r1.height)*scale);', 'Region width Math.round, 1x1 adjust applied.'),
        'region_height': a('int', '        Tmp.tr1.set(Tmp.r1.x*scale, Tmp.r1.y*scale, (Tmp.r1.x + Tmp.r1.width)*scale, (Tmp.r1.y + Tmp.r1.height)*scale);', 'Region height Math.round.'),
        'texture_null': a('bool', '        Tmp.tr1.texture = noise;', 'Tmp.tr1 texture presence after assign.'),
        'thrown_error': a('Variant', '    public static void drawNoise(Texture noise, Color color, float noisescl, float opacity, float baseSpeed, float intensity, float vwindx, float vwindy, float offset){', 'NullPointerException or null.'),
        'thrown_stage': a('Variant', '    public static void drawNoise(Texture noise, Color color, float noisescl, float opacity, float baseSpeed, float intensity, float vwindx, float vwindy, float offset){', 'tint/camera_bounds/region_set or null.'),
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
