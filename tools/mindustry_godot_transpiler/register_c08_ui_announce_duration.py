"""UI.announce(String,float) register (N2913, C8-49 SLOT-B1, canonical-only). Presentation-descriptor frame (main-thread confirmed precedent): the table, actions and scene are ops descriptors. The black3 table gets touchable disabled, margin 8, the text label in outline style centered with arc label bundle resolution and null reading as empty, the update lambda and the fade-out then remove actions, is packed, and is ticked once before it reaches the scene. That tick is the sharp edge the draft only noted as running before the add: arc Element.act runs the actions and then the update lambda, so the fade advances by the tick (completing into the remove action when the duration fits inside it, zero and negative durations included, alpha following the pow4In curve), the table is centered and brought to front, and the menu or hud-hidden remove is attempted while the table still has no parent. The menu test short-circuits the hud read; a missing hud fragment outside the menu therefore throws during the tick, before the scene add and before the last announcement assignment, leaving the previous announcement in place. A menu or hidden hud remove attempt changes nothing and the table is added anyway, overwriting the last announcement without removing the old table. FREE-check at HEAD ec290616: java_method exact/prefix/bare 0-hit for all four B1 methods, characteristic body literals and declarations 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2913 free in ledger/GOAL/registry, ledger 2376 / registry 24306 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 127."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIAnnounceDurationProof'
OWNER = 'SourceUIState.source_ui_announce_duration_state'
PREFIX = 'source_ui_announce_duration_state'
TESTS = ['test_c08_ui_announce_duration_registration', 'test_all_c08_ui_announce_duration_input_evidence_is_exact', 'test_ui_announce_duration_state', 'test_reference_graph_and_actual_c08_ui_announce_duration']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['    public void announce(String text, float duration){', '        Table t = new Table(Styles.black3);', '        t.touchable = Touchable.disabled;', '        t.margin(8f).add(text).style(Styles.outlineLabel).labelAlign(Align.center);', '        t.update(() -> {', '            t.setPosition(Core.graphics.getWidth()/2f, Core.graphics.getHeight()/2f, Align.center);', '            t.toFront();', '            if(state.isMenu() || !ui.hudfrag.shown){', '                t.remove();', '        t.actions(Actions.fadeOut(duration, Interp.pow4In), Actions.remove());', '        t.pack();', '        t.act(0.1f);', '        Core.scene.add(t);', '        lastAnnouncement = t;']
JAVA_METHOD = 'UI.announce(String,float)'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.announce(String,float) Windows Godot proof -- debt in GOAL.md section 5: the N2913 proof runs headless on Linux here and waits for a Windows Godot run.', 'Presentation-descriptor frame (main-thread confirmed precedent): table, actions and scene are ops descriptors; the event input simulates one later update invocation after setup. Owned generic lines not re-claimed: lambda and closing brace lines.', 'Arc callee facts pinned from upstream: Element.act runs actions then the update runnable; TemporalAction completes when time reaches duration, percent reading 1 on completion, Interp.pow4In applying the fourth power; a parentless remove returns false and changes nothing; arc Label setText resolves a leading at-sign or dollar with raw fallback and reads null as empty; Table margin is Scl-scaled by the callee, recorded raw here; Align.center is 1. Draft clarification: the tick runs the update lambda before the scene add, so a missing hud fragment throws before the add and the assignment. Layout, pack size and later action frames beyond the tick and one update are not modeled.', 'FREE-check at HEAD ec290616: java_method exact/prefix/bare 0-hit for all four B1 methods, characteristic body literals and declarations 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2913 free in ledger/GOAL/registry, ledger 2376 / registry 24306 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'text': a('Variant', '        t.margin(8f).add(text).style(Styles.outlineLabel).labelAlign(Align.center);', 'Announcement String or null; null reads as empty in the label, a leading at-sign or dollar bundle-resolves with raw fallback.'),
        'duration': a('float', '        t.actions(Actions.fadeOut(duration, Interp.pow4In), Actions.remove());', 'Fade duration verbatim, zero and negative kept; a duration inside the initial tick completes the fade and runs the remove action before the scene add.'),
        'bundle_texts': a('Dictionary', '        t.margin(8f).add(text).style(Styles.outlineLabel).labelAlign(Align.center);', 'Core.bundle callee results by key for the arc label resolution; a missing key falls back to the raw text.'),
        'width': a('int', '            t.setPosition(Core.graphics.getWidth()/2f, Core.graphics.getHeight()/2f, Align.center);', 'Graphics width; the update lambda centers at half width, float division.'),
        'height': a('int', '            t.setPosition(Core.graphics.getWidth()/2f, Core.graphics.getHeight()/2f, Align.center);', 'Graphics height; the update lambda centers at half height, float division.'),
        'is_menu': a('bool', '            if(state.isMenu() || !ui.hudfrag.shown){', 'Menu state at the update runs; true short-circuits the hud read and attempts the remove.'),
        'hud_shown': a('Variant', '            if(state.isMenu() || !ui.hudfrag.shown){', 'Hud shown flag, or null for a missing hud fragment, which throws during the initial tick outside the menu before the scene add.'),
        'last_announcement': a('Variant', '        lastAnnouncement = t;', 'Previous last announcement token or null, overwritten without removal on success and kept when the tick throws.'),
        'event': a('String', '        t.update(() -> {', 'Descriptor event after setup: none or one later update invocation.'),
    }
    method_outputs = {
        'ops': a('Array', '        t.act(0.1f);', 'Ordered descriptor ops: table build, update register, actions, pack, the tick with its fade and update run, scene add, last announcement assignment, then the event ops.'),
        'table': a('Dictionary', '        Table t = new Table(Styles.black3);', 'Table descriptor: black3 style, touchable disabled, raw margin 8, raw and display text, outline label style, center align value 1.'),
        'text_display': a('String', '        t.margin(8f).add(text).style(Styles.outlineLabel).labelAlign(Align.center);', 'Label text after arc resolution, null reading as empty and a missing key falling back to the raw text.'),
        'duration': a('float', '        t.actions(Actions.fadeOut(duration, Interp.pow4In), Actions.remove());', 'Fade duration verbatim, zero and negative kept.'),
        'alpha_after_act': a('Variant', '        t.act(0.1f);', 'Alpha after the initial tick: one minus the fourth power of tick over duration, zero once the fade completes inside the tick.'),
        'fade_complete_before_add': a('bool', '        t.actions(Actions.fadeOut(duration, Interp.pow4In), Actions.remove());', 'True when the duration fits inside the initial tick, zero and negative included.'),
        'remove_action_ran_before_add': a('bool', '        t.actions(Actions.fadeOut(duration, Interp.pow4In), Actions.remove());', 'True when the sequence reaches the remove action during the tick, removing nothing while parentless.'),
        'update_ran_during_act': a('bool', '        t.update(() -> {', 'True: arc Element.act runs the update lambda after the actions, before the scene add.'),
        'position': a('Variant', '            t.setPosition(Core.graphics.getWidth()/2f, Core.graphics.getHeight()/2f, Align.center);', 'Center position set by the update run during the tick, half width and half height with center align value 1.'),
        'hud_read_during_act': a('bool', '            if(state.isMenu() || !ui.hudfrag.shown){', 'True when the tick update reads the hud flag, false when the menu test short-circuits it.'),
        'remove_attempted_before_add': a('bool', '                t.remove();', 'True when the tick update attempts the remove in the menu or with the hud hidden, changing nothing while parentless.'),
        'added_to_scene': a('bool', '        Core.scene.add(t);', 'True once the scene add runs after the tick; false when the tick throws on a missing hud fragment.'),
        'last_announcement': a('Variant', '        lastAnnouncement = t;', 'The new table token on success, the previous value kept when the tick throws.'),
        'previous_last_announcement': a('Variant', '        lastAnnouncement = t;', 'The overwritten previous announcement, never removed by this call.'),
        'old_announcement_removed': a('bool', '        lastAnnouncement = t;', 'Always false: the old table is overwritten in the field, not removed.'),
        'thrown_error': a('Variant', '            if(state.isMenu() || !ui.hudfrag.shown){', 'NullPointerException for a missing hud fragment during the tick outside the menu, else null.'),
        'thrown_stage': a('Variant', '            if(state.isMenu() || !ui.hudfrag.shown){', 'act_update_hudfrag when the tick throws, else null.'),
        'removed': a('bool', '                t.remove();', 'True when the later update event removes the added table in the menu or with the hud hidden.'),
        'hud_read': a('bool', '            if(state.isMenu() || !ui.hudfrag.shown){', 'True when the later update event reads the hud flag, false when the menu test short-circuits it or no event runs.'),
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
        ('N2913', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2913', {})
    source_symbols.upsert_source_slice(GODOT, 'N2913', dict(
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
