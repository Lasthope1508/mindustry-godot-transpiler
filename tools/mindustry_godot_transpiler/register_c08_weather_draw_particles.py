"""Weather.drawParticles(TextureRegion,Color,float,float,float,float,float,float,float,float,float,float,float,float,float,boolean) register (N2959, C8-59 SLOT-X2, MIRROR single-owner). Ops-descriptor pure-draw frame (precedent MirrorFilter.draw N2923 / Planet.drawClouds N2924): color/alpha/rect/reset ops descriptors, real arc Rand seed-0 sequence, Rect setCentered/grow/bounds/overlaps, Mathf.mod/sin table and Draw byte packing in GD. Semantics: rand.setSeed(0) first; r1 centered on camera with graphics/minScale view size grown by sizeMax*1.5; total is the saturating Java int cast of area/density*intensity (density 0 gives Integer.MAX_VALUE); Draw.color(color,opacity) before the loop so total<=0 still seeds, sets color and resets; per particle rand draw order scl, scl2, size, x, y, alpha, rotation only when randomParticleRotation (false draws nothing and shifts the sequence), then sin scale/magnitude with sin applied to unmodded y; mod wraps into r1; only r3-overlaps-r2 particles emit alpha then rect; a rect throw skips the final reset. Descriptor particle list capped at 10000 with loop_truncated (deviation recorded in DEFERRED). FREE-check at HEAD cec5e131b: java_method exact/prefix/bare 0-hit for Weather.drawParticles/drawParticles; 30 characteristic body literals 0-hit in exact_exprs (for-loop line owner N2791, Draw.reset owner N2923, closing braces generic owner N2497 deferred); registry stem and GD symbol 0-hit (generated stub only); planned register/test/proof files absent; N2959 free in ledger/GOAL/registry/git log, ledger 2422 / registry 26488 before slice. MIRROR: java_source contains /type/, single-owner bundle; register rebuilds type_slices and type_api_contracts shards (slices before contracts) and the mirror key is verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Weather.java'
PROOF = '/root/C08WeatherDrawParticlesProof'
OWNER = 'SourceContentRegistryRuntimeState.source_weather_draw_particles_state'
PREFIX = 'source_weather_draw_particles_state'
TESTS = ['test_c08_weather_draw_particles_registration', 'test_all_c08_weather_draw_particles_input_evidence_is_exact', 'test_weather_draw_particles_state', 'test_reference_graph_and_actual_c08_weather_draw_particles']
SLICE_SOURCES = ['core/src/mindustry/type/Weather.java']
EXACT_EXPRS = ['    public static void drawParticles(TextureRegion region, Color color,', '                              float sizeMin, float sizeMax,', '                              float density, float intensity, float opacity,', '                              float windx, float windy,', '                              float minAlpha, float maxAlpha,', '                              float sinSclMin, float sinSclMax, float sinMagMin, float sinMagMax,', '                              boolean randomParticleRotation){', '        rand.setSeed(0);', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', '        Tmp.r1.grow(sizeMax * 1.5f);', '        Core.camera.bounds(Tmp.r2);', '        int total = (int)(Tmp.r1.area() / density * intensity);', '        Draw.color(color, opacity);', '            float scl = rand.random(0.5f, 1f);', '            float scl2 = rand.random(0.5f, 1f);', '            float size = rand.random(sizeMin, sizeMax);', '            float x = (rand.random(0f, boundMax) + Time.time * windx * scl2);', '            float y = (rand.random(0f, boundMax) + Time.time * windy * scl);', '            float alpha = rand.random(minAlpha, maxAlpha);', '            float rotation = randomParticleRotation ? rand.random(0f, 360f) : 0f;', '            x += Mathf.sin(y, rand.random(sinSclMin, sinSclMax), rand.random(sinMagMin, sinMagMax));', '            x -= Tmp.r1.x;', '            y -= Tmp.r1.y;', '            x = Mathf.mod(x, Tmp.r1.width);', '            y = Mathf.mod(y, Tmp.r1.height);', '            x += Tmp.r1.x;', '            y += Tmp.r1.y;', '            if(Tmp.r3.setCentered(x, y, size).overlaps(Tmp.r2)){', '                Draw.alpha(alpha * opacity);', '                Draw.rect(region, x, y, size, size, rotation);']
JAVA_METHOD = 'Weather.drawParticles(TextureRegion,Color,float,float,float,float,float,float,float,float,float,float,float,float,float,boolean)'
JAVA_CLASS = 'mindustry.type.Weather'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Weather.drawParticles(TextureRegion,Color,float,float,float,float,float,float,float,float,float,float,float,float,float,boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2959 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor pure-draw frame (precedent N2923/N2924): ops descriptors with real arc Rand/Rect/Mathf/Draw math in GD; owned generic lines not re-claimed: for-loop line (owner N2791), Draw.reset line (owner N2923), closing brace lines (owner N2497).', 'Semantics: seed 0 first; total saturating Java int cast, density 0 gives Integer.MAX_VALUE; color before loop, total<=0 still seeds/colors/resets; rotation rand only when randomParticleRotation; sin on unmodded y; mod wraps into r1; alpha/rect only on r3 overlaps r2; rect throw skips reset; region null explodes only at first overlapping rect; color null after total; camera null at position read after seed.', 'Deviation: descriptor particle list capped at 10000 entries; total above the cap sets loop_truncated and skips the final reset op instead of iterating the full Java total (density 0 saturates to 2147483647). Totals at or below the cap are exact.', 'MIRROR: java_source contains /type/, single-owner bundle; register rebuilds type_slices and type_api_contracts shards (slices before contracts) and the mirror key is verified at JSON level.', 'FREE-check at HEAD cec5e131b: java_method exact/prefix/bare 0-hit for Weather.drawParticles/drawParticles; 30 characteristic body literals 0-hit in exact_exprs (for-loop owner N2791, Draw.reset owner N2923, closing braces owner N2497 deferred); registry stem and GD symbol 0-hit; planned files absent; N2959 free in ledger/GOAL/registry/git log, ledger 2422 / registry 26488 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'region_null': a('bool', '                Draw.rect(region, x, y, size, size, rotation);', 'True when region is null; explodes only at the first overlapping rect.'),
        'color_null': a('bool', '        Draw.color(color, opacity);', 'True when color is null; explodes at Draw.color after total.'),
        'color': a('Color', '        Draw.color(color, opacity);', 'Particle color rgb packed to bytes; alpha from opacity.'),
        'size_min': a('float', '            float size = rand.random(sizeMin, sizeMax);', 'Particle size rand lower bound.'),
        'size_max': a('float', '        Tmp.r1.grow(sizeMax * 1.5f);', 'Particle size rand upper bound; also r1 grow sizeMax*1.5.'),
        'density': a('float', '        int total = (int)(Tmp.r1.area() / density * intensity);', 'Total divisor; zero saturates the Java int cast.'),
        'intensity': a('float', '        int total = (int)(Tmp.r1.area() / density * intensity);', 'Total multiplier.'),
        'opacity': a('float', '        Draw.color(color, opacity);', 'Draw.color alpha clamped to a byte; per-particle alpha multiplier.'),
        'windx': a('float', '            float x = (rand.random(0f, boundMax) + Time.time * windx * scl2);', 'Wind x drift times time and scl2.'),
        'windy': a('float', '            float y = (rand.random(0f, boundMax) + Time.time * windy * scl);', 'Wind y drift times time and scl.'),
        'min_alpha': a('float', '            float alpha = rand.random(minAlpha, maxAlpha);', 'Particle alpha rand lower bound.'),
        'max_alpha': a('float', '            float alpha = rand.random(minAlpha, maxAlpha);', 'Particle alpha rand upper bound.'),
        'sin_scl_min': a('float', '            x += Mathf.sin(y, rand.random(sinSclMin, sinSclMax), rand.random(sinMagMin, sinMagMax));', 'Sin scale rand lower bound, drawn after rotation leg.'),
        'sin_scl_max': a('float', '            x += Mathf.sin(y, rand.random(sinSclMin, sinSclMax), rand.random(sinMagMin, sinMagMax));', 'Sin scale rand upper bound.'),
        'sin_mag_min': a('float', '            x += Mathf.sin(y, rand.random(sinSclMin, sinSclMax), rand.random(sinMagMin, sinMagMax));', 'Sin magnitude rand lower bound.'),
        'sin_mag_max': a('float', '            x += Mathf.sin(y, rand.random(sinSclMin, sinSclMax), rand.random(sinMagMin, sinMagMax));', 'Sin magnitude rand upper bound.'),
        'random_particle_rotation': a('bool', '            float rotation = randomParticleRotation ? rand.random(0f, 360f) : 0f;', 'True draws rotation rand; false keeps 0 and draws nothing.'),
        'time': a('float', '            float x = (rand.random(0f, boundMax) + Time.time * windx * scl2);', 'Time.time drift base.'),
        'camera_null': a('bool', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'True when Core.camera is null; explodes at position read after seed.'),
        'camera_x': a('float', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'Camera position x centering r1 and bounds r2.'),
        'camera_y': a('float', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'Camera position y.'),
        'camera_width': a('float', '        Core.camera.bounds(Tmp.r2);', 'Camera width for bounds r2.'),
        'camera_height': a('float', '        Core.camera.bounds(Tmp.r2);', 'Camera height for bounds r2.'),
        'graphics_width': a('int', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'Core.graphics width divided by minScale.'),
        'graphics_height': a('int', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'Core.graphics height divided by minScale.'),
        'min_scale': a('float', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'renderer.minScale() callee result; zero gives Inf view size.'),
        'rect_throws': a('bool', '                Draw.rect(region, x, y, size, size, rotation);', 'True when Draw.rect throws; reset skipped.'),
        'prior_r1': a('Array', '        Tmp.r1.setCentered(Core.camera.position.x, Core.camera.position.y, Core.graphics.getWidth() / renderer.minScale(), Core.graphics.getHeight() / renderer.minScale());', 'Prior Tmp.r1 kept on camera explosion.'),
        'prior_r2': a('Array', '        Core.camera.bounds(Tmp.r2);', 'Prior Tmp.r2 kept on camera explosion.'),
    }
    method_outputs = {
        'ops': a('Array', '        Draw.reset();', 'color, alpha/rect pairs, reset ops in Java order.'),
        'particles': a('Array', '            float scl = rand.random(0.5f, 1f);', 'Per-particle scl/scl2/size/x/y/alpha/rotation/overlaps descriptors, capped at 10000.'),
        'total': a('Variant', '        int total = (int)(Tmp.r1.area() / density * intensity);', 'Java int cast of area/density*intensity, saturating; null before bounds.'),
        'r1': a('Array', '        Tmp.r1.grow(sizeMax * 1.5f);', 'Tmp.r1 centered view rect grown by sizeMax*1.5.'),
        'r2': a('Array', '        Core.camera.bounds(Tmp.r2);', 'Tmp.r2 camera bounds rect.'),
        'drawn_count': a('int', '                Draw.rect(region, x, y, size, size, rotation);', 'Successful rect count.'),
        'rand_draws': a('int', '        rand.setSeed(0);', 'Rand draws consumed: 8 per particle, 9 with rotation.'),
        'loop_truncated': a('bool', '        for(int i = 0; i < total; i++){', 'True when total exceeds the 10000 descriptor cap.'),
        'seed_applied': a('bool', '        rand.setSeed(0);', 'rand.setSeed(0) runs first, even on camera explosion.'),
        'thrown_error': a('Variant', '    public static void drawParticles(TextureRegion region, Color color,', 'NullPointerException/RuntimeException or null.'),
        'thrown_stage': a('Variant', '    public static void drawParticles(TextureRegion region, Color color,', 'camera_position/draw_color/rect or null.'),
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
        ('N2959', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2959', {})
    source_symbols.upsert_source_slice(GODOT, 'N2959', dict(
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
