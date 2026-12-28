"""Renderer.drawBackground() register (N2949, C8-57 SLOT-X1, canonical-only). Ops-descriptor texture/framebuffer frame per the pure-draw precedent of MirrorFilter.draw N2923, Planet.drawClouds N2924 and RainWeather N2924, confirmed once at N2949 numbering, no new frame. Three legs run in Java order texture, planet, custom, but an invalid texture file returns early and cuts the planet and custom legs. The texture leg is skipped when no texture is set or a skybox planet background covers it, the planet field short-circuits the skybox read, the extension check is case-insensitive and only read for an existing file, a loaded texture skips resolve, load and finish, and scroll wraps each axis by the Java remainder only for a nonzero amount with the y sign inverted. The planet leg creates the buffer once with resizeCheck short-circuited on creation, params mutate only inside the render leg, a render throw skips end, and the wrap rect flips height. The custom leg short-circuits on a null key, an absent key never runs, and a null registered value throws on run. FREE-check at HEAD aac6fb0a: java_method exact, prefix and bare 0-hit, forty-three characteristic body literals including the declaration 0-hit in exact_exprs and claimed here, the return owned by N2853 and generic closing lines by earlier owners, all deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2949 free in ledger/GOAL/registry/git log, ledger 2412 / registry 25899 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135; the batch mirror runs once at batch end for the type slots."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/Renderer.java'
PROOF = '/root/C08RendererDrawBackgroundProof'
OWNER = 'SourceRendererState.source_renderer_draw_background_state'
PREFIX = 'source_renderer_draw_background_state'
TESTS = ['test_c08_renderer_draw_background_registration', 'test_all_c08_renderer_draw_background_input_evidence_is_exact', 'test_renderer_draw_background_state', 'test_reference_graph_and_actual_c08_renderer_draw_background']
SLICE_SOURCES = ['core/src/mindustry/core/Renderer.java']
EXACT_EXPRS = ['    protected void drawBackground(){', '        if(state.rules.backgroundTexture != null && (state.rules.planetBackground == null || !state.rules.planetBackground.drawSkybox)){', '            if(!assets.isLoaded(state.rules.backgroundTexture, Texture.class)){', '                var file = assets.getFileHandleResolver().resolve(state.rules.backgroundTexture);', '                if(!file.exists() || !file.extEquals("png")){', '                var desc = assets.load(state.rules.backgroundTexture, Texture.class, new TextureParameter(){{', '                    wrapU = wrapV = TextureWrap.mirroredRepeat;', '                    magFilter = minFilter = TextureFilter.linear;', '                }});', '                assets.finishLoadingAsset(desc);', '            Texture tex = assets.get(state.rules.backgroundTexture, Texture.class);', '            Tmp.tr1.set(tex);', '            Tmp.tr1.u = 0f;', '            Tmp.tr1.v = 0f;', '            float ratio = camera.width / camera.height;', '            float size = state.rules.backgroundScl;', '            Tmp.tr1.u2 = size;', '            Tmp.tr1.v2 = size / ratio;', '            float sx = 0f, sy = 0f;', '            if(!Mathf.zero(state.rules.backgroundSpeed)){', '                sx = (camera.position.x) / state.rules.backgroundSpeed;', '                sy = (camera.position.y) / state.rules.backgroundSpeed;', '            Tmp.tr1.scroll(sx + state.rules.backgroundOffsetX, -sy + state.rules.backgroundOffsetY);', '            Draw.rect(Tmp.tr1, camera.position.x, camera.position.y, camera.width, camera.height);', '        if(state.rules.planetBackground != null){', '            int size = Math.max(graphics.getWidth(), graphics.getHeight());', '            boolean resized = false;', '            if(backgroundBuffer == null){', '                resized = true;', '                backgroundBuffer = new FrameBuffer(size, size);', '            if(resized || backgroundBuffer.resizeCheck(size, size)){', '                backgroundBuffer.begin(Color.clear);', '                var params = state.rules.planetBackground;', '                params.viewW = size;', '                params.viewH = size;', '                params.alwaysDrawAtmosphere = true;', '                params.drawUi = false;', '                planets.render(params);', '                backgroundBuffer.end();', '            float drawSize = Math.max(camera.width, camera.height);', '            Draw.rect(Draw.wrap(backgroundBuffer.getTexture()), camera.position.x, camera.position.y, drawSize, -drawSize);', '        if(state.rules.customBackgroundCallback != null && customBackgrounds.containsKey(state.rules.customBackgroundCallback)){', '            customBackgrounds.get(state.rules.customBackgroundCallback).run();']
JAVA_METHOD = 'Renderer.drawBackground()'
JAVA_CLASS = 'mindustry.core.Renderer'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Renderer.drawBackground() Windows Godot proof -- debt in GOAL.md section 5: the N2949 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor texture/framebuffer frame per the pure-draw precedent of MirrorFilter.draw N2923, Planet.drawClouds N2924 and RainWeather N2924, confirmed once at N2949 numbering, no new frame. This slice claims the forty-three characteristic body literals including the declaration; the return is owned by N2853 and generic closing lines by earlier owners, all deferred without re-claim. The function sits between toggleBloom (291) and scaleCamera (508) by Java order.', 'Java and arc callee facts pinned: Mathf.zero is absolute value at most 0.000001f, TextureRegion.set(texture) resets uv to the full texture and width and height to the absolute texture size, scroll preserves region size and wraps the start by the Java remainder with the dividend sign only when the amount is nonzero, Fi.extEquals compares the extension case-insensitively, FrameBuffer.resizeCheck resizes first and reports whether the size changed, Draw.wrap reuses Tmp.tr2, and ObjectMap.containsKey and get read the key hash code so the null callback guard is load-bearing. Rules defaults are backgroundSpeed 27000, backgroundScl 1 and offsets 0.1.', 'FREE-check at HEAD aac6fb0a: java_method exact, prefix and bare 0-hit, forty-three characteristic body literals 0-hit in exact_exprs, shared lines deferred to N2853 and generic owners without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2949 free in ledger/GOAL/registry/git log, ledger 2412 / registry 25899 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)


    method_inputs = {
        'background_texture': a('Variant', '        if(state.rules.backgroundTexture != null && (state.rules.planetBackground == null || !state.rules.planetBackground.drawSkybox)){', 'Background texture path, else null.'),
        'planet_background_present': a('bool', '        if(state.rules.planetBackground != null){', 'Whether planet background params are set.'),
        'draw_skybox': a('bool', '        if(state.rules.backgroundTexture != null && (state.rules.planetBackground == null || !state.rules.planetBackground.drawSkybox)){', 'Whether the planet background draws a skybox.'),
        'assets_loaded': a('bool', '            if(!assets.isLoaded(state.rules.backgroundTexture, Texture.class)){', 'Whether the texture asset is already loaded.'),
        'is_loaded_throws': a('bool', '            if(!assets.isLoaded(state.rules.backgroundTexture, Texture.class)){', 'Whether the loaded check throws.'),
        'resolve_throws': a('bool', '                var file = assets.getFileHandleResolver().resolve(state.rules.backgroundTexture);', 'Whether resolving the file throws.'),
        'file_exists': a('bool', '                if(!file.exists() || !file.extEquals("png")){', 'Whether the resolved file exists.'),
        'file_exists_throws': a('bool', '                if(!file.exists() || !file.extEquals("png")){', 'Whether the existence check throws.'),
        'file_ext': a('String', '                if(!file.exists() || !file.extEquals("png")){', 'Resolved file extension without the dot.'),
        'file_ext_throws': a('bool', '                if(!file.exists() || !file.extEquals("png")){', 'Whether the extension check throws.'),
        'assets_load_throws': a('bool', '                var desc = assets.load(state.rules.backgroundTexture, Texture.class, new TextureParameter(){{', 'Whether queueing the texture load throws.'),
        'finish_loading_throws': a('bool', '                assets.finishLoadingAsset(desc);', 'Whether finishing the load throws.'),
        'assets_get_throws': a('bool', '            Texture tex = assets.get(state.rules.backgroundTexture, Texture.class);', 'Whether fetching the texture throws.'),
        'texture_present': a('bool', '            Tmp.tr1.set(tex);', 'Whether the fetched texture is non-null.'),
        'texture_width': a('int', '            Tmp.tr1.set(tex);', 'Fetched texture width.'),
        'texture_height': a('int', '            Tmp.tr1.set(tex);', 'Fetched texture height.'),
        'prior_tr1': a('Dictionary', '            Tmp.tr1.set(tex);', 'Shared texture region before the frame.'),
        'camera_width': a('float', '            float ratio = camera.width / camera.height;', 'Camera width.'),
        'camera_height': a('float', '            float ratio = camera.width / camera.height;', 'Camera height.'),
        'camera_position_x': a('float', '                sx = (camera.position.x) / state.rules.backgroundSpeed;', 'Camera x position.'),
        'camera_position_y': a('float', '                sy = (camera.position.y) / state.rules.backgroundSpeed;', 'Camera y position.'),
        'background_scl': a('float', '            float size = state.rules.backgroundScl;', 'Background texture scale.'),
        'background_speed': a('float', '            if(!Mathf.zero(state.rules.backgroundSpeed)){', 'Background scroll speed divisor.'),
        'background_offset_x': a('float', '            Tmp.tr1.scroll(sx + state.rules.backgroundOffsetX, -sy + state.rules.backgroundOffsetY);', 'Background x offset.'),
        'background_offset_y': a('float', '            Tmp.tr1.scroll(sx + state.rules.backgroundOffsetX, -sy + state.rules.backgroundOffsetY);', 'Background y offset.'),
        'rect_texture_throws': a('bool', '            Draw.rect(Tmp.tr1, camera.position.x, camera.position.y, camera.width, camera.height);', 'Whether drawing the texture rect throws.'),
        'graphics_width': a('int', '            int size = Math.max(graphics.getWidth(), graphics.getHeight());', 'Graphics width in pixels.'),
        'graphics_height': a('int', '            int size = Math.max(graphics.getWidth(), graphics.getHeight());', 'Graphics height in pixels.'),
        'background_buffer_present': a('bool', '            if(backgroundBuffer == null){', 'Whether the background buffer exists.'),
        'prior_buffer_width': a('int', '            if(resized || backgroundBuffer.resizeCheck(size, size)){', 'Background buffer width before the frame.'),
        'prior_buffer_height': a('int', '            if(resized || backgroundBuffer.resizeCheck(size, size)){', 'Background buffer height before the frame.'),
        'frame_buffer_throws': a('bool', '                backgroundBuffer = new FrameBuffer(size, size);', 'Whether creating the frame buffer throws.'),
        'resize_check_throws': a('bool', '            if(resized || backgroundBuffer.resizeCheck(size, size)){', 'Whether the resize check throws.'),
        'buffer_begin_throws': a('bool', '                backgroundBuffer.begin(Color.clear);', 'Whether beginning the buffer throws.'),
        'prior_params': a('Dictionary', '                var params = state.rules.planetBackground;', 'Planet params before the frame.'),
        'planets_render_throws': a('bool', '                planets.render(params);', 'Whether rendering the planet throws.'),
        'buffer_end_throws': a('bool', '                backgroundBuffer.end();', 'Whether ending the buffer throws.'),
        'buffer_texture_present': a('bool', '            Draw.rect(Draw.wrap(backgroundBuffer.getTexture()), camera.position.x, camera.position.y, drawSize, -drawSize);', 'Whether the buffer texture is non-null.'),
        'rect_planet_throws': a('bool', '            Draw.rect(Draw.wrap(backgroundBuffer.getTexture()), camera.position.x, camera.position.y, drawSize, -drawSize);', 'Whether drawing the planet rect throws.'),
        'custom_background_callback': a('Variant', '        if(state.rules.customBackgroundCallback != null && customBackgrounds.containsKey(state.rules.customBackgroundCallback)){', 'Custom background key, else null.'),
        'custom_backgrounds': a('Dictionary', '            customBackgrounds.get(state.rules.customBackgroundCallback).run();', 'Registered custom backgrounds by key.'),
        'custom_run_throws': a('bool', '            customBackgrounds.get(state.rules.customBackgroundCallback).run();', 'Whether the custom background throws.'),
    }
    method_outputs = {
        'ops': a('Array', '    protected void drawBackground(){', 'Ordered descriptor ops for the frame.'),
        'returned_early': a('bool', '                if(!file.exists() || !file.extEquals("png")){', 'True when the invalid file returns early.'),
        'tr1': a('Dictionary', '            Tmp.tr1.scroll(sx + state.rules.backgroundOffsetX, -sy + state.rules.backgroundOffsetY);', 'Shared texture region after the frame.'),
        'ratio': a('Variant', '            float ratio = camera.width / camera.height;', 'Camera aspect ratio, else null.'),
        'scroll_x': a('Variant', '            Tmp.tr1.scroll(sx + state.rules.backgroundOffsetX, -sy + state.rules.backgroundOffsetY);', 'Horizontal scroll amount, else null.'),
        'scroll_y': a('Variant', '            Tmp.tr1.scroll(sx + state.rules.backgroundOffsetX, -sy + state.rules.backgroundOffsetY);', 'Vertical scroll amount, else null.'),
        'background_buffer_present': a('bool', '                backgroundBuffer = new FrameBuffer(size, size);', 'Whether the background buffer exists after.'),
        'background_buffer_width': a('int', '            if(resized || backgroundBuffer.resizeCheck(size, size)){', 'Background buffer width after.'),
        'background_buffer_height': a('int', '            if(resized || backgroundBuffer.resizeCheck(size, size)){', 'Background buffer height after.'),
        'params': a('Dictionary', '                params.drawUi = false;', 'Planet params after the frame.'),
        'draw_size': a('Variant', '            float drawSize = Math.max(camera.width, camera.height);', 'Planet rect draw size, else null.'),
        'custom_ran': a('bool', '            customBackgrounds.get(state.rules.customBackgroundCallback).run();', 'True once the custom background ran.'),
        'thrown_stage': a('Variant', '    protected void drawBackground(){', 'Propagating throw stage, else null.'),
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
        ('N2949', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2949', {})
    source_symbols.upsert_source_slice(GODOT, 'N2949', dict(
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
