"""UI.update() register (N2942, C8-55 SLOT-C3, canonical-only). Descriptor scene/input/event frame (main-thread confirmed precedent): the disableUI flag, scene presence, the ui perf counter, the uiDrawBegin/uiDrawEnd trigger fires, scene act/draw, the mouse-left key tap, the field check, the hover element and the keyboard-focus clear are descriptor ops in exact Java order. The guard short-circuits: disableUI true returns before Core.scene is even read, and a null scene returns before any counter, event or draw op. Otherwise PerfCounter.ui.begin runs, Trigger.uiDrawBegin fires, the scene acts then draws, and only a mouse-left tap while a field holds focus reads the hover element, clearing keyboard focus unless the hover is a TextField, a null hover clearing too; a tap with no field, or no tap at all, never reads the hover, and no tap never even reads hasField. Trigger.uiDrawEnd and PerfCounter.ui.end run last with no try-finally, so a throw in the begin fire, act, draw, hover read, focus clear or end fire skips everything after it, the counter end included. The function sits between get_dependencies (152) and update_margins (250) by Java order, leaving the init gap at 180. FREE-check at HEAD 4153782c: java_method exact, prefix and bare 0-hit (updateMargins distinguished), the eleven characteristic body literals 0-hit in exact_exprs and claimed here, the Override line owned by N2723, the declaration literal owned by earlier update slices and the generic closing brace owned by earlier slices, all deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2942 free in ledger/GOAL/registry/git log, ledger 2405 / registry 25550 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIUpdateProof'
OWNER = 'SourceUIState.source_ui_update_state'
PREFIX = 'source_ui_update_state'
TESTS = ['test_c08_ui_update_registration', 'test_all_c08_ui_update_input_evidence_is_exact', 'test_ui_update_state', 'test_reference_graph_and_actual_c08_ui_update']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['        if(disableUI || Core.scene == null) return;', '        PerfCounter.ui.begin();', '        Events.fire(Trigger.uiDrawBegin);', '        Core.scene.act();', '        Core.scene.draw();', '        if(Core.input.keyTap(KeyCode.mouseLeft) && Core.scene.hasField()){', '            Element e = Core.scene.getHoverElement();', '            if(!(e instanceof TextField)){', '                Core.scene.setKeyboardFocus(null);', '        Events.fire(Trigger.uiDrawEnd);', '        PerfCounter.ui.end();']
JAVA_METHOD = 'UI.update()'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.update() Windows Godot proof -- debt in GOAL.md section 5: the N2942 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor scene/input/event frame (main-thread confirmed precedent): disableUI, scene presence, the ui perf counter, both trigger fires, scene act/draw, the mouse-left tap, the field check, the hover element and the focus clear are descriptor ops. This slice claims the eleven characteristic body literals; the Override line is owned by N2723, the declaration literal by earlier update slices and the generic closing brace by earlier slices, all deferred without re-claim. The function sits between get_dependencies (152) and update_margins (250) by Java order, leaving the init gap at 180.', 'Arc callee facts pinned: Scene.hasField() is getKeyboardFocus() instanceof TextField, getHoverElement() returns the nullable mouseOverElement, and a null hover is not a TextField so the focus clear still runs. Events.fire on a Trigger enum runs listeners in registration order with no catch, so a throwing listener propagates after the fire started. PerfCounter.ui.begin() only sets began and the begin time, and end() is a no-op when not began, but neither sits in a finally here, so any throw between them leaves the counter unended. Input.keyTap(KeyCode.mouseLeft) reads the tapped state, and the && short-circuit keeps hasField unread when there is no tap.', 'FREE-check at HEAD 4153782c: java_method exact, prefix and bare 0-hit, eleven characteristic body literals 0-hit in exact_exprs, shared lines deferred to N2723 and earlier slices without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2942 free in ledger/GOAL/registry/git log, ledger 2405 / registry 25550 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']



def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    decl = '    public void update(){'
    guard = '        if(disableUI || Core.scene == null) return;'
    begin = '        PerfCounter.ui.begin();'
    fire_begin = '        Events.fire(Trigger.uiDrawBegin);'
    act = '        Core.scene.act();'
    draw = '        Core.scene.draw();'
    tap = '        if(Core.input.keyTap(KeyCode.mouseLeft) && Core.scene.hasField()){'
    hover = '            Element e = Core.scene.getHoverElement();'
    not_field = '            if(!(e instanceof TextField)){'
    clear = '                Core.scene.setKeyboardFocus(null);'
    fire_end = '        Events.fire(Trigger.uiDrawEnd);'
    end = '        PerfCounter.ui.end();'
    method_inputs = {
        'disable_ui': a('bool', guard, 'The disableUI flag; true returns before the scene is read.'),
        'scene_present': a('bool', guard, 'Whether Core.scene is non-null; read only when disableUI is false, null returns early.'),
        'ui_draw_begin_throws': a('bool', fire_begin, 'Whether a uiDrawBegin listener throws during the fire.'),
        'scene_act_throws': a('bool', act, 'Whether Core.scene.act throws, skipping draw and everything after.'),
        'scene_draw_throws': a('bool', draw, 'Whether Core.scene.draw throws, skipping the tap check and the end ops.'),
        'key_tap': a('bool', tap, 'Whether mouseLeft was tapped this frame; false short-circuits hasField.'),
        'has_field': a('bool', tap, 'Whether a TextField holds keyboard focus; read only on a tap.'),
        'hover_kind': a('Variant', hover, 'Hover element kind: text_field, element, or null for no hover; null still clears focus.'),
        'get_hover_throws': a('bool', hover, 'Whether getHoverElement throws.'),
        'set_keyboard_focus_throws': a('bool', clear, 'Whether setKeyboardFocus(null) throws.'),
        'ui_draw_end_throws': a('bool', fire_end, 'Whether a uiDrawEnd listener throws, skipping the counter end.'),
    }
    method_outputs = {
        'ops': a('Array', decl, 'Ordered descriptor ops from the guard through the counter end.'),
        'disable_ui': a('bool', guard, 'The disableUI flag as given.'),
        'scene_present': a('bool', guard, 'Scene presence as given, even when never read.'),
        'scene_read': a('bool', guard, 'True only when disableUI is false and the scene null check ran.'),
        'returned_early': a('bool', guard, 'True on the disableUI or null-scene early return.'),
        'perf_began': a('bool', begin, 'True once PerfCounter.ui.begin ran.'),
        'ui_draw_begin_fired': a('bool', fire_begin, 'True once the uiDrawBegin fire is entered, throwing listener included.'),
        'scene_act_called': a('bool', act, 'True once scene act is entered, throwing leg included.'),
        'scene_draw_called': a('bool', draw, 'True once scene draw is entered, throwing leg included.'),
        'key_tap_read': a('bool', tap, 'True once the mouse-left tap check ran.'),
        'key_tap': a('Variant', tap, 'Tap result, or null when never read.'),
        'has_field_read': a('bool', tap, 'True only when a tap made hasField run.'),
        'has_field': a('Variant', tap, 'Field result, or null when short-circuited.'),
        'hover_read': a('bool', hover, 'True only when tap and field made the hover read run.'),
        'hover_kind': a('Variant', not_field, 'Hover kind as given once read, else null.'),
        'keyboard_focus_cleared': a('bool', clear, 'True only after setKeyboardFocus(null) completes.'),
        'ui_draw_end_fired': a('bool', fire_end, 'True once the uiDrawEnd fire is entered, throwing listener included.'),
        'perf_ended': a('bool', end, 'True only when PerfCounter.ui.end ran; any earlier throw leaves it false.'),
        'thrown_error': a('Variant', decl, 'callee_throw for a throwing op, else null.'),
        'thrown_stage': a('Variant', decl, 'events_fire_ui_draw_begin, scene_act, scene_draw, scene_get_hover_element, scene_set_keyboard_focus or events_fire_ui_draw_end, else null.'),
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
        ('N2942', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2942', {})
    source_symbols.upsert_source_slice(GODOT, 'N2942', dict(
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
