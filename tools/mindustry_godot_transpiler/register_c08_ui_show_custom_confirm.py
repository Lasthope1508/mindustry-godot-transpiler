"""UI.showCustomConfirm(String, String, String, String, Runnable, Runnable) register (N2936, C8-54 SLOT-X4, canonical-only). Presentation-descriptor frame (main-thread confirmed precedent): the BaseDialog construction and body are an ordered ops descriptor, the title, text, yes and no labels resolve through the bundle as callee results, and the two Runnables are callee results, no real dialog is built. A null title throws IllegalArgumentException in the Dialog super constructor before any op. The BaseDialog constructor sets fill-parent true, centers the title, adds an accent title image of height 3 pad 4 growing in x, and registers hidden and shown listeners with shouldPause false; the body overwrites fill-parent false. The text label is 400 wide on mobile and 500 otherwise, wrapped, pad 4, centered on both axes, and the button defaults are 200 by 54 pad 2. Unlike showConfirm there is no icon, no hide Boolp update and no enter key handler; the custom buttons are added no first then yes, each hiding before its callback runs, so a null or throwing denied or confirmed still leaves the dialog hidden, and null yes or no labels show empty without throwing at build time. Escape and back hide synchronously with no post and no callback. A throwing show leaves the initializer ops complete and the dialog unshown. FREE-check at HEAD 342d810d: java_method exact, prefix and bare 0-hit, declaration and the no-button, denied-run and yes-button literals 0-hit in exact_exprs and claimed here, the shared BaseDialog, content, defaults, fill-parent, hide, confirmed-run, escape, back and show lines already owned by N2935 and deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2936 free in ledger/GOAL/registry/git log, ledger 2399 / registry 25348 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIShowCustomConfirmProof'
OWNER = 'SourceUIState.source_ui_show_custom_confirm_state'
PREFIX = 'source_ui_show_custom_confirm_state'
TESTS = ['test_c08_ui_show_custom_confirm_registration', 'test_all_c08_ui_show_custom_confirm_input_evidence_is_exact', 'test_ui_show_custom_confirm_state', 'test_reference_graph_and_actual_c08_ui_show_custom_confirm']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['    public void showCustomConfirm(String title, String text, String yes, String no, Runnable confirmed, Runnable denied){', '        dialog.buttons.button(no, () -> {', '            denied.run();', '        dialog.buttons.button(yes, () -> {']
JAVA_METHOD = 'UI.showCustomConfirm(String, String, String, String, Runnable, Runnable)'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.showCustomConfirm(String, String, String, String, Runnable, Runnable) Windows Godot proof -- debt in GOAL.md section 5: the N2936 proof runs headless on Linux here and waits for a Windows Godot run.', 'Presentation-descriptor frame (main-thread confirmed precedent): the BaseDialog construction and body are an ordered ops descriptor, label bundle resolution is a callee result, and the two Runnables are callee results. This slice claims the declaration, the no-button, denied-run and yes-button lines; the shared BaseDialog create, content, defaults, fill-parent, hide, confirmed-run, escape, back and show lines are owned by N2935 and the generic closing line by earlier slices, all deferred without re-claim. The function sits between show_confirm (572) and has_announcement (616) by Java order.', 'Arc and BaseDialog callee facts pinned: the Dialog super constructor throws IllegalArgumentException for a null title before any op; the BaseDialog constructor sets fill-parent true, centers the title with Align.center value 1, adds a whiteui accent title image growing in x at height 3 pad 4, and registers hidden and shown listeners with shouldPause false, and the body overwrites fill-parent false; Pal.accent is ffd37f; Label.setText resolves a leading at-sign or dollar through bundle.get(key, raw) with the raw text as fallback and treats null as empty, for the title, text, yes and no labels alike; Element.keyDown registers a synchronous key handler, so escape and back hide synchronously with no post, unlike closeOnBack, and there is no enter handler, no icon and no update lambda here; the no button is added before the yes button and each hides before its callback runs. The text width is 400 on mobile and 500 otherwise, wrapped, pad 4, centered on both axes, and the button defaults are 200 by 54 pad 2.', 'FREE-check at HEAD 342d810d: java_method exact, prefix and bare 0-hit, declaration and three characteristic body literals 0-hit in exact_exprs, shared lines deferred to N2935 without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2936 free in ledger/GOAL/registry/git log, ledger 2399 / registry 25348 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135. No deviation from draft.']



def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    decl = '    public void showCustomConfirm(String title, String text, String yes, String no, Runnable confirmed, Runnable denied){'
    create = '        BaseDialog dialog = new BaseDialog(title);'
    cont = '        dialog.cont.add(text).width(mobile ? 400f : 500f).wrap().pad(4f).get().setAlignment(Align.center, Align.center);'
    defaults = '        dialog.buttons.defaults().size(200f, 54f).pad(2f);'
    fill = '        dialog.setFillParent(false);'
    no_btn = '        dialog.buttons.button(no, () -> {'
    hide_line = '            dialog.hide();'
    denied_line = '            denied.run();'
    yes_btn = '        dialog.buttons.button(yes, () -> {'
    run_line = '            confirmed.run();'
    escape = '        dialog.keyDown(KeyCode.escape, dialog::hide);'
    back = '        dialog.keyDown(KeyCode.back, dialog::hide);'
    show = '        dialog.show();'
    method_inputs = {
        'title': a('Variant', decl, 'Title String or null; null throws IllegalArgumentException in the Dialog super constructor before any op, a leading at-sign or dollar resolves through the bundle with raw fallback.'),
        'text': a('Variant', cont, 'Text String or null; null shows an empty label without throwing, a leading at-sign or dollar resolves through the bundle with raw fallback.'),
        'yes': a('Variant', yes_btn, 'Yes button label String or null; null shows an empty button label without throwing at build time, a leading at-sign or dollar resolves through the bundle with raw fallback.'),
        'no': a('Variant', no_btn, 'No button label String or null; null shows an empty button label without throwing at build time, a leading at-sign or dollar resolves through the bundle with raw fallback.'),
        'bundle_texts': a('Dictionary', cont, 'Bundle texts by key for the title, text, no and yes labels; missing keys fall back to the raw text.'),
        'mobile': a('bool', cont, 'Vars.mobile flag selecting the text width, 400 when true and 500 otherwise.'),
        'confirmed_present': a('bool', run_line, 'Whether the confirmed Runnable is non-null; null throws after the dialog already hid.'),
        'confirmed_throws': a('bool', run_line, 'Whether confirmed.run() throws; the dialog already hid before it ran.'),
        'denied_present': a('bool', denied_line, 'Whether the denied Runnable is non-null; null throws after the dialog already hid.'),
        'denied_throws': a('bool', denied_line, 'Whether denied.run() throws; the dialog already hid before it ran.'),
        'event': a('String', decl, 'Descriptor event after show: none or enter do nothing, yes hides then runs confirmed, no hides then runs denied, escape or back hide synchronously.'),
        'show_throws': a('bool', show, 'Whether the final show callee throws after the whole initializer ran; the dialog stays unshown.'),
    }
    method_outputs = {
        'ops': a('Array', decl, 'Ordered descriptor ops: base dialog create, constructor fill-parent, title alignment, title row and image, hidden and shown listeners, content text, alignment, button defaults, fill-parent false, no button then yes button, escape and back key handlers, show, then the event leg; empty when the title is null.'),
        'dialog': a('Dictionary', create, 'Dialog descriptor with the given title, yes and no labels, mobile-selected text width, centered label, button defaults 200 by 54 pad 2, fill-parent false after the constructor true, accent title image, shouldPause false.'),
        'title': a('Variant', decl, 'Dialog title as given, null included.'),
        'title_display': a('String', create, 'Resolved title display: at-sign or dollar bundle resolved with raw fallback, otherwise verbatim; empty when the title is null.'),
        'text_display': a('String', cont, 'Text label display: null empty, at-sign or dollar bundle resolved with raw fallback, otherwise verbatim.'),
        'yes_display': a('String', yes_btn, 'Yes button label display: null empty, at-sign or dollar bundle resolved with raw fallback, otherwise verbatim; empty when the title is null.'),
        'no_display': a('String', no_btn, 'No button label display: null empty, at-sign or dollar bundle resolved with raw fallback, otherwise verbatim; empty when the title is null.'),
        'cont_width': a('float', cont, 'Text label width, 400 on mobile and 500 otherwise.'),
        'label_align': a('int', cont, 'Text label alignment, Align.center value 1.'),
        'line_align': a('int', cont, 'Text line alignment, Align.center value 1.'),
        'buttons_default_size': a('Array', defaults, 'Button default size, 200 by 54.'),
        'buttons_default_pad': a('int', defaults, 'Button default pad, 2.'),
        'fill_parent': a('bool', fill, 'Final fill-parent, false, overwriting the BaseDialog constructor true.'),
        'fill_parent_ctor': a('bool', create, 'Fill-parent set by the BaseDialog constructor, true.'),
        'title_align': a('int', create, 'Title alignment set by the BaseDialog constructor, Align.center value 1.'),
        'title_image_color': a('String', create, 'Title image color, Pal.accent ffd37f.'),
        'title_image_height': a('float', create, 'Title image height, 3.'),
        'title_image_pad': a('float', create, 'Title image pad, 4.'),
        'should_pause': a('bool', create, 'BaseDialog shouldPause default, false.'),
        'hidden_listener_registered': a('bool', create, 'True once the BaseDialog constructor registers the hidden listener; false when the title is null.'),
        'shown_listener_registered': a('bool', create, 'True once the BaseDialog constructor registers the shown listener; false when the title is null.'),
        'shown': a('bool', show, 'True once show completes; false when the title is null or show throws.'),
        'hidden': a('bool', hide_line, 'True when an event hides the dialog synchronously.'),
        'hide_posted': a('bool', escape, 'Always false: escape and back hide synchronously through keyDown, never posted.'),
        'confirmed_run': a('bool', run_line, 'True when the confirmed runnable ran after the hide on the yes button.'),
        'denied_run': a('bool', denied_line, 'True when the denied runnable ran after the hide on the no button.'),
        'bundle_lookups': a('Array', cont, 'Bundle keys looked up in order: the title key when prefixed, the text key when prefixed, then the no key when prefixed, then the yes key when prefixed; empty when the title is null.'),
        'thrown_error': a('Variant', decl, 'illegal_argument for a null title, null_pointer for a null confirmed or denied after the hide, callee_throw for a throwing show, confirmed or denied, else null.'),
        'thrown_stage': a('Variant', decl, 'dialog_create, show, confirmed_run or denied_run, else null.'),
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
        ('N2936', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2936', {})
    source_symbols.upsert_source_slice(GODOT, 'N2936', dict(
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
