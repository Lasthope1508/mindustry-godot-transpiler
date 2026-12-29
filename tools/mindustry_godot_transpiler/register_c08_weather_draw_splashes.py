"""Weather.drawSplashes(TextureRegion[],float,float,float,float,float,float,Color,Liquid) register (N2961, C8-59 SLOT-X4, MIRROR single-owner). Ops-descriptor pure-draw frame (precedent MirrorFilter.draw N2923 / Planet.drawClouds N2924): stroke/color/alpha/rect/lineAngle ops descriptors, real arc Rand seed-0 sequence, Rect setCentered/grow/bounds/overlaps, Mathf.mod/slope and Draw byte packing in GD. Semantics: order differs from drawParticles/drawSplashes -- r1 centered camera view grown by padding parameter, total saturating Java int cast then halved by int division, Lines.stroke(stroke) BEFORE rand.setSeed(0), t=Time.time/timeScale; per splash rand order offset, x with +pos*953, y with -pos*453 where pos truncates t+offset toward zero and life is the signed remainder; mod wraps into r1; only overlaps read tileWorld; liquid leg on liquidDrop identity equal to splasher (null equals null) sets Tmp.c1 from floor.mapColor mul 1.5 rgb clamp then a(opacity), rect at index trunc(life*(length-1)); dry leg on liquidDrop null and floor not solid emits color, alpha slope(life)*opacity, two sign lines at 45/135 degrees; NO final Draw.reset. Descriptor list capped at 10000 with loop_truncated (deviation in DEFERRED). FREE-check at HEAD c7a09d50c: java_method exact/prefix/bare 0-hit for Weather.drawSplashes/drawSplashes; 21 characteristic body literals 0-hit in exact_exprs (shared setCentered/bounds/grow/stroke/setSeed/mod/for lines owner N2959/N2960/N2791 deferred); registry stem and GD symbol 0-hit; planned files absent; N2961 free in ledger/GOAL/registry/git log, ledger 2424 / registry 26562 before slice. MIRROR: java_source contains /type/, single-owner bundle; register rebuilds type_slices and type_api_contracts shards (slices before contracts), mirror key verified at JSON level."""

import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Weather.java'
PROOF = '/root/C08WeatherDrawSplashesProof'
OWNER = 'SourceContentRegistryRuntimeState.source_weather_draw_splashes_state'
PREFIX = 'source_weather_draw_splashes_state'
TESTS = ['test_c08_weather_draw_splashes_registration', 'test_all_c08_weather_draw_splashes_input_evidence_is_exact', 'test_weather_draw_splashes_state', 'test_reference_graph_and_actual_c08_weather_draw_splashes']
SLICE_SOURCES = ['core/src/mindustry/type/Weather.java']
EXACT_EXPRS = ['    public static void drawSplashes(TextureRegion[] splashes, float padding, float density, float intensity, float opacity, float timeScale, float stroke, Color color, Liquid splasher){', '        int total = (int)(Tmp.r1.area() / density * intensity) / 2;', '        float t = Time.time / timeScale;', '            float offset = rand.random(0f, 1f);', '            float time = t + offset;', '            int pos = (int)((time));', '            float life = time % 1f;', '            float x = (rand.random(0f, boundMax) + pos*953);', '            float y = (rand.random(0f, boundMax) - pos*453);', '            if(Tmp.r3.setCentered(x, y, life * 4f).overlaps(Tmp.r2)){', '                Tile tile = world.tileWorld(x, y);', '                if(tile != null && tile.floor().liquidDrop == splasher){', '                    Draw.color(Tmp.c1.set(tile.floor().mapColor).mul(1.5f).a(opacity));', '                    Draw.rect(splashes[(int)(life * (splashes.length - 1))], x, y);', '                }else if(tile != null && tile.floor().liquidDrop == null && !tile.floor().solid){', '                    Draw.color(color);', '                    Draw.alpha(Mathf.slope(life) * opacity);', '                    float space = 45f;', '                    for(int j : Mathf.signs){', '                        Tmp.v1.trns(90f + j*space, 1f + 5f * life);', '                        Lines.lineAngle(x + Tmp.v1.x, y + Tmp.v1.y, 90f + j*space, 3f * (1f - life));']
JAVA_METHOD = 'Weather.drawSplashes(TextureRegion[],float,float,float,float,float,float,Color,Liquid)'
JAVA_CLASS = 'mindustry.type.Weather'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Weather.drawSplashes(TextureRegion[],float,float,float,float,float,float,Color,Liquid) Windows Godot proof -- debt in GOAL.md section 5: the N2961 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor pure-draw frame (precedent N2923/N2924): ops descriptors with real arc Rand/Rect/Mathf/Draw math in GD; owned shared lines not re-claimed: setCentered/bounds/mod-wrap lines (owner N2959), grow/stroke lines (owner N2960), setSeed line (owner N2959), for-loop line (owner N2791), closing brace lines (owner N2497).', 'Semantics: total halved by int division after saturating cast; stroke before seed unlike drawParticles/drawRain; pos truncates toward zero, life signed remainder, x/y drift pos*953/pos*453 with Java int wrap; liquid leg identity includes null equals null; splashes null explodes reading length after color op, empty/out-of-range index ArrayIndexOutOfBounds after color op; dry leg slope alpha and two sign lines; no final reset; camera null explodes before seed keeping prior r1/r2.', 'Deviation: descriptor particle list capped at 10000 entries; total above the cap sets loop_truncated instead of iterating the full Java total (density 0 saturates to 1073741823 after halving). Totals at or below the cap are exact.', 'MIRROR: java_source contains /type/, single-owner bundle; register rebuilds type_slices and type_api_contracts shards (slices before contracts) and the mirror key is verified at JSON level.', 'FREE-check at HEAD c7a09d50c: java_method exact/prefix/bare 0-hit for Weather.drawSplashes/drawSplashes; 21 characteristic body literals 0-hit in exact_exprs (shared lines owner N2959/N2960/N2791 deferred); registry stem and GD symbol 0-hit; planned files absent; N2961 free in ledger/GOAL/registry/git log, ledger 2424 / registry 26562 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'splashes': a('Array', '                    Draw.rect(splashes[(int)(life * (splashes.length - 1))], x, y);', 'Splash region tokens indexed by life.'),
        'splashes_null': a('bool', '                    Draw.rect(splashes[(int)(life * (splashes.length - 1))], x, y);', 'True when splashes is null; explodes reading length after color op.'),
        'padding': a('float', '        Tmp.r1.grow(padding);', 'r1 grow amount, direct parameter.'),
        'density': a('float', '        int total = (int)(Tmp.r1.area() / density * intensity) / 2;', 'Total divisor; zero saturates the Java int cast.'),
        'intensity': a('float', '        int total = (int)(Tmp.r1.area() / density * intensity) / 2;', 'Total multiplier before halving.'),
        'opacity': a('float', '                    Draw.color(Tmp.c1.set(tile.floor().mapColor).mul(1.5f).a(opacity));', 'Liquid leg alpha assignment; dry leg slope multiplier.'),
        'time_scale': a('float', '        float t = Time.time / timeScale;', 't divisor.'),
        'stroke': a('float', '        Lines.stroke(stroke);', 'Lines.stroke thickness before seed.'),
        'color_null': a('bool', '                    Draw.color(color);', 'True when dry-leg color is null.'),
        'color': a('Color', '                    Draw.color(color);', 'Dry leg color packed rgb and own alpha bytes.'),
        'splasher_null': a('bool', '                if(tile != null && tile.floor().liquidDrop == splasher){', 'True when splasher is null; identity match with null liquidDrop.'),
        'splasher': a('String', '                if(tile != null && tile.floor().liquidDrop == splasher){', 'Splasher liquid identity token.'),
        'time': a('float', '        float t = Time.time / timeScale;', 'Time.time base.'),
        'camera_null': a('bool', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'True when Core.camera is null; explodes before seed.'),
        'camera_x': a('float', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'Camera position x centering r1 and bounds r2.'),
        'camera_y': a('float', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'Camera position y.'),
        'camera_width': a('float', '        Core.camera.bounds(Tmp.r2);', 'Camera width for bounds r2.'),
        'camera_height': a('float', '        Core.camera.bounds(Tmp.r2);', 'Camera height for bounds r2.'),
        'graphics_width': a('int', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'Core.graphics width divided by minScale.'),
        'graphics_height': a('int', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'Core.graphics height divided by minScale.'),
        'min_scale': a('float', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'renderer.minScale() callee result; zero gives Inf view size.'),
        'tile_null': a('bool', '                Tile tile = world.tileWorld(x, y);', 'True when tileWorld returns null for every splash.'),
        'floor_null': a('bool', '                if(tile != null && tile.floor().liquidDrop == splasher){', 'True when tile.floor() is null; explodes in first condition.'),
        'liquid_drop_null': a('bool', '                }else if(tile != null && tile.floor().liquidDrop == null && !tile.floor().solid){', 'True when floor.liquidDrop is null.'),
        'liquid_drop': a('String', '                if(tile != null && tile.floor().liquidDrop == splasher){', 'Floor liquidDrop identity token.'),
        'floor_solid': a('bool', '                }else if(tile != null && tile.floor().liquidDrop == null && !tile.floor().solid){', 'Floor solid flag blocking the dry leg.'),
        'map_color_null': a('bool', '                    Draw.color(Tmp.c1.set(tile.floor().mapColor).mul(1.5f).a(opacity));', 'True when floor.mapColor is null; explodes in Tmp.c1.set.'),
        'map_color': a('Color', '                    Draw.color(Tmp.c1.set(tile.floor().mapColor).mul(1.5f).a(opacity));', 'Floor mapColor multiplied by 1.5 rgb clamped.'),
        'rect_throws': a('bool', '                    Draw.rect(splashes[(int)(life * (splashes.length - 1))], x, y);', 'True when Draw.rect throws after color op.'),
        'line_throws': a('bool', '                        Lines.lineAngle(x + Tmp.v1.x, y + Tmp.v1.y, 90f + j*space, 3f * (1f - life));', 'True when Lines.lineAngle throws after color/alpha ops.'),
        'prior_r1': a('Array', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'Prior Tmp.r1 kept on camera explosion.'),
        'prior_r2': a('Array', '        Core.camera.bounds(Tmp.r2);', 'Prior Tmp.r2 kept on camera explosion.'),
        'prior_c1': a('Color', '                    Draw.color(Tmp.c1.set(tile.floor().mapColor).mul(1.5f).a(opacity));', 'Prior Tmp.c1 kept before liquid leg assigns.'),
    }
    method_outputs = {
        'ops': a('Array', '        Lines.stroke(stroke);', 'stroke then liquid color/rect or dry color/alpha/line pairs; no reset op.'),
        'particles': a('Array', '            float offset = rand.random(0f, 1f);', 'Per-splash offset/time/pos/life/x/y/size/overlaps/branch/index descriptors, capped at 10000.'),
        'total': a('Variant', '        int total = (int)(Tmp.r1.area() / density * intensity) / 2;', 'Saturating Java int cast halved by int division; null before bounds.'),
        'r1': a('Array', '        Tmp.r1.grow(padding);', 'Tmp.r1 centered view rect grown by padding.'),
        'r2': a('Array', '        Core.camera.bounds(Tmp.r2);', 'Tmp.r2 camera bounds rect.'),
        'rect_count': a('int', '                    Draw.rect(splashes[(int)(life * (splashes.length - 1))], x, y);', 'Successful liquid rect count.'),
        'line_count': a('int', '                        Lines.lineAngle(x + Tmp.v1.x, y + Tmp.v1.y, 90f + j*space, 3f * (1f - life));', 'Successful dry lineAngle count, two per dry splash.'),
        'rand_draws': a('int', '        rand.setSeed(0);', 'Rand draws consumed: 3 per splash.'),
        'loop_truncated': a('bool', '        for(int i = 0; i < total; i++){', 'True when total exceeds the 10000 descriptor cap.'),
        'seed_applied': a('bool', '        rand.setSeed(0);', 'Seed runs after stroke; false on camera explosion.'),
        't': a('Variant', '        float t = Time.time / timeScale;', 'Time.time/timeScale; null before stroke.'),
        'c1': a('Color', '                    Draw.color(Tmp.c1.set(tile.floor().mapColor).mul(1.5f).a(opacity));', 'Tmp.c1 after liquid leg set/mul/a, prior otherwise.'),
        'thrown_error': a('Variant', '    public static void drawSplashes(TextureRegion[] splashes, float padding, float density, float intensity, float opacity, float timeScale, float stroke, Color color, Liquid splasher){', 'NullPointerException/ArrayIndexOutOfBoundsException/RuntimeException or null.'),
        'thrown_stage': a('Variant', '    public static void drawSplashes(TextureRegion[] splashes, float padding, float density, float intensity, float opacity, float timeScale, float stroke, Color color, Liquid splasher){', 'camera_position/tile_floor/map_color/splashes_length/splashes_index/draw_color/rect/line_angle or null.'),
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
        ('N2961', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2961', {})
    source_symbols.upsert_source_slice(GODOT, 'N2961', dict(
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
