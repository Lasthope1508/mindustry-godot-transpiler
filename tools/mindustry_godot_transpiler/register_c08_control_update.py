"""Control.update() register (N2947, C8-56 SLOT-C5, canonical-only). Descriptor frame (main-thread confirmed precedent): assets null returns before anything, saves update, assets update with Exception swallowed but Error escaping, input updateState, sound update and the fullscreen toggle reading the setting before graphics and storing after are descriptor ops in exact Java order, as are the NaN player reset (y read only when x is clean, unit kill unless dead, unit null exploding at kill) and the independent NaN camera axis resets to half unit width and height. Game branch (state not menu, GameState.isGame verified upstream): input update, select quadtree, indicators unless paused, rpc timer get(0, 300), core lookup and the unlock short-circuit net client then core present then campaign with items unlocking in order and a throw keeping earlier unlocks, background re-pause chain, cutscene forcing playing from paused, the pause key chain short-circuiting net client, key, campaign after game over, cutscene, dialog, keyboard, restart and paused-or-playing in Java order, after game over forcing paused after the key leg, menu key hiding chat or showing paused and pausing, and the screenshot key blocked by mobile, field and keyboard, the takeMapScreenshot callee ported at N2946 as a descriptor op. Menu branch: Time update unless paused and the back chain dialog, empty root, peek Dialog and back key hiding the platform. Every stage throw cuts the rest with no outer try finally. The function sits after init (631) by Java order, last Control method. FREE-check at HEAD 61066a10: java_method exact, prefix and bare 0-hit distinguishing SoundControl and FogControl update, fifty-three characteristic body literals 0-hit in exact_exprs and claimed here, Override owned by N2723, the update decl by N2693, N2810, N2811 and N2815, try by earlier owners, the isGame line by N2813, else lines and generic closing lines by earlier owners, all deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2947 free in ledger/GOAL/registry/git log, ledger 2410 / registry 25756 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/Control.java'
PROOF = '/root/C08ControlUpdateProof'
OWNER = 'SourceGameHeadlessState.source_control_update_state'
PREFIX = 'source_control_update_state'
TESTS = ['test_c08_control_update_registration', 'test_all_c08_control_update_input_evidence_is_exact', 'test_control_update_state', 'test_reference_graph_and_actual_c08_control_update']
SLICE_SOURCES = ['core/src/mindustry/core/Control.java']
EXACT_EXPRS = ['        //this happens on Android and nobody knows why', '        if(assets == null) return;', '        saves.update();', '        //update and load any requested assets', '            assets.update();', '        }catch(Exception ignored){', '        input.updateState();', '        sound.update();', '        if(Core.input.keyTap(Binding.fullscreen)){', '            boolean full = settings.getBool("fullscreen");', '            graphics.setFullscreen(!full);', '            settings.put("fullscreen", !full);', '        if(Float.isNaN(Vars.player.x) || Float.isNaN(Vars.player.y)){', '            player.set(0, 0);', '            if(!player.dead()) player.unit().kill();', '        if(Float.isNaN(camera.position.x)) camera.position.x = world.unitWidth()/2f;', '        if(Float.isNaN(camera.position.y)) camera.position.y = world.unitHeight()/2f;', '            input.update();', '            input.updateSelectQuadtree();', '            if(!state.isPaused()){', '                indicators.update();', '            //auto-update rpc every 5 seconds', '            if(timer.get(0, 60 * 5)){', '                platform.updateRPC();', '            //unlock core items', '            var core = state.rules.defaultTeam.core();', '            if(!net.client() && core != null && state.isCampaign()){', '                core.items.each((i, a) -> i.unlock());', '            if(backgroundPaused && settings.getBool("backgroundpause") && !net.active() && !state.rules.pauseDisabled){', '                state.set(State.paused);', '            //cannot launch while paused', '            if(state.isPaused() && renderer.isCutscene()){', '                state.set(State.playing);', '            if(!net.client() && Core.input.keyTap(Binding.pause) && !(state.isCampaign() && state.afterGameOver) && !renderer.isCutscene() && !scene.hasDialog() && !scene.hasKeyboard() && !ui.restart.isShown() && (state.is(State.paused) || state.is(State.playing))){', '                if(state.rules.pauseDisabled){', '                    ui.hudfrag.showPauseDisabled();', '                    state.set(state.isPaused() ? State.playing : State.paused);', '            if(state.isCampaign() && state.afterGameOver){', '                state.set(State.paused);', '            if(Core.input.keyTap(Binding.menu) && !ui.restart.isShown() && !ui.minimapfrag.shown()){', '                if(ui.chatfrag.shown()){', '                    ui.chatfrag.hide();', '                }else if(!ui.paused.isShown() && !scene.hasDialog()){', '                    ui.paused.show();', '                    if(!net.active() && !state.rules.pauseDisabled){', '                        state.set(State.paused);', '            if(!mobile && Core.input.keyTap(Binding.screenshot) && !scene.hasField() && !scene.hasKeyboard()){', '                renderer.takeMapScreenshot();', '            //this runs in the menu', '            if(!state.isPaused()){', '                Time.update();', '            if(!scene.hasDialog() && !scene.root.getChildren().isEmpty() && !(scene.root.getChildren().peek() instanceof Dialog) && Core.input.keyTap(KeyCode.back)){', '                platform.hide();']
JAVA_METHOD = 'Control.update()'
JAVA_CLASS = 'mindustry.core.Control'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Control.update() Windows Godot proof -- debt in GOAL.md section 5: the N2947 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame (main-thread confirmed precedent): saves, assets, input, sound, fullscreen, player and camera resets, game branch ops, menu branch ops and platform hide are descriptor ops; evaluated pins every short-circuit read in Java order. The takeMapScreenshot callee ported at N2946 is a descriptor op here. This slice claims the fifty-three characteristic body literals; Override is owned by N2723, the update decl by N2693, N2810, N2811 and N2815, try by earlier owners, the isGame line by N2813, else and generic closing lines by earlier owners, all deferred without re-claim. The function sits after init (631) by Java order, last Control method.', 'Java callee facts pinned: GameState.isGame is state not menu, isPaused is state paused and isCampaign is rules sector non-null, verified in GameState.java; timer.get(0, 60 * 5) is the 300 tick rpc gate; assets update catches Exception only so an Error propagates; the pause key leg runs before the after game over force-pause, which therefore wins over a toggle to playing.', 'FREE-check at HEAD 61066a10: java_method exact, prefix and bare 0-hit distinguishing SoundControl and FogControl update, fifty-three characteristic body literals 0-hit in exact_exprs, shared lines deferred to N2723, N2693, N2810, N2811, N2815, N2813 and generic owners without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2947 free in ledger/GOAL/registry/git log, ledger 2410 / registry 25756 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)


    method_inputs = {
        'assets_present': a('bool', '        if(assets == null) return;', 'False models assets null, absolute early return.'),
        'saves_update_throws': a('bool', '        saves.update();', 'Whether saves update throws.'),
        'assets_update_throw_kind': a('String', '            assets.update();', 'none, exception (ignored) or error (propagates).'),
        'input_update_state_throws': a('bool', '        input.updateState();', 'Whether input updateState throws.'),
        'sound_update_throws': a('bool', '        sound.update();', 'Whether sound update throws.'),
        'key_fullscreen': a('bool', '        if(Core.input.keyTap(Binding.fullscreen)){', 'Fullscreen key tapped.'),
        'settings_fullscreen': a('bool', '            boolean full = settings.getBool("fullscreen");', 'Stored fullscreen setting.'),
        'settings_get_fullscreen_throws': a('bool', '            boolean full = settings.getBool("fullscreen");', 'Whether reading fullscreen setting throws.'),
        'set_fullscreen_throws': a('bool', '            graphics.setFullscreen(!full);', 'Whether graphics setFullscreen throws.'),
        'settings_put_fullscreen_throws': a('bool', '            settings.put("fullscreen", !full);', 'Whether storing fullscreen throws.'),
        'player_x': a('float', '        if(Float.isNaN(Vars.player.x) || Float.isNaN(Vars.player.y)){', 'Player x, NaN triggers reset.'),
        'player_y': a('float', '        if(Float.isNaN(Vars.player.x) || Float.isNaN(Vars.player.y)){', 'Player y, read only when x is not NaN.'),
        'player_set_throws': a('bool', '            player.set(0, 0);', 'Whether player set throws.'),
        'player_dead': a('bool', '            if(!player.dead()) player.unit().kill();', 'Dead player skips unit kill.'),
        'player_unit_present': a('bool', '            if(!player.dead()) player.unit().kill();', 'False models unit null exploding at kill.'),
        'unit_kill_throws': a('bool', '            if(!player.dead()) player.unit().kill();', 'Whether unit kill throws.'),
        'camera_x': a('float', '        if(Float.isNaN(camera.position.x)) camera.position.x = world.unitWidth()/2f;', 'Camera x, NaN resets to half unit width.'),
        'camera_y': a('float', '        if(Float.isNaN(camera.position.y)) camera.position.y = world.unitHeight()/2f;', 'Camera y, NaN resets to half unit height.'),
        'unit_width': a('float', '        if(Float.isNaN(camera.position.x)) camera.position.x = world.unitWidth()/2f;', 'World unit width.'),
        'unit_height': a('float', '        if(Float.isNaN(camera.position.y)) camera.position.y = world.unitHeight()/2f;', 'World unit height.'),
        'unit_width_throws': a('bool', '        if(Float.isNaN(camera.position.x)) camera.position.x = world.unitWidth()/2f;', 'Whether unitWidth throws.'),
        'unit_height_throws': a('bool', '        if(Float.isNaN(camera.position.y)) camera.position.y = world.unitHeight()/2f;', 'Whether unitHeight throws.'),
        'state_name': a('String', '            if(!state.isPaused()){', 'menu, playing or paused; isGame is not menu.'),
        'input_update_throws': a('bool', '            input.update();', 'Whether input update throws.'),
        'input_update_select_throws': a('bool', '            input.updateSelectQuadtree();', 'Whether select quadtree update throws.'),
        'indicators_update_throws': a('bool', '                indicators.update();', 'Whether indicators update throws.'),
        'timer_get': a('bool', '            if(timer.get(0, 60 * 5)){', 'Whether the rpc timer fires.'),
        'timer_get_throws': a('bool', '            if(timer.get(0, 60 * 5)){', 'Whether timer get throws.'),
        'update_rpc_throws': a('bool', '                platform.updateRPC();', 'Whether updateRPC throws.'),
        'core_present': a('bool', '            var core = state.rules.defaultTeam.core();', 'Whether the default team core exists.'),
        'core_lookup_throws': a('bool', '            var core = state.rules.defaultTeam.core();', 'Whether core lookup throws.'),
        'net_client': a('bool', '            if(!net.client() && core != null && state.isCampaign()){', 'Whether this is a net client.'),
        'is_campaign': a('bool', '            if(!net.client() && core != null && state.isCampaign()){', 'Whether campaign sector present.'),
        'core_items': a('Array', '                core.items.each((i, a) -> i.unlock());', 'Core item names unlocked in order.'),
        'core_items_each_throw_index': a('int', '                core.items.each((i, a) -> i.unlock());', 'Index whose unlock throws, minus one for none.'),
        'background_paused': a('bool', '            if(backgroundPaused && settings.getBool("backgroundpause") && !net.active() && !state.rules.pauseDisabled){', 'Background paused flag.'),
        'settings_backgroundpause': a('bool', '            if(backgroundPaused && settings.getBool("backgroundpause") && !net.active() && !state.rules.pauseDisabled){', 'Stored backgroundpause setting.'),
        'settings_get_backgroundpause_throws': a('bool', '            if(backgroundPaused && settings.getBool("backgroundpause") && !net.active() && !state.rules.pauseDisabled){', 'Whether reading backgroundpause throws.'),
        'net_active': a('bool', '            if(backgroundPaused && settings.getBool("backgroundpause") && !net.active() && !state.rules.pauseDisabled){', 'Whether net is active.'),
        'pause_disabled': a('bool', '            if(backgroundPaused && settings.getBool("backgroundpause") && !net.active() && !state.rules.pauseDisabled){', 'Whether rules disable pausing.'),
        'renderer_cutscene': a('bool', '            if(state.isPaused() && renderer.isCutscene()){', 'Whether renderer is in cutscene.'),
        'key_pause': a('bool', '            if(!net.client() && Core.input.keyTap(Binding.pause) && !(state.isCampaign() && state.afterGameOver) && !renderer.isCutscene() && !scene.hasDialog() && !scene.hasKeyboard() && !ui.restart.isShown() && (state.is(State.paused) || state.is(State.playing))){', 'Pause key tapped.'),
        'after_game_over': a('bool', '            if(!net.client() && Core.input.keyTap(Binding.pause) && !(state.isCampaign() && state.afterGameOver) && !renderer.isCutscene() && !scene.hasDialog() && !scene.hasKeyboard() && !ui.restart.isShown() && (state.is(State.paused) || state.is(State.playing))){', 'Campaign after game over flag.'),
        'scene_has_dialog': a('bool', '            if(!net.client() && Core.input.keyTap(Binding.pause) && !(state.isCampaign() && state.afterGameOver) && !renderer.isCutscene() && !scene.hasDialog() && !scene.hasKeyboard() && !ui.restart.isShown() && (state.is(State.paused) || state.is(State.playing))){', 'Whether scene has a dialog.'),
        'scene_has_keyboard': a('bool', '            if(!net.client() && Core.input.keyTap(Binding.pause) && !(state.isCampaign() && state.afterGameOver) && !renderer.isCutscene() && !scene.hasDialog() && !scene.hasKeyboard() && !ui.restart.isShown() && (state.is(State.paused) || state.is(State.playing))){', 'Whether scene has keyboard focus field.'),
        'restart_shown': a('bool', '            if(!net.client() && Core.input.keyTap(Binding.pause) && !(state.isCampaign() && state.afterGameOver) && !renderer.isCutscene() && !scene.hasDialog() && !scene.hasKeyboard() && !ui.restart.isShown() && (state.is(State.paused) || state.is(State.playing))){', 'Whether restart dialog shown.'),
        'show_pause_disabled_throws': a('bool', '                    ui.hudfrag.showPauseDisabled();', 'Whether showPauseDisabled throws.'),
        'state_set_throws': a('bool', '                state.set(State.paused);', 'Whether state set throws.'),
        'key_menu': a('bool', '            if(Core.input.keyTap(Binding.menu) && !ui.restart.isShown() && !ui.minimapfrag.shown()){', 'Menu key tapped.'),
        'minimap_shown': a('bool', '            if(Core.input.keyTap(Binding.menu) && !ui.restart.isShown() && !ui.minimapfrag.shown()){', 'Whether minimap shown.'),
        'chat_shown': a('bool', '                if(ui.chatfrag.shown()){', 'Whether chat shown.'),
        'chat_hide_throws': a('bool', '                    ui.chatfrag.hide();', 'Whether chat hide throws.'),
        'paused_shown': a('bool', '                }else if(!ui.paused.isShown() && !scene.hasDialog()){', 'Whether paused dialog shown.'),
        'paused_show_throws': a('bool', '                    ui.paused.show();', 'Whether paused show throws.'),
        'mobile': a('bool', '            if(!mobile && Core.input.keyTap(Binding.screenshot) && !scene.hasField() && !scene.hasKeyboard()){', 'Mobile blocks screenshot key.'),
        'key_screenshot': a('bool', '            if(!mobile && Core.input.keyTap(Binding.screenshot) && !scene.hasField() && !scene.hasKeyboard()){', 'Screenshot key tapped.'),
        'scene_has_field': a('bool', '            if(!mobile && Core.input.keyTap(Binding.screenshot) && !scene.hasField() && !scene.hasKeyboard()){', 'Whether scene has a text field focused.'),
        'take_screenshot_throws': a('bool', '                renderer.takeMapScreenshot();', 'Whether screenshot callee throws.'),
        'time_update_throws': a('bool', '                Time.update();', 'Whether Time update throws in menu.'),
        'root_children': a('Array', '            if(!scene.hasDialog() && !scene.root.getChildren().isEmpty() && !(scene.root.getChildren().peek() instanceof Dialog) && Core.input.keyTap(KeyCode.back)){', 'Root child tokens, dialog or element, peek is last.'),
        'key_back': a('bool', '            if(!scene.hasDialog() && !scene.root.getChildren().isEmpty() && !(scene.root.getChildren().peek() instanceof Dialog) && Core.input.keyTap(KeyCode.back)){', 'Back key tapped.'),
        'platform_hide_throws': a('bool', '                platform.hide();', 'Whether platform hide throws.'),
    }
    method_outputs = {
        'ops': a('Array', '        if(assets == null) return;', 'Ordered descriptor ops.'),
        'evaluated': a('Array', '        if(assets == null) return;', 'Short-circuit reads in evaluation order.'),
        'returned_early': a('bool', '        if(assets == null) return;', 'True when assets null returned.'),
        'assets_exception_ignored': a('bool', '        }catch(Exception ignored){', 'True when assets Exception was swallowed.'),
        'settings_fullscreen': a('bool', '            settings.put("fullscreen", !full);', 'Fullscreen setting after toggle.'),
        'player_x': a('float', '            player.set(0, 0);', 'Player x after NaN reset.'),
        'player_y': a('float', '            player.set(0, 0);', 'Player y after NaN reset.'),
        'camera_x': a('float', '        if(Float.isNaN(camera.position.x)) camera.position.x = world.unitWidth()/2f;', 'Camera x after NaN reset.'),
        'camera_y': a('float', '        if(Float.isNaN(camera.position.y)) camera.position.y = world.unitHeight()/2f;', 'Camera y after NaN reset.'),
        'state_name': a('String', '                state.set(State.paused);', 'State name after update.'),
        'unlocked': a('Array', '                core.items.each((i, a) -> i.unlock());', 'Items unlocked before any throw.'),
        'thrown_error': a('Variant', '        if(assets == null) return;', 'Propagating throw name, else null.'),
        'thrown_stage': a('Variant', '        if(assets == null) return;', 'Propagating throw stage, else null.'),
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
        ('N2947', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2947', {})
    source_symbols.upsert_source_slice(GODOT, 'N2947', dict(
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
