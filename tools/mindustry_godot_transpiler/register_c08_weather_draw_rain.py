"""Weather.drawRain(float,float,float,float,float,float,float,Color) register (N2960, C8-59 SLOT-X3, MIRROR single-owner). Ops-descriptor pure-draw frame (precedent MirrorFilter.draw N2923 / Planet.drawClouds N2924): stroke/color/alpha/lineAngle ops descriptors, real arc Rand seed-0 sequence, Rect setCentered/grow/bounds/overlaps, Mathf.mod and Draw/Lines byte packing in GD. Semantics: rand.setSeed(0) first; padding sizeMax*0.9; r1 centered camera view grown by padding; total saturating Java int cast; Lines.stroke(stroke) then alpha=Draw.getColorAlpha() (prior packed alpha byte/255) then Draw.color(color); NO final Draw.reset or color restore, unlike drawParticles; per drop rand order scl, scl2, size, x with +time*xspeed*scl2, y with -time*yspeed*scl, tint rand(1)*alpha; mod wraps into r1; only overlaps emit alpha then lineAngle at Angles.angle(xspeed*scl2,-yspeed*scl) length size/2. Descriptor list capped at 10000 with loop_truncated (deviation in DEFERRED). FREE-check at HEAD 5c4ad7ce7: java_method exact/prefix/bare 0-hit for Weather.drawRain/drawRain; 11 characteristic body literals 0-hit in exact_exprs (shared seed/setCentered/bounds/total/scl/size/mod/overlaps lines owner N2959, for-loop owner N2791, closing braces generic owner N2497 deferred); registry stem and GD symbol 0-hit; planned files absent; N2960 free in ledger/GOAL/registry/git log, ledger 2423 / registry 26528 before slice. MIRROR: java_source contains /type/, single-owner bundle; register rebuilds type_slices and type_api_contracts shards (slices before contracts), mirror key verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Weather.java'
PROOF = '/root/C08WeatherDrawRainProof'
OWNER = 'SourceContentRegistryRuntimeState.source_weather_draw_rain_state'
PREFIX = 'source_weather_draw_rain_state'
TESTS = ['test_c08_weather_draw_rain_registration', 'test_all_c08_weather_draw_rain_input_evidence_is_exact', 'test_weather_draw_rain_state', 'test_reference_graph_and_actual_c08_weather_draw_rain']
SLICE_SOURCES = ['core/src/mindustry/type/Weather.java']
EXACT_EXPRS = ['    public static void drawRain(float sizeMin, float sizeMax, float xspeed, float yspeed, float density, float intensity, float stroke, Color color){', '        float padding = sizeMax*0.9f;', '        Tmp.r1.grow(padding);', '        Lines.stroke(stroke);', '        float alpha = Draw.getColorAlpha();', '        Draw.color(color);', '            float x = (rand.random(0f, boundMax) + Time.time * xspeed * scl2);', '            float y = (rand.random(0f, boundMax) - Time.time * yspeed * scl);', '            float tint = rand.random(1f) * alpha;', '                Draw.alpha(tint);', '                Lines.lineAngle(x, y, Angles.angle(xspeed * scl2, - yspeed * scl), size/2f);']
JAVA_METHOD = 'Weather.drawRain(float,float,float,float,float,float,float,Color)'
JAVA_CLASS = 'mindustry.type.Weather'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Weather.drawRain(float,float,float,float,float,float,float,Color) Windows Godot proof -- debt in GOAL.md section 5: the N2960 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor pure-draw frame (precedent N2923/N2924): ops descriptors with real arc Rand/Rect/Mathf/Draw math in GD; owned shared lines not re-claimed: rand.setSeed/setCentered/bounds/total/scl/scl2/size/mod-wrap/overlaps lines (owner N2959), for-loop line (owner N2791), closing brace lines (owner N2497).', 'Semantics: seed 0 first; padding sizeMax*0.9; stroke before alpha read before color; alpha is prior packed color alpha byte/255; no final reset/color restore unlike drawParticles; y drift subtracts time*yspeed*scl; tint rand(1)*alpha; lineAngle angle from xspeed*scl2/-yspeed*scl, length size/2; color null explodes after stroke op; camera null at position read after seed; line throw after alpha op.', 'Deviation: descriptor particle list capped at 10000 entries; total above the cap sets loop_truncated instead of iterating the full Java total (density 0 saturates to 2147483647). Totals at or below the cap are exact.', 'MIRROR: java_source contains /type/, single-owner bundle; register rebuilds type_slices and type_api_contracts shards (slices before contracts) and the mirror key is verified at JSON level.', 'FREE-check at HEAD 5c4ad7ce7: java_method exact/prefix/bare 0-hit for Weather.drawRain/drawRain; 11 characteristic body literals 0-hit in exact_exprs (shared lines owner N2959, for-loop owner N2791, closing braces owner N2497 deferred); registry stem and GD symbol 0-hit; planned files absent; N2960 free in ledger/GOAL/registry/git log, ledger 2423 / registry 26528 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'size_min': a('float', '            float size = rand.random(sizeMin, sizeMax);', 'Drop size rand lower bound.'),
        'size_max': a('float', '        float padding = sizeMax*0.9f;', 'Drop size rand upper bound; padding is sizeMax*0.9.'),
        'xspeed': a('float', '            float x = (rand.random(0f, boundMax) + Time.time * xspeed * scl2);', 'X drift added with time and scl2; angle x component.'),
        'yspeed': a('float', '            float y = (rand.random(0f, boundMax) - Time.time * yspeed * scl);', 'Y drift subtracted with time and scl; angle y component negated.'),
        'density': a('float', '        int total = (int)(Tmp.r1.area() / density * intensity);', 'Total divisor; zero saturates the Java int cast.'),
        'intensity': a('float', '        int total = (int)(Tmp.r1.area() / density * intensity);', 'Total multiplier.'),
        'stroke': a('float', '        Lines.stroke(stroke);', 'Lines.stroke thickness assigned before alpha read.'),
        'color_null': a('bool', '        Draw.color(color);', 'True when color is null; explodes at Draw.color after stroke.'),
        'color': a('Color', '        Draw.color(color);', 'Rain color packed rgb and own alpha bytes.'),
        'prior_alpha_byte': a('int', '        float alpha = Draw.getColorAlpha();', 'Prior packed color alpha byte; alpha read is byte/255.'),
        'time': a('float', '            float x = (rand.random(0f, boundMax) + Time.time * xspeed * scl2);', 'Time.time drift base.'),
        'camera_null': a('bool', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'True when Core.camera is null; explodes at position read after seed.'),
        'camera_x': a('float', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'Camera position x centering r1 and bounds r2.'),
        'camera_y': a('float', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'Camera position y.'),
        'camera_width': a('float', '        Core.camera.bounds(Tmp.r2);', 'Camera width for bounds r2.'),
        'camera_height': a('float', '        Core.camera.bounds(Tmp.r2);', 'Camera height for bounds r2.'),
        'graphics_width': a('int', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'Core.graphics width divided by minScale.'),
        'graphics_height': a('int', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'Core.graphics height divided by minScale.'),
        'min_scale': a('float', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'renderer.minScale() callee result; zero gives Inf view size.'),
        'line_throws': a('bool', '                Lines.lineAngle(x, y, Angles.angle(xspeed * scl2, - yspeed * scl), size/2f);', 'True when Lines.lineAngle throws; alpha op already emitted.'),
        'prior_r1': a('Array', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'Prior Tmp.r1 kept on camera explosion.'),
        'prior_r2': a('Array', '        Core.camera.bounds(Tmp.r2);', 'Prior Tmp.r2 kept on camera explosion.'),
    }
    method_outputs = {
        'ops': a('Array', '        Lines.stroke(stroke);', 'stroke, color, alpha/lineAngle pairs; no reset op.'),
        'particles': a('Array', '            float scl = rand.random(0.5f, 1f);', 'Per-drop scl/scl2/size/x/y/tint/angle/overlaps descriptors, capped at 10000.'),
        'total': a('Variant', '        int total = (int)(Tmp.r1.area() / density * intensity);', 'Java int cast of area/density*intensity, saturating; null before bounds.'),
        'r1': a('Array', '        Tmp.r1.grow(padding);', 'Tmp.r1 centered view rect grown by padding.'),
        'r2': a('Array', '        Core.camera.bounds(Tmp.r2);', 'Tmp.r2 camera bounds rect.'),
        'drawn_count': a('int', '                Lines.lineAngle(x, y, Angles.angle(xspeed * scl2, - yspeed * scl), size/2f);', 'Successful lineAngle count.'),
        'rand_draws': a('int', '        rand.setSeed(0);', 'Rand draws consumed: 6 per drop.'),
        'loop_truncated': a('bool', '        for(int i = 0; i < total; i++){', 'True when total exceeds the 10000 descriptor cap.'),
        'seed_applied': a('bool', '        rand.setSeed(0);', 'rand.setSeed(0) runs first, even on camera explosion.'),
        'alpha': a('Variant', '        float alpha = Draw.getColorAlpha();', 'Prior packed alpha byte/255 read after stroke; null before.'),
        'thrown_error': a('Variant', '    public static void drawRain(float sizeMin, float sizeMax, float xspeed, float yspeed, float density, float intensity, float stroke, Color color){', 'NullPointerException/RuntimeException or null.'),
        'thrown_stage': a('Variant', '    public static void drawRain(float sizeMin, float sizeMax, float xspeed, float yspeed, float density, float intensity, float stroke, Color color){', 'camera_position/draw_color/line_angle or null.'),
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
        ('N2960', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2960', {})
    source_symbols.upsert_source_slice(GODOT, 'N2960', dict(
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
