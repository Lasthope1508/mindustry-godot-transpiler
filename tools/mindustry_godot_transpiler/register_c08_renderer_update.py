"""Renderer.update() register (N2948, C8-57 SLOT-C1, canonical-only). Pure-draw cluster frame confirmed once by the main thread at numbering per the ops-descriptor precedent of MirrorFilter.draw N2923, Planet.drawClouds N2924 and RainWeather N2924, no new frame: settings, camera and event work are descriptor ops in exact Java order and the unported draw callee is an op only. PerfCounter.render begins first and ends last with no try-finally, so any throw between leaves the counter unended. The destination scale rounds baseTarget toward zero in half steps, then clamps through the ported minScale and maxScale callees read with the prior in-game zoom fields before the fourteen settings reads overwrite them, camerascale eases with lerpDelta and snaps within 0.001. A null launch animator zeroes landTime before the branch so the weather leg runs and endLaunch is skipped, a present animator at or below zero still ends including the frame the timer runs out, and paused skips updateLaunch and the timer while weather zeroes and zoomLaunch overwrites the eased scale. Menu zeroes landTime again and clears black without minimap, shake or draw; game updates the minimap, adds the random shake offset, draws pixelated or plain, then subtracts the offset, so a draw throw leaves the camera offset. The GL probe runs only under the 100 error cap on every tenth frame id, maps the five named codes and the unknown default, logs, then increments, so a log throw keeps the count. FREE-check at HEAD cabba19f: java_method exact, prefix and bare 0-hit apart from the distinct updateAllDarkness, sixty-four characteristic body literals 0-hit in exact_exprs and claimed here, the declaration owned by N2693, N2810, N2811 and N2815, draw by N566 and N621, and generic closing and else lines by earlier owners, all deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2948 free in ledger/GOAL/registry/git log, ledger 2411 / registry 25831 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135; the batch mirror runs once at batch end for the type slots."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/Renderer.java'
PROOF = '/root/C08RendererUpdateProof'
OWNER = 'SourceRendererState.source_renderer_update_state'
PREFIX = 'source_renderer_update_state'
TESTS = ['test_c08_renderer_update_registration', 'test_all_c08_renderer_update_input_evidence_is_exact', 'test_renderer_update_state', 'test_reference_graph_and_actual_c08_renderer_update']
SLICE_SOURCES = ['core/src/mindustry/core/Renderer.java']
EXACT_EXPRS = ['        PerfCounter.render.begin();', '        Color.white.set(1f, 1f, 1f, 1f);', '        float baseTarget = targetscale;', '        if(control.input.logicCutscene){', '            baseTarget = Mathf.lerp(minZoom, maxZoom, control.input.logicCutsceneZoom);', '        float dest = Mathf.clamp(Mathf.round(baseTarget, 0.5f), minScale(), maxScale());', '        camerascale = Mathf.lerpDelta(camerascale, dest, 0.1f);', '        if(Mathf.equal(camerascale, dest, 0.001f)) camerascale = dest;', '        unitLaserOpacity = settings.getInt("unitlaseropacity") / 100f;', '        laserOpacity = settings.getInt("lasersopacity") / 100f;', '        bridgeOpacity = settings.getInt("bridgeopacity") / 100f;', '        animateShields = settings.getBool("animatedshields");', '        animateWater = settings.getBool("animatedwater");', '        drawStatus = settings.getBool("blockstatus");', '        enableEffects = settings.getBool("effects");', '        drawDisplays = !settings.getBool("hidedisplays");', '        maxZoomInGame = settings.getFloat("maxzoomingamemultiplier", 1) * maxZoom;', '        minZoomInGame = minZoom / settings.getFloat("minzoomingamemultiplier", 1);', '        drawLight = settings.getBool("drawlight", true);', '        showPings = settings.getBool("showpings", true);', '        showOtherBuildPlans = settings.getBool("showotherbuildplans", true);', '        pixelate = settings.getBool("pixelate");', '        if(launchAnimator == null) landTime = 0f;', '        if(landTime > 0){', '            if(!state.isPaused()) launchAnimator.updateLaunch();', '            weatherAlpha = 0f;', '            camerascale = launchAnimator.zoomLaunch();', '            if(!state.isPaused()) landTime -= Time.delta;', '            weatherAlpha = Mathf.lerpDelta(weatherAlpha, 1f, 0.08f);', '        if(launchAnimator != null && landTime <= 0f){', '            launchAnimator.endLaunch();', '            launchAnimator = null;', '        camera.width = graphics.getWidth() / camerascale;', '        camera.height = graphics.getHeight() / camerascale;', '        Lod.update();', '        if(state.isMenu()){', '            landTime = 0f;', '            graphics.clear(Color.black);', '            minimap.update();', '            if(shakeTime > 0){', '                float intensity = shakeIntensity * (settings.getInt("screenshake", 4) / 4f) * 0.75f;', '                camShakeOffset.setToRandomDirection().scl(Mathf.random(intensity));', '                camera.position.add(camShakeOffset);', '                shakeIntensity -= shakeReduction * Time.delta;', '                shakeTime -= Time.delta;', '                shakeIntensity = Mathf.clamp(shakeIntensity, 0f, 100f);', '                camShakeOffset.setZero();', '                shakeIntensity = 0f;', '            if(renderer.pixelate){', '                pixelator.drawPixelate();', '            camera.position.sub(camShakeOffset);', '        if(glErrors < maxGlErrors && graphics.getFrameId() % 10 == 0){', '            int error = Gl.getError();', '            if(error != Gl.noError){', '                String message = switch(error){', '                    case Gl.invalidValue -> "invalid value";', '                    case Gl.invalidOperation -> "invalid operation";', '                    case Gl.invalidFramebufferOperation -> "invalid framebuffer operation";', '                    case Gl.invalidEnum -> "invalid enum";', '                    case Gl.outOfMemory -> "out of memory";', '                    default -> "unknown error (" + error + ")";', '                Log.err("[GL] Error: @", message);', '                glErrors ++;', '        PerfCounter.render.end();']
JAVA_METHOD = 'Renderer.update()'
JAVA_CLASS = 'mindustry.core.Renderer'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Renderer.update() Windows Godot proof -- debt in GOAL.md section 5: the N2948 proof runs headless on Linux here and waits for a Windows Godot run.', 'Pure-draw cluster frame confirmed once by the main thread at numbering per the ops-descriptor precedent of MirrorFilter.draw N2923, Planet.drawClouds N2924 and RainWeather N2924, no new frame: settings, camera and event work are descriptor ops and the unported draw callee is an op only, its body is not ported here. This slice claims the sixty-four characteristic body literals; the declaration is owned by N2693, N2810, N2811 and N2815, draw by N566 and N621, and generic closing and else lines by earlier owners, all deferred without re-claim. The function sits between getFluidFrames (144) and updateAllDarkness (251) by Java order.', 'Java and arc callee facts pinned: Mathf.round(value, step) truncates toward zero, Mathf.clamp is max of min with NaN propagation, lerpDelta clamps progress times delta into zero to one, equal uses an inclusive tolerance, settings reads fall back to zero, false or the explicit default when the resolved value is absent, maxGlErrors is the final 100, and the GL codes are invalidEnum 1280, invalidValue 1281, invalidOperation 1282, outOfMemory 1285 and invalidFramebufferOperation 1286. The random direction and magnitude are descriptor inputs because arc draws them from its random source.', 'FREE-check at HEAD cabba19f: java_method exact, prefix and bare 0-hit apart from the distinct updateAllDarkness, sixty-four characteristic body literals 0-hit in exact_exprs, shared lines deferred to N2693, N2810, N2811, N2815, N566, N621 and generic owners without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2948 free in ledger/GOAL/registry/git log, ledger 2411 / registry 25831 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)


    method_inputs = {
        'targetscale': a('float', '        float baseTarget = targetscale;', 'Target camera scale field.'),
        'camerascale': a('float', '        camerascale = Mathf.lerpDelta(camerascale, dest, 0.1f);', 'Current camera scale field.'),
        'logic_cutscene': a('bool', '        if(control.input.logicCutscene){', 'Whether a logic cutscene drives zoom.'),
        'logic_cutscene_zoom': a('float', '            baseTarget = Mathf.lerp(minZoom, maxZoom, control.input.logicCutsceneZoom);', 'Cutscene zoom progress.'),
        'min_zoom': a('float', '            baseTarget = Mathf.lerp(minZoom, maxZoom, control.input.logicCutsceneZoom);', 'Cutscene minimum zoom.'),
        'max_zoom': a('float', '            baseTarget = Mathf.lerp(minZoom, maxZoom, control.input.logicCutsceneZoom);', 'Cutscene maximum zoom.'),
        'min_zoom_in_game': a('float', '        float dest = Mathf.clamp(Mathf.round(baseTarget, 0.5f), minScale(), maxScale());', 'Prior in-game minimum zoom read by minScale.'),
        'max_zoom_in_game': a('float', '        float dest = Mathf.clamp(Mathf.round(baseTarget, 0.5f), minScale(), maxScale());', 'Prior in-game maximum zoom read by maxScale.'),
        'scl': a('float', '        float dest = Mathf.clamp(Mathf.round(baseTarget, 0.5f), minScale(), maxScale());', 'Arc Scl factor for minScale and maxScale.'),
        'debug_scale': a('float', '        float dest = Mathf.clamp(Mathf.round(baseTarget, 0.5f), minScale(), maxScale());', 'Arc Scl debug factor.'),
        'delta': a('float', '            if(!state.isPaused()) landTime -= Time.delta;', 'Frame delta for lerpDelta and timers.'),
        'settings': a('Dictionary', '        unitLaserOpacity = settings.getInt("unitlaseropacity") / 100f;', 'Resolved settings values by key.'),
        'settings_throw_key': a('String', '        unitLaserOpacity = settings.getInt("unitlaseropacity") / 100f;', 'Settings key whose read throws, empty for none.'),
        'prior_fields': a('Dictionary', '        unitLaserOpacity = settings.getInt("unitlaseropacity") / 100f;', 'Static and instance fields before the settings reads.'),
        'launch_animator_present': a('bool', '        if(launchAnimator == null) landTime = 0f;', 'Whether a launch animator is set.'),
        'land_time': a('float', '        if(landTime > 0){', 'Landing timer before the frame.'),
        'weather_alpha': a('float', '            weatherAlpha = 0f;', 'Weather alpha before the frame.'),
        'paused': a('bool', '            if(!state.isPaused()) launchAnimator.updateLaunch();', 'Whether the game is paused.'),
        'zoom_launch': a('float', '            camerascale = launchAnimator.zoomLaunch();', 'Zoom the animator reports.'),
        'update_launch_throws': a('bool', '            if(!state.isPaused()) launchAnimator.updateLaunch();', 'Whether updateLaunch throws.'),
        'zoom_launch_throws': a('bool', '            camerascale = launchAnimator.zoomLaunch();', 'Whether zoomLaunch throws.'),
        'end_launch_throws': a('bool', '            launchAnimator.endLaunch();', 'Whether endLaunch throws.'),
        'graphics_width': a('int', '        camera.width = graphics.getWidth() / camerascale;', 'Graphics width in pixels.'),
        'graphics_height': a('int', '        camera.height = graphics.getHeight() / camerascale;', 'Graphics height in pixels.'),
        'prior_camera_width': a('float', '        camera.width = graphics.getWidth() / camerascale;', 'Camera width before resize.'),
        'prior_camera_height': a('float', '        camera.height = graphics.getHeight() / camerascale;', 'Camera height before resize.'),
        'lod_throws': a('bool', '        Lod.update();', 'Whether Lod update throws.'),
        'is_menu': a('bool', '        if(state.isMenu()){', 'Whether the state is menu.'),
        'clear_throws': a('bool', '            graphics.clear(Color.black);', 'Whether clearing throws.'),
        'minimap_throws': a('bool', '            minimap.update();', 'Whether minimap update throws.'),
        'shake_time': a('float', '            if(shakeTime > 0){', 'Shake duration left.'),
        'shake_intensity': a('float', '                float intensity = shakeIntensity * (settings.getInt("screenshake", 4) / 4f) * 0.75f;', 'Shake intensity before the frame.'),
        'shake_reduction': a('float', '                shakeIntensity -= shakeReduction * Time.delta;', 'Shake intensity reduction rate.'),
        'random_direction_x': a('float', '                camShakeOffset.setToRandomDirection().scl(Mathf.random(intensity));', 'Random unit direction x component.'),
        'random_direction_y': a('float', '                camShakeOffset.setToRandomDirection().scl(Mathf.random(intensity));', 'Random unit direction y component.'),
        'random_intensity': a('float', '                camShakeOffset.setToRandomDirection().scl(Mathf.random(intensity));', 'Random magnitude below the scaled intensity.'),
        'camera_position_x': a('float', '                camera.position.add(camShakeOffset);', 'Camera x before shake.'),
        'camera_position_y': a('float', '                camera.position.add(camShakeOffset);', 'Camera y before shake.'),
        'cam_shake_offset_x': a('float', '                camShakeOffset.setZero();', 'Shake offset x before the frame.'),
        'cam_shake_offset_y': a('float', '                camShakeOffset.setZero();', 'Shake offset y before the frame.'),
        'pixelate_draw_throws': a('bool', '                pixelator.drawPixelate();', 'Whether pixelated draw throws.'),
        'draw_throws': a('bool', '            if(renderer.pixelate){', 'Whether the unported draw callee throws.'),
        'gl_errors': a('int', '        if(glErrors < maxGlErrors && graphics.getFrameId() % 10 == 0){', 'GL errors already logged.'),
        'frame_id': a('int', '        if(glErrors < maxGlErrors && graphics.getFrameId() % 10 == 0){', 'Graphics frame id.'),
        'gl_error': a('int', '            int error = Gl.getError();', 'GL error code the probe returns.'),
        'gl_get_error_throws': a('bool', '            int error = Gl.getError();', 'Whether the GL probe throws.'),
        'log_err_throws': a('bool', '                Log.err("[GL] Error: @", message);', 'Whether logging the GL error throws.'),
        'perf_begin_throws': a('bool', '        PerfCounter.render.begin();', 'Whether beginning the counter throws.'),
    }
    method_outputs = {
        'ops': a('Array', '        PerfCounter.render.begin();', 'Ordered descriptor ops for the frame.'),
        'base_target': a('float', '        float baseTarget = targetscale;', 'Base target scale after the cutscene leg.'),
        'dest': a('float', '        float dest = Mathf.clamp(Mathf.round(baseTarget, 0.5f), minScale(), maxScale());', 'Destination scale after round and clamp.'),
        'camerascale': a('float', '        camerascale = Mathf.lerpDelta(camerascale, dest, 0.1f);', 'Camera scale after the frame.'),
        'fields': a('Dictionary', '        pixelate = settings.getBool("pixelate");', 'Fields after the settings reads.'),
        'weather_alpha': a('float', '            weatherAlpha = Mathf.lerpDelta(weatherAlpha, 1f, 0.08f);', 'Weather alpha after the frame.'),
        'land_time': a('float', '        if(launchAnimator == null) landTime = 0f;', 'Landing timer after the frame.'),
        'launch_animator_present': a('bool', '            launchAnimator = null;', 'Whether the animator remains set.'),
        'camera_width': a('float', '        camera.width = graphics.getWidth() / camerascale;', 'Camera width after resize.'),
        'camera_height': a('float', '        camera.height = graphics.getHeight() / camerascale;', 'Camera height after resize.'),
        'camera_position_x': a('float', '            camera.position.sub(camShakeOffset);', 'Camera x after shake handling.'),
        'camera_position_y': a('float', '            camera.position.sub(camShakeOffset);', 'Camera y after shake handling.'),
        'cam_shake_offset_x': a('float', '                camShakeOffset.setToRandomDirection().scl(Mathf.random(intensity));', 'Shake offset x after the frame.'),
        'cam_shake_offset_y': a('float', '                camShakeOffset.setToRandomDirection().scl(Mathf.random(intensity));', 'Shake offset y after the frame.'),
        'shake_time': a('float', '                shakeTime -= Time.delta;', 'Shake duration after the frame.'),
        'shake_intensity': a('float', '                shakeIntensity = Mathf.clamp(shakeIntensity, 0f, 100f);', 'Shake intensity after the frame.'),
        'gl_errors': a('int', '                glErrors ++;', 'GL errors logged after the frame.'),
        'gl_message': a('Variant', '                String message = switch(error){', 'GL error message, else null.'),
        'perf_ended': a('bool', '        PerfCounter.render.end();', 'True once the counter ended.'),
        'thrown_stage': a('Variant', '        PerfCounter.render.begin();', 'Propagating throw stage, else null.'),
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
        ('N2948', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2948', {})
    source_symbols.upsert_source_slice(GODOT, 'N2948', dict(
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
