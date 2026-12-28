"""UI.showFollowUpMenu(int, String, String, String[][], Intc) register (N2940, C8-55 SLOT-X2, canonical-only). Presentation-descriptor callee-result frame (main-thread confirmed precedent): the dialog is the newMenuDialog callee result from N2938 and followUpMenus is map state modeled like hideFollowUpMenu N2913; no real dialog is built and the input map is not mutated. Construction runs FIRST, before closeOnBack and before the old entry is removed, so a null title, null options or a null row throws from the callee with the map untouched and the old dialog kept. On success closeOnBack is registered, then oldDialog = followUpMenus.remove(menuId): a non-null old dialog means dialog.show(Core.scene, null) runs before oldDialog.hide(null), both with a null action, while an absent id or a stored null value takes the plain dialog.show() branch; followUpMenus.put(menuId, dialog) runs last and unconditionally on the success path, so a throwing show or old hide leaves the old entry already removed and the put unrun. A button event runs callback.get(option) first, then reads state.isGame() and hides only when not in game, the asymmetry against showMenu N2940 unconditional hide; a null or throwing callback, or a null state read after the callback, leaves the dialog shown. Escape or back runs the arc closeOnBack listener: post hide, then followUpMenus.remove(menuId), then callback.get(-1), so a null or throwing callback still has the hide posted and the entry removed while the dialog is still shown in the descriptor. Enter and a nonexistent button option are no-ops; negative and zero menu ids are ordinary keys. FREE-check at HEAD 4b685ff9: java_method exact, prefix and bare 0-hit (hideFollowUpMenu N2913 distinguished), declaration and 11 characteristic body literals 0-hit in exact_exprs and claimed here, the build and callback lines owned by N2940 and generic closing lines owned by earlier slices, all deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2940 free in ledger/GOAL/registry/git log, ledger 2403 / registry 25485 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIShowFollowUpMenuProof'
OWNER = 'SourceUIState.source_ui_show_follow_up_menu_state'
PREFIX = 'source_ui_show_follow_up_menu_state'
TESTS = ['test_c08_ui_show_follow_up_menu_registration', 'test_all_c08_ui_show_follow_up_menu_input_evidence_is_exact', 'test_ui_show_follow_up_menu_state', 'test_reference_graph_and_actual_c08_ui_show_follow_up_menu']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['    public void showFollowUpMenu(int menuId, String title, String message, String[][] options, Intc callback) {', '            if(!state.isGame()){', '                myself.hide();', '        dialog.closeOnBack(() -> {', '            followUpMenus.remove(menuId);', '            callback.get(-1);', '        Dialog oldDialog = followUpMenus.remove(menuId);', '        if(oldDialog != null){', '            dialog.show(Core.scene, null);', '            oldDialog.hide(null);', '            dialog.show();', '        followUpMenus.put(menuId, dialog);']
JAVA_METHOD = 'UI.showFollowUpMenu(int, String, String, String[][], Intc)'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.showFollowUpMenu(int, String, String, String[][], Intc) Windows Godot proof -- debt in GOAL.md section 5: the N2940 proof runs headless on Linux here and waits for a Windows Godot run.', 'Presentation-descriptor callee-result frame (main-thread confirmed precedent): the dialog descriptor, buttons, option count and bundle lookups are the newMenuDialog callee result owned by N2938, followUpMenus is map state modeled like hideFollowUpMenu N2913 without mutating the input map, and the Intc callback is a callee result. This slice claims the declaration and 11 characteristic body literals; the build line and callback.get(option) line are owned by N2939 and generic closing lines by earlier slices, all deferred without re-claim. The function sits between show_menu (694) and hide_follow_up_menu (727) by Java order.', 'Arc callee facts pinned: Dialog.closeOnBack(Runnable) registers a keyDown listener that on escape or back posts this::hide to Core.app before running the callback synchronously; here that callback removes menuId from followUpMenus before callback.get(-1), so the entry is gone even when the callback is null or throws. Dialog.show(Scene, Action) with a null action adds no show action and does not center, unlike show() which delegates with the default show action and centers; Dialog.hide(Action) with a null action removes immediately instead of sequencing a hide action. Construction is entirely the N2938 callee and runs before closeOnBack registration and before followUpMenus.remove(menuId), so construction throws leave the map untouched. The button listener runs callback.get(option) before reading state.isGame(), hiding only when not in game.', 'FREE-check at HEAD 4b685ff9: java_method exact, prefix and bare 0-hit, declaration and 11 characteristic body literals 0-hit in exact_exprs, shared lines deferred to N2939 and earlier slices without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2940 free in ledger/GOAL/registry/git log, ledger 2403 / registry 25485 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']



def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    decl = '    public void showFollowUpMenu(int menuId, String title, String message, String[][] options, Intc callback) {'
    build = '        Dialog dialog = newMenuDialog(title, message, options, (option, myself) -> {'
    cb = '            callback.get(option);'
    isgame = '            if(!state.isGame()){'
    hide = '                myself.hide();'
    back = '        dialog.closeOnBack(() -> {'
    remove = '            followUpMenus.remove(menuId);'
    cbback = '            callback.get(-1);'
    old = '        Dialog oldDialog = followUpMenus.remove(menuId);'
    ifold = '        if(oldDialog != null){'
    showscene = '            dialog.show(Core.scene, null);'
    oldhide = '            oldDialog.hide(null);'
    show = '            dialog.show();'
    put = '        followUpMenus.put(menuId, dialog);'
    method_inputs = {
        'menu_id': a('int', decl, 'Follow-up menu id key; negative and zero ids are ordinary IntMap keys.'),
        'title': a('Variant', decl, 'Title String or null; null throws IllegalArgumentException inside the newMenuDialog callee before closeOnBack or old removal, map untouched.'),
        'message': a('Variant', build, 'Message String or null forwarded to the callee; null shows an empty label without throwing.'),
        'options': a('Variant', build, 'Options rows or null forwarded to the callee; null or a null row throws inside the callee before closeOnBack or old removal.'),
        'bundle_texts': a('Dictionary', build, 'Bundle texts by key for the callee title, message and button labels; missing keys fall back to the raw text.'),
        'follow_up_menus': a('Dictionary', old, 'followUpMenus map state by menu id; values are dialog tokens or null, the input map is not mutated.'),
        'callback_present': a('bool', cb, 'Whether the Intc callback is non-null; null throws only on a button, escape or back event.'),
        'callback_throws': a('bool', cb, 'Whether the callback throws when an event fires it.'),
        'state_present': a('bool', isgame, 'Whether state is non-null; read only on a button event after the callback returns.'),
        'is_game': a('bool', isgame, 'state.isGame() result; the button hide runs only when false.'),
        'event': a('String', back, 'Descriptor event: none, button, escape, back or enter; escape and back run the closeOnBack listener, enter is a no-op.'),
        'event_option': a('int', cb, 'Option number for a button event; a nonexistent option is a no-op.'),
        'show_throws': a('bool', showscene, 'Whether the show call throws after old removal, leaving the put unrun.'),
        'old_hide_throws': a('bool', oldhide, 'Whether oldDialog.hide(null) throws after the new dialog shows, leaving the put unrun.'),
    }
    method_outputs = {
        'ops': a('Array', decl, 'Ordered descriptor ops: callee construction, close_on_back_registered, remove_old, show_scene_null then old_hide_null or plain show, put, then the event leg.'),
        'dialog': a('Dictionary', build, 'Callee dialog descriptor with shown updated by show and the button hide leg.'),
        'title': a('Variant', decl, 'Title as given, null included.'),
        'title_display': a('String', build, 'Resolved title display from the callee; empty when the title is null.'),
        'message': a('Variant', build, 'Message as given, null included.'),
        'message_display': a('String', build, 'Message label display from the callee; null empty, bundle resolved with raw fallback.'),
        'buttons': a('Array', build, 'Button descriptors from the callee in traversal order, option numbering counting only non-null cells.'),
        'option_count': a('int', build, 'Total options numbered by the callee before any throw.'),
        'bundle_lookups': a('Array', build, 'Bundle keys looked up by the callee in order; empty when the title is null.'),
        'menus': a('Dictionary', put, 'Resulting followUpMenus map copy after remove, put and any escape or back removal; untouched on construction throw.'),
        'menu_id': a('int', decl, 'Menu id as given.'),
        'old_dialog': a('Variant', old, 'Removed old dialog token, or null when absent or stored null.'),
        'old_present': a('bool', old, 'True when the id was present before removal, including a stored null value.'),
        'close_on_back_registered': a('bool', back, 'True once closeOnBack is registered after successful construction; false when the callee throws.'),
        'shown': a('bool', show, 'True after show succeeds and until a not-in-game button event hides; still true after escape or back because the hide is only posted.'),
        'hidden': a('bool', hide, 'True only when a button event hides synchronously outside a game.'),
        'hide_posted': a('bool', back, 'True when escape or back posted the hide before removing the entry and running callback.get(-1).'),
        'callback_called': a('bool', cb, 'True when an event called the callback, with the option on a button event or -1 on escape or back.'),
        'callback_option': a('Variant', cbback, 'Option passed to the callback, -1 for escape or back, else null.'),
        'put_done': a('bool', put, 'True once followUpMenus.put(menuId, dialog) ran; false on construction, show or old hide throw.'),
        'thrown_error': a('Variant', decl, 'illegal_argument or null_pointer from the callee, null_pointer for a null callback or state on event, callee_throw for a throwing callback, show or old hide, else null.'),
        'thrown_stage': a('Variant', decl, 'dialog_create, options_for_each or options_row_length from the callee, show, old_hide, callback_get or state_is_game, else null.'),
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
        ('N2940', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2940', {})
    source_symbols.upsert_source_slice(GODOT, 'N2940', dict(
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
