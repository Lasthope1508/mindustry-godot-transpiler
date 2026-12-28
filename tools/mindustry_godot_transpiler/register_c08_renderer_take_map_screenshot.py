"""Renderer.takeMapScreenshot() register (N2946, C8-56 SLOT-C4, canonical-only). Descriptor file/thread frame (main-thread confirmed precedent, submit and post are ops the proof never really runs): the memory guard with the parked showInfo callee as a descriptor op, lod disable, frame buffer construction, weather and UI flags, camera resize and centering, buffer begin, the unported draw callee as an op, flush, pixel read, buffer end, restore, dispose and executor submit are descriptor ops in exact Java order. Memory is w*h*4/1024/1024 in wrapping int arithmetic with truncating division, the guard threshold 65 on mobile and 120 otherwise, and the guard leg sits before the try so a showInfo throw propagates with lod untouched. Inside the try a throw at frame buffer construction keeps weather, UI and camera untouched, while a throw at begin, draw, flush, pixels or end leaves weather off, UI disabled and the camera resized and centered because restore never runs; dispose and submit throws keep the restored state. Any try throw is caught, logged, then shown through the ported showException callee, and the finally leg always resets lod disable, including when log or showException themselves throw. The submitted lambda forces every fourth byte to 255, throwing partway on a non-multiple-of-four pixel array, then builds the pixmap, copies, writes screenshot-<millis>.png, disposes and posts the fade lambda with the parked delegate as a descriptor op; lambda throws stay in the executor and never reach the outer catch. The function sits after showLaunch (564) by Java order, last Renderer method before the inner class. FREE-check at HEAD 7255fe96: java_method exact, prefix and bare 0-hit, thirty-two characteristic body literals 0-hit in exact_exprs and claimed here, the return literal owned by N2858, buffer begin, flush and end by N2828, submit by N2766, catch and log by earlier owners, finally by N2778, and generic closing lines owned earlier, all deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2946 free in ledger/GOAL/registry/git log, ledger 2409 / registry 25702 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/Renderer.java'
PROOF = '/root/C08RendererTakeMapScreenshotProof'
OWNER = 'SourceRendererState.source_renderer_take_map_screenshot_state'
PREFIX = 'source_renderer_take_map_screenshot_state'
TESTS = ['test_c08_renderer_take_map_screenshot_registration', 'test_all_c08_renderer_take_map_screenshot_input_evidence_is_exact', 'test_renderer_take_map_screenshot_state', 'test_reference_graph_and_actual_c08_renderer_take_map_screenshot']
SLICE_SOURCES = ['core/src/mindustry/core/Renderer.java']
EXACT_EXPRS = ['    public void takeMapScreenshot(){', '        int w = world.width() * tilesize, h = world.height() * tilesize;', '        int memory = w * h * 4 / 1024 / 1024;', '        if(Vars.checkScreenshotMemory && memory >= (mobile ? 65 : 120)){', '            ui.showInfo("@screenshot.invalid");', '            Lod.disable = true;', '            FrameBuffer buffer = new FrameBuffer(w, h);', '            drawWeather = false;', '            float vpW = camera.width, vpH = camera.height, px = camera.position.x, py = camera.position.y;', '            disableUI = true;', '            camera.width = w;', '            camera.height = h;', '            camera.position.x = w / 2f + tilesize / 2f;', '            camera.position.y = h / 2f + tilesize / 2f;', '            draw();', '            byte[] lines = ScreenUtils.getFrameBufferPixels(0, 0, w, h, true);', '            disableUI = false;', '            camera.width = vpW;', '            camera.height = vpH;', '            camera.position.set(px, py);', '            drawWeather = true;', '            buffer.dispose();', '                for(int i = 0; i < lines.length; i += 4){', '                    lines[i + 3] = (byte)255;', '                Pixmap fullPixmap = new Pixmap(w, h);', '                Buffers.copy(lines, 0, fullPixmap.pixels, lines.length);', '                Fi file = screenshotDirectory.child("screenshot-" + Time.millis() + ".png");', '                PixmapIO.writePng(file, fullPixmap);', '                fullPixmap.dispose();', '                app.post(() -> ui.showInfoFade(bundle.format("screenshot", file.toString())));', '            Vars.ui.showException("@screenshot.error", e);', '            Lod.disable = false;']
JAVA_METHOD = 'Renderer.takeMapScreenshot()'
JAVA_CLASS = 'mindustry.core.Renderer'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Renderer.takeMapScreenshot() Windows Godot proof -- debt in GOAL.md section 5: the N2946 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor file/thread frame (main-thread confirmed precedent): guard, capture, restore, dispose, submit and post are descriptor ops; invoke_submit and invoke_post fire only the lambdas this run submitted and posted. The parked showInfo and showInfoFade delegate callees and the unported draw callee are descriptor ops only, their bodies are not ported here. This slice claims the thirty-two characteristic body literals; the return literal is owned by N2858, buffer begin, flush and end by N2828, submit by N2766, catch and log by earlier owners, finally by N2778, and generic closing lines by earlier owners, all deferred without re-claim. The function sits after showLaunch (564) by Java order.', 'Java callee facts pinned: tilesize is the final 8 and checkScreenshotMemory defaults true in Vars, screenshotDirectory is the screenshots child of the data directory, mainExecutor is Core.executor, and Lod.disable defaults false. Int arithmetic wraps and division truncates toward zero, so negative or huge worlds flow into the frame buffer and memory without a guard. The alpha loop indexes i+3 stepping by four, so a pixel array whose length is not a multiple of four throws after the complete pixels are forced. Bundle format substitutes the file string into the screenshot key text.', 'FREE-check at HEAD 7255fe96: java_method exact, prefix and bare 0-hit, thirty-two characteristic body literals 0-hit in exact_exprs, shared lines deferred to N2858, N2828, N2766, N2778 and generic owners without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2946 free in ledger/GOAL/registry/git log, ledger 2409 / registry 25702 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)


    method_inputs = {
        'world_width': a('int', '        int w = world.width() * tilesize, h = world.height() * tilesize;', 'World width in tiles.'),
        'world_height': a('int', '        int w = world.width() * tilesize, h = world.height() * tilesize;', 'World height in tiles.'),
        'tilesize': a('int', '        int w = world.width() * tilesize, h = world.height() * tilesize;', 'Tile size in pixels, final 8 upstream.'),
        'check_screenshot_memory': a('bool', '        if(Vars.checkScreenshotMemory && memory >= (mobile ? 65 : 120)){', 'Whether the memory guard is armed.'),
        'mobile': a('bool', '        if(Vars.checkScreenshotMemory && memory >= (mobile ? 65 : 120)){', 'Mobile threshold 65 instead of 120.'),
        'show_info_throws': a('bool', '            ui.showInfo("@screenshot.invalid");', 'Whether the parked guard info callee throws.'),
        'prior_lod_disable': a('bool', '            Lod.disable = true;', 'Lod disable flag before the try.'),
        'prior_draw_weather': a('bool', '            drawWeather = false;', 'Weather flag before capture.'),
        'prior_disable_ui': a('bool', '            disableUI = true;', 'UI disable flag before capture.'),
        'camera_width': a('float', '            float vpW = camera.width, vpH = camera.height, px = camera.position.x, py = camera.position.y;', 'Camera width saved and restored.'),
        'camera_height': a('float', '            float vpW = camera.width, vpH = camera.height, px = camera.position.x, py = camera.position.y;', 'Camera height saved and restored.'),
        'camera_position_x': a('float', '            float vpW = camera.width, vpH = camera.height, px = camera.position.x, py = camera.position.y;', 'Camera x saved and restored.'),
        'camera_position_y': a('float', '            float vpW = camera.width, vpH = camera.height, px = camera.position.x, py = camera.position.y;', 'Camera y saved and restored.'),
        'frame_buffer_throws': a('bool', '            FrameBuffer buffer = new FrameBuffer(w, h);', 'Whether frame buffer construction throws.'),
        'buffer_begin_throws': a('bool', '            FrameBuffer buffer = new FrameBuffer(w, h);', 'Whether buffer begin throws.'),
        'draw_throws': a('bool', '            draw();', 'Whether the unported draw callee throws.'),
        'draw_flush_throws': a('bool', '            draw();', 'Whether flush throws.'),
        'pixels_throws': a('bool', '            byte[] lines = ScreenUtils.getFrameBufferPixels(0, 0, w, h, true);', 'Whether reading frame buffer pixels throws.'),
        'lines': a('PackedByteArray', '            byte[] lines = ScreenUtils.getFrameBufferPixels(0, 0, w, h, true);', 'Pixel bytes the read returns.'),
        'buffer_end_throws': a('bool', '            byte[] lines = ScreenUtils.getFrameBufferPixels(0, 0, w, h, true);', 'Whether buffer end throws.'),
        'buffer_dispose_throws': a('bool', '            buffer.dispose();', 'Whether buffer dispose throws.'),
        'submit_throws': a('bool', '            buffer.dispose();', 'Whether executor submit throws.'),
        'invoke_submit': a('bool', '            buffer.dispose();', 'Whether the submitted lambda runs afterwards.'),
        'pixmap_throws': a('bool', '                Pixmap fullPixmap = new Pixmap(w, h);', 'Whether pixmap construction throws.'),
        'buffers_copy_throws': a('bool', '                Buffers.copy(lines, 0, fullPixmap.pixels, lines.length);', 'Whether the pixel copy throws.'),
        'screenshot_directory': a('String', '                Fi file = screenshotDirectory.child("screenshot-" + Time.millis() + ".png");', 'Screenshot directory path prefix.'),
        'time_millis': a('int', '                Fi file = screenshotDirectory.child("screenshot-" + Time.millis() + ".png");', 'Millis stamp for the file name.'),
        'write_png_throws': a('bool', '                PixmapIO.writePng(file, fullPixmap);', 'Whether writing the png throws.'),
        'pixmap_dispose_throws': a('bool', '                fullPixmap.dispose();', 'Whether pixmap dispose throws.'),
        'post_throws': a('bool', '                app.post(() -> ui.showInfoFade(bundle.format("screenshot", file.toString())));', 'Whether posting the fade lambda throws.'),
        'invoke_post': a('bool', '                app.post(() -> ui.showInfoFade(bundle.format("screenshot", file.toString())));', 'Whether the posted lambda runs afterwards.'),
        'bundle_screenshot_format': a('String', '                app.post(() -> ui.showInfoFade(bundle.format("screenshot", file.toString())));', 'Bundle screenshot format with one placeholder.'),
        'show_info_fade_throws': a('bool', '                app.post(() -> ui.showInfoFade(bundle.format("screenshot", file.toString())));', 'Whether the parked fade delegate throws.'),
        'log_err_throws': a('bool', '            Vars.ui.showException("@screenshot.error", e);', 'Whether logging the caught error throws.'),
        'show_exception_throws': a('bool', '            Vars.ui.showException("@screenshot.error", e);', 'Whether showing the caught error throws.'),
    }
    method_outputs = {
        'ops': a('Array', '    public void takeMapScreenshot(){', 'Ordered descriptor ops from guard through submit.'),
        'w': a('int', '        int w = world.width() * tilesize, h = world.height() * tilesize;', 'Pixel width.'),
        'h': a('int', '        int w = world.width() * tilesize, h = world.height() * tilesize;', 'Pixel height.'),
        'memory': a('int', '        int memory = w * h * 4 / 1024 / 1024;', 'Estimated megabytes, wrapping int math.'),
        'returned_early': a('bool', '            ui.showInfo("@screenshot.invalid");', 'True when the guard returned.'),
        'lod_disable': a('bool', '            Lod.disable = false;', 'Lod disable flag after the finally leg.'),
        'draw_weather': a('bool', '            drawWeather = true;', 'Weather flag after capture.'),
        'disable_ui': a('bool', '            disableUI = false;', 'UI disable flag after capture.'),
        'camera_width': a('float', '            camera.width = vpW;', 'Camera width after capture.'),
        'camera_height': a('float', '            camera.height = vpH;', 'Camera height after capture.'),
        'camera_position_x': a('float', '            camera.position.set(px, py);', 'Camera x after capture.'),
        'camera_position_y': a('float', '            camera.position.set(px, py);', 'Camera y after capture.'),
        'buffer_disposed': a('bool', '            buffer.dispose();', 'True once the buffer disposed.'),
        'submitted': a('bool', '            buffer.dispose();', 'True once the lambda submitted.'),
        'lambda_result': a('Variant', '                for(int i = 0; i < lines.length; i += 4){', 'Submitted lambda outcome when run, else null.'),
        'post_result': a('Variant', '                app.post(() -> ui.showInfoFade(bundle.format("screenshot", file.toString())));', 'Posted lambda outcome when run, else null.'),
        'caught_stage': a('Variant', '            Vars.ui.showException("@screenshot.error", e);', 'Stage the catch handled, else null.'),
        'thrown_error': a('Variant', '    public void takeMapScreenshot(){', 'Propagating throw name, else null.'),
        'thrown_stage': a('Variant', '    public void takeMapScreenshot(){', 'Propagating throw stage, else null.'),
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
        ('N2946', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2946', {})
    source_symbols.upsert_source_slice(GODOT, 'N2946', dict(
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
