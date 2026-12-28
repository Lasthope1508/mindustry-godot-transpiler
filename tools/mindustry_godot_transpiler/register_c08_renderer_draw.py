"""Renderer.draw() register (N2953, C8-58 SLOT-X1, canonical-only). Ops-descriptor event and layer-register frame per the pure-draw precedent of MirrorFilter.draw N2923, Planet.drawClouds N2924 and Renderer.update N2948, no new frame: every Draw.draw and drawRange call is a registration op in exact Java order and registered lambdas are descriptor events pinned separately. The order is the semantics: preDraw, previews, camera update, NaN position reset with the x short-circuit, clear, reset, effect-buffer resize only for animated water or shields, projection, block check and process, sort on, draw trigger, previews again, pixelate registration, background, floor, shadows and walls layers, the block-building range, environment renderers whose mask is a subset of the rules mask so env zero always runs, light only for lighting and drawLight, darkness, bloom resize with intensity from the bloomintensity setting over four plus one and blur passes before capture and render registration, commanded input, plans, shield and build-beam ranges only for animated shields with the shield shader present, marker scale factor four over the ported getDisplayScale callee computed before both marker loops with world-only draws and autoscale choosing the factor or one, reset, overlay, fog, space registration, the global launch leg that only needs the animator while the space lambda also needs positive landTime, drawOver, block drawing, groups, hitboxes setting, reset, flush, sort off and postDraw. No try-finally: a throw at any stage cuts every later registration, a shields end lambda throw skips its blit, and a global launch throw skips its reset. FREE-check at HEAD 4f5404fc: java_method exact, prefix and bare 0-hit apart from the distinct drawBackground and drawAtmosphere, sixty-eight characteristic body literals 0-hit in exact_exprs and claimed here, Draw.reset owned by N2923 at eight spaces and N2828 at twelve, lambda and generic closing lines by earlier owners, all deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2953 free in ledger/GOAL/registry/git log, ledger 2416 / registry 26063 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 138; the batch mirror runs once at batch end for the type slots."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/Renderer.java'
PROOF = '/root/C08RendererDrawProof'
OWNER = 'SourceRendererState.source_renderer_draw_state'
PREFIX = 'source_renderer_draw_state'
TESTS = ['test_c08_renderer_draw_registration', 'test_all_c08_renderer_draw_input_evidence_is_exact', 'test_renderer_draw_state', 'test_reference_graph_and_actual_c08_renderer_draw']
SLICE_SOURCES = ['core/src/mindustry/core/Renderer.java']
EXACT_EXPRS = ['    public void draw(){', '        Events.fire(Trigger.preDraw);', '        MapPreviewLoader.checkPreviews();', '        camera.update();', '        if(Float.isNaN(camera.position.x) || Float.isNaN(camera.position.y)){', '            camera.position.set(player);', '        graphics.clear(clearColor);', '        if(animateWater || animateShields){', '            effectBuffer.resize(graphics.getWidth(), graphics.getHeight());', '        Draw.proj(camera);', '        blocks.checkChanges();', '        blocks.processBlocks();', '        Draw.sort(true);', '        Events.fire(Trigger.draw);', '        if(renderer.pixelate){', '            pixelator.register();', '        Draw.draw(Layer.background, this::drawBackground);', '        Draw.draw(Layer.floor, blocks.floor::drawFloor);', '        Draw.draw(Layer.block - 1, blocks::drawShadows);', '        Draw.draw(Layer.block - 0.09f, () -> {', '            blocks.floor.beginDraw();', '            blocks.floor.drawLayer(CacheLayer.walls);', '        Draw.drawRange(Layer.blockBuilding, () -> Draw.shader(Shaders.blockbuild, true), Draw::shader);', '        for(var renderer : envRenderers){', '            if((renderer.env & state.rules.env) == renderer.env){', '                renderer.renderer.run();', '        if(state.rules.lighting && drawLight){', '            Draw.draw(Layer.light, lights::draw);', '        if(enableDarkness){', '            Draw.draw(Layer.darkness, blocks::drawDarkness);', '        if(bloom != null){', '            bloom.resize(graphics.getWidth(), graphics.getHeight());', '            bloom.setBloomIntensity(settings.getInt("bloomintensity", 6) / 4f + 1f);', '            bloom.blurPasses = settings.getInt("bloomblur", 1);', '            Draw.draw(Layer.bullet - 0.02f, bloom::capture);', '            Draw.draw(Layer.effect + 0.02f, bloom::render);', '        control.input.drawCommanded();', '        Draw.draw(Layer.plans, overlays::drawBottom);', '        if(animateShields && Shaders.shield != null){', '            Draw.drawRange(Layer.shields, 1f, () -> effectBuffer.begin(Color.clear), () -> {', '                effectBuffer.end();', '                effectBuffer.blit(Shaders.shield);', '            Draw.drawRange(Layer.buildBeam, 1f, () -> effectBuffer.begin(Color.clear), () -> {', '                effectBuffer.blit(Shaders.buildBeam);', '        float scaleFactor = 4f / renderer.getDisplayScale();', '        state.rules.objectives.eachRunning(obj -> {', '            for(var marker : obj.markers){', '                if(marker.world){', '                    marker.draw(marker.autoscale ? scaleFactor : 1);', '        for(var marker : state.markers){', '            if(marker.world){', '                marker.draw(marker.autoscale ? scaleFactor : 1);', '        Draw.draw(Layer.overlayUI, overlays::drawTop);', '        if(state.rules.fog) Draw.draw(Layer.fogOfWar, fog::drawFog);', '        Draw.draw(Layer.space, () -> {', '            if(launchAnimator == null || landTime <= 0f) return;', '            launchAnimator.drawLaunch();', '        if(launchAnimator != null){', '            Draw.z(Layer.space);', '            launchAnimator.drawLaunchGlobalZ();', '        Events.fire(Trigger.drawOver);', '        blocks.drawBlocks();', '        Groups.draw.draw(Drawc::draw);', '        if(settings.getBool("drawhitboxes")){', '            DebugCollisionRenderer.draw();', '        Draw.flush();', '        Draw.sort(false);', '        Events.fire(Trigger.postDraw);']
JAVA_METHOD = 'Renderer.draw()'
JAVA_CLASS = 'mindustry.core.Renderer'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Renderer.draw() Windows Godot proof -- debt in GOAL.md section 5: the N2953 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor event and layer-register frame per the pure-draw precedent of MirrorFilter.draw N2923, Planet.drawClouds N2924 and Renderer.update N2948, no new frame: Draw.draw and drawRange are registration ops, registered lambdas are descriptor events, and callee bodies are not ported here. This slice claims the sixty-eight characteristic body literals; Draw.reset is owned by N2923 at eight spaces and N2828 at twelve, lambda and generic closing lines by earlier owners, all deferred without re-claim. The function sits between toggleBloom (291) and drawBackground (432) by Java order.', 'Java and arc facts pinned: Layer constants background -10, floor 0, block 30, blockBuilding 40, darkness 80, plans 85, bullet 100, effect 110, overlayUI 120, buildBeam 122, shields 125, light 140, fogOfWar 155 and space 160, offsets computed float32; getDisplayScale returns the camerascale field and its ported callee is called for the marker scale factor; settings reads fall back to the explicit defaults bloomintensity 6, bloomblur 1 and drawhitboxes false. The draft scaleFactor note is corrected: the factor is computed unconditionally before both marker loops and autoscale only chooses between it and one.', 'FREE-check at HEAD 4f5404fc: java_method exact, prefix and bare 0-hit apart from drawBackground and drawAtmosphere, sixty-eight characteristic body literals 0-hit in exact_exprs, shared lines deferred to N2923, N2828 and generic owners without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2953 free in ledger/GOAL/registry/git log, ledger 2416 / registry 26063 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 138.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)


    method_inputs = {
        'throw_stage': a('String', '    public void draw(){', 'Stage whose descriptor op throws, empty for none.'),
        'camera_position_x': a('float', '        if(Float.isNaN(camera.position.x) || Float.isNaN(camera.position.y)){', 'Camera x before the NaN check.'),
        'camera_position_y': a('float', '        if(Float.isNaN(camera.position.x) || Float.isNaN(camera.position.y)){', 'Camera y before the NaN check.'),
        'player_x': a('float', '            camera.position.set(player);', 'Player x copied on NaN position.'),
        'player_y': a('float', '            camera.position.set(player);', 'Player y copied on NaN position.'),
        'clear_color': a('Variant', '        graphics.clear(clearColor);', 'Clear color token.'),
        'animate_water': a('bool', '        if(animateWater || animateShields){', 'Whether water animation resizes the effect buffer.'),
        'animate_shields': a('bool', '        if(animateWater || animateShields){', 'Whether shield animation resizes and registers ranges.'),
        'graphics_width': a('int', '            effectBuffer.resize(graphics.getWidth(), graphics.getHeight());', 'Graphics width in pixels.'),
        'graphics_height': a('int', '            effectBuffer.resize(graphics.getWidth(), graphics.getHeight());', 'Graphics height in pixels.'),
        'pixelate': a('bool', '        if(renderer.pixelate){', 'Whether pixelation registers.'),
        'env_renderers': a('Array', '        for(var renderer : envRenderers){', 'Environment renderers as env and token pairs.'),
        'rules_env': a('int', '            if((renderer.env & state.rules.env) == renderer.env){', 'Rules environment mask.'),
        'lighting': a('bool', '        if(state.rules.lighting && drawLight){', 'Whether rules lighting is on.'),
        'draw_light': a('bool', '        if(state.rules.lighting && drawLight){', 'Whether light drawing is enabled.'),
        'enable_darkness': a('bool', '        if(enableDarkness){', 'Whether darkness registers.'),
        'bloom_present': a('bool', '        if(bloom != null){', 'Whether bloom exists.'),
        'settings': a('Dictionary', '            bloom.setBloomIntensity(settings.getInt("bloomintensity", 6) / 4f + 1f);', 'Resolved settings values by key.'),
        'prior_bloom_blur_passes': a('int', '            bloom.blurPasses = settings.getInt("bloomblur", 1);', 'Bloom blur passes before the frame.'),
        'shield_shader_present': a('bool', '        if(animateShields && Shaders.shield != null){', 'Whether the shield shader exists.'),
        'camerascale': a('float', '        float scaleFactor = 4f / renderer.getDisplayScale();', 'Camera scale read through getDisplayScale.'),
        'objective_markers': a('Array', '        state.rules.objectives.eachRunning(obj -> {', 'Running objective markers as token, world and autoscale triples.'),
        'state_markers': a('Array', '        for(var marker : state.markers){', 'State markers as token, world and autoscale triples.'),
        'fog': a('bool', '        if(state.rules.fog) Draw.draw(Layer.fogOfWar, fog::drawFog);', 'Whether fog registers.'),
        'launch_animator_present': a('bool', '            if(launchAnimator == null || landTime <= 0f) return;', 'Whether a launch animator is set.'),
        'land_time': a('float', '            if(launchAnimator == null || landTime <= 0f) return;', 'Landing timer for the space lambda.'),
        'invoke_lambda': a('String', '        Draw.draw(Layer.space, () -> {', 'Registered lambda to invoke as descriptor event, empty for none.'),
        'lambda_throw_stage': a('String', '                effectBuffer.end();', 'Lambda stage that throws, empty for none.'),
    }
    method_outputs = {
        'ops': a('Array', '        Events.fire(Trigger.preDraw);', 'Ordered descriptor ops for the frame.'),
        'camera_position_x': a('float', '            camera.position.set(player);', 'Camera x after the NaN check.'),
        'camera_position_y': a('float', '            camera.position.set(player);', 'Camera y after the NaN check.'),
        'position_x_read': a('bool', '        if(Float.isNaN(camera.position.x) || Float.isNaN(camera.position.y)){', 'True once camera x was read.'),
        'position_y_read': a('bool', '        if(Float.isNaN(camera.position.x) || Float.isNaN(camera.position.y)){', 'True once camera y was read, short-circuited by NaN x.'),
        'bloom_intensity': a('Variant', '            bloom.setBloomIntensity(settings.getInt("bloomintensity", 6) / 4f + 1f);', 'Bloom intensity set, else null.'),
        'bloom_blur_passes': a('int', '            bloom.blurPasses = settings.getInt("bloomblur", 1);', 'Bloom blur passes after the frame.'),
        'scale_factor': a('Variant', '        float scaleFactor = 4f / renderer.getDisplayScale();', 'Marker scale factor, else null before that line.'),
        'marker_draws': a('Array', '                    marker.draw(marker.autoscale ? scaleFactor : 1);', 'Marker draws as source, token and scale triples.'),
        'lambda_ops': a('Array', '            blocks.floor.beginDraw();', 'Ops from the invoked registered lambda.'),
        'lambda_thrown_stage': a('Variant', '                effectBuffer.end();', 'Propagating lambda throw stage, else null.'),
        'thrown_stage': a('Variant', '    public void draw(){', 'Propagating throw stage, else null.'),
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
        ('N2953', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2953', {})
    source_symbols.upsert_source_slice(GODOT, 'N2953', dict(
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
