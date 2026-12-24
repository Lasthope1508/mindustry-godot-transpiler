"""UI.showTextInput 8-arg register (N2912, C8-49 SLOT-X1, canonical-only).

Presentation-descriptor frame (main-thread confirmed, N2827/N2828/N2910/N2911 precedent; dialog, native input and callbacks are ops descriptors, the proof builds no real UI). This full form is the callee of the four shorter showTextInput delegates in SLOT-A1 of this batch, still unported, so the bare stem belongs to this overload and no prefix hit exists yet. Mobile resolves the description before the title, each only for a leading at-sign through Core.bundle.get with the arc placeholder for a missing key (a bare at-sign looks up the empty key, a dollar prefix stays raw), text null throwing before the title is read and title null inside the input initializer before getTextInput; def, numbers, textLength and allowEmpty copy verbatim with no clamp, null callbacks only exploding when the platform invokes them. Non-mobile passes the title raw to the Dialog constructor, whose arc callee throws IllegalArgumentException on null while its title label, the content label and both button labels resolve a leading at-sign or dollar through the bundle with the raw text as missing-key fallback -- the draft note said no bundle lookup in the body, true of the body, but the arc Label callee does it and it is pinned here as a clarification. Content margin 30 padRight 6, field 330x50 starting from def verbatim (null empty, never truncated or filtered at setup), digitsOnly filter (arc Character.isDigit) or the always-true lambda, button defaults 120x54 pad 4, cancel and ok run their callback before hide so a null or throwing callback skips the hide, ok disabled exactly when allowEmpty is false and the field is empty and a disabled click does nothing, enter re-reads the field and does nothing at all on empty without allowEmpty, closeOnBack posts the hide before running closed so back keeps the hide posted even when closed throws, and keyboard focus plus the UTF-16 cursor position run after show so a null def throws with the dialog already shown and focused. FREE-check at HEAD fecce934: java_method exact/prefix 0-hit for UI.showTextInput( (all five overloads unported, siblings loadAnd N2794 and hasAnnouncement N2628 different names -- no twin, no shorthand-credit), characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (else brace, hide and show lines, closing braces), registry stem boundary and GD symbol 0-hit, planned files absent, N2912 free in ledger/GOAL/registry, ledger 2375 / registry 24271 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 127."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIShowTextInputProof'
OWNER = 'SourceUIState.source_ui_show_text_input_state'
PREFIX = 'source_ui_show_text_input_state'
TESTS = ['test_c08_ui_show_text_input_registration', 'test_all_c08_ui_show_text_input_input_evidence_is_exact', 'test_ui_show_text_input_state', 'test_reference_graph_and_actual_c08_ui_show_text_input']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['    public void showTextInput(String titleText, String text, int textLength, String def, boolean numbers, boolean allowEmpty, Cons<String> confirmed, Runnable closed){', '        if(mobile){', '            var description = (text.startsWith("@") ? Core.bundle.get(text.substring(1)) : text);', '            var empty = allowEmpty;', '            Core.input.getTextInput(new TextInput(){{', '                this.title = (titleText.startsWith("@") ? Core.bundle.get(titleText.substring(1)) : titleText);', '                this.text = def;', '                this.numeric = numbers;', '                this.maxLength = textLength;', '                this.accepted = confirmed;', '                this.canceled = closed;', '                this.allowEmpty = empty;', '                this.message = description;', '            }});', '            new Dialog(titleText){{', '                cont.margin(30).add(text).padRight(6f);', '                TextFieldFilter filter = numbers ? TextFieldFilter.digitsOnly : (f, c) -> true;', '                TextField field = cont.field(def, t -> {}).size(330f, 50f).get();', '                field.setMaxLength(textLength);', '                field.setFilter(filter);', '                buttons.defaults().size(120, 54).pad(4);', '                buttons.button("@cancel", () -> {', '                    closed.run();', '                buttons.button("@ok", () -> {', '                    confirmed.get(field.getText());', '                }).disabled(b -> !allowEmpty && field.getText().isEmpty());', '                keyDown(KeyCode.enter, () -> {', '                    String text = field.getText();', '                    if(allowEmpty || !text.isEmpty()){', '                        confirmed.get(text);', '                closeOnBack(closed);', '                Core.scene.setKeyboardFocus(field);', '                field.setCursorPosition(def.length());']
JAVA_METHOD = 'UI.showTextInput(String,String,int,String,boolean,boolean,Cons<String>,Runnable)'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.showTextInput(String,String,int,String,boolean,boolean,Cons<String>,Runnable) Windows Godot proof -- debt in GOAL.md section 5: the N2912 proof runs headless on Linux here and waits for a Windows Godot run.', 'Presentation-descriptor frame (main-thread confirmed, N2827/N2828/N2910/N2911 precedent): dialog, native TextInput and callbacks are ops descriptors; the event input simulates one accepted, canceled, cancel, ok, enter or back invocation after setup, an event from the other leg being a no-op, and callback_throws pins the hide ordering. Owned generic lines not re-claimed: the else brace, the three hide lines, the show line, and closing brace lines.', 'Arc callee facts pinned from upstream: Dialog constructor throws IllegalArgumentException on a null title; arc Label setText resolves a leading at-sign or dollar through Core.bundle.get(key, raw) so a missing key falls back to the raw text, unlike the mobile Core.bundle.get(key) placeholder; TextField setText reads null as empty and the initial def is pasted before filter and maxLength are set, so it is neither filtered nor truncated at setup; digitsOnly is Character.isDigit over Unicode digits; closeOnBack posts hide via Core.app.post before running the callback, for both escape and back keys.', 'Descriptor limits: bundle presence is assumed (arc Label skips lookup when the bundle is null and the mobile get would throw); native mobile input behavior beyond the field assignment, dialog layout and animation, field editing and filter application to typed characters, and callee throws inside bundle, dialog, scene and button machinery are not modeled. The four shorter showTextInput delegates stay for SLOT-A1 with suffixed stems.', 'FREE-check at HEAD fecce934: java_method exact/prefix 0-hit for UI.showTextInput( (five overloads unported -- no twin, no shorthand-credit), characteristic body literals 0-hit in exact_exprs except owned generic lines above, registry stem boundary and GD symbol 0-hit, planned files absent, N2912 free in ledger/GOAL/registry, ledger 2375 / registry 24271 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'mobile': a('bool', '        if(mobile){', 'Vars.mobile leg selector: true builds a native TextInput descriptor, false builds the Dialog descriptor; the legs share almost nothing.'),
        'title_text': a('Variant', '    public void showTextInput(String titleText, String text, int textLength, String def, boolean numbers, boolean allowEmpty, Cons<String> confirmed, Runnable closed){', 'Title String or null. Mobile resolves a leading at-sign through the bundle after the description, null throwing there; non-mobile passes it raw to the Dialog constructor, whose arc callee throws IllegalArgumentException on null while its title label resolves a leading at-sign or dollar with raw fallback.'),
        'text': a('Variant', '            var description = (text.startsWith("@") ? Core.bundle.get(text.substring(1)) : text);', 'Description String or null, touched first on mobile so null throws before the title is read; a leading at-sign bundle-resolves with the arc placeholder for a missing key, a dollar prefix stays raw. Non-mobile it is the content label text, null reading as empty, at-sign or dollar resolving with raw fallback.'),
        'text_length': a('int', '                this.maxLength = textLength;', 'Copied verbatim to the mobile maxLength and the field setMaxLength with no clamp: zero and negative values survive, and an over-long def is not truncated at setup.'),
        'def': a('Variant', '                this.text = def;', 'Initial text String or null. Mobile assigns it straight to the input text, null included; non-mobile the field starts from it with null reading as empty, and null only throws at the cursor call after show and keyboard focus. Cursor position counts Java UTF-16 code units.'),
        'numbers': a('bool', '                this.numeric = numbers;', 'Mobile numeric flag verbatim; non-mobile selects the digitsOnly filter (arc Character.isDigit, Unicode digits) instead of the always-true lambda.'),
        'allow_empty': a('bool', '            var empty = allowEmpty;', 'Mobile copies it through the empty intermediate into the input; non-mobile it drives both the ok disabled predicate and the enter empty check.'),
        'confirmed': a('Variant', '                this.accepted = confirmed;', 'Cons token or null: mobile accepted, non-mobile ok and enter callback. Null only throws when invoked, never at setup; a throwing callback skips the hide that follows it.'),
        'closed': a('Variant', '                this.canceled = closed;', 'Runnable token or null: mobile canceled, non-mobile cancel button and closeOnBack callback. Null only throws when invoked; back posts the hide before running it, the cancel button hides only after it returns.'),
        'bundle_texts': a('Dictionary', 'Core.bundle.get(text.substring(1))', 'Core.bundle callee results by key. Mobile get of a missing key reads as the arc placeholder with the key between triple question marks; arc label lookup of a missing key falls back to the raw at-sign or dollar text. Bundle presence assumed.'),
        'event': a('String', '                keyDown(KeyCode.enter, () -> {', 'Descriptor event to simulate after setup: accepted or canceled on mobile, cancel, ok, enter or back non-mobile, none for setup only. An event from the other leg is a no-op. A setup throw precedes any event.'),
        'field_text': a('Variant', '                    String text = field.getText();', 'Current field text at the event, read fresh by enter and by the ok callback argument; null reads as empty since arc getText never returns null. Also feeds the dynamic ok disabled predicate for non-none events.'),
        'callback_throws': a('bool', '                    closed.run();', 'Whether the invoked confirmed or closed callback throws, pinning that the following hide is skipped on cancel, ok and enter while the back hide is already posted.'),
    }
    method_outputs = {
        'ops': a('Array', '                cont.margin(30).add(text).padRight(6f);', 'Ordered descriptor ops: bundle_get lookups then get_text_input on mobile; dialog_create, cont_add_text, field_create, field_set_max_length, field_set_filter, buttons_defaults, both buttons, disabled_predicate, key_down_enter, close_on_back, show, set_keyboard_focus, set_cursor_position non-mobile, then the event ops.'),
        'leg': a('String', '        if(mobile){', 'mobile or non_mobile, decided before any argument is touched.'),
        'thrown_error': a('Variant', '                field.setCursorPosition(def.length());', 'NullPointerException for mobile null text or title, non-mobile null def at the cursor call, or a null invoked callback; IllegalArgumentException for a non-mobile null title in the Dialog constructor; callback_throw token for a throwing callback; else null.'),
        'thrown_stage': a('Variant', '                field.setCursorPosition(def.length());', 'Stage of the throw: description, title, dialog_create, cursor_position, or the invoked callback stage; null when nothing throws.'),
        'description': a('Variant', '            var description = (text.startsWith("@") ? Core.bundle.get(text.substring(1)) : text);', 'Mobile resolved description, bundle placeholder included for a missing key; null non-mobile or when the mobile text itself is null.'),
        'title': a('Variant', '                this.title = (titleText.startsWith("@") ? Core.bundle.get(titleText.substring(1)) : titleText);', 'Mobile resolved title, or the raw title_text non-mobile; null when the mobile title throw or the dialog constructor throw precedes it.'),
        'title_display': a('Variant', '            new Dialog(titleText){{', 'What the title label shows: the mobile resolved title, or the arc label resolution of the raw title with raw fallback for a missing key; null on a setup throw before the dialog exists.'),
        'cont_text_display': a('Variant', '                cont.margin(30).add(text).padRight(6f);', 'Non-mobile content label text after arc label resolution, null text reading as empty; null on mobile.'),
        'text_input': a('Dictionary', '            Core.input.getTextInput(new TextInput(){{', 'Mobile native input descriptor: title, text as def verbatim including null, numeric, max_length unclamped, accepted, canceled, allow_empty, message as description, multiline untouched false. Null non-mobile or on a mobile setup throw.'),
        'dialog': a('Dictionary', '            new Dialog(titleText){{', 'Non-mobile dialog descriptor: raw and display title, cont margin 30, raw and display content text, pad_right 6, filter kind, initial field text, 330 by 50 field, max_length unclamped, button defaults 120 by 54 pad 4, cancel and ok raw and display labels, shown. Present even when a null def throws at the cursor call.'),
        'filter': a('Variant', '                TextFieldFilter filter = numbers ? TextFieldFilter.digitsOnly : (f, c) -> true;', 'digits_only when numbers, always_true otherwise, non-mobile only; null on mobile where numeric carries the flag.'),
        'field_initial_text': a('Variant', '                TextField field = cont.field(def, t -> {}).size(330f, 50f).get();', 'Field text at creation: def verbatim, null reading as empty, never truncated by text_length or filtered at setup. Null on mobile.'),
        'ok_disabled': a('Variant', '                }).disabled(b -> !allowEmpty && field.getText().isEmpty());', 'Dynamic predicate value: true only when allow_empty is false and the current field text is empty, current meaning the initial text for event none and field_text otherwise. Null on mobile or before the buttons exist. A disabled ok click is a no-op.'),
        'confirmed_called': a('bool', '                    confirmed.get(field.getText());', 'True when accepted, ok or enter actually invokes confirmed, including the null or throwing attempt; enter on empty without allow_empty and a disabled ok click never call it.'),
        'confirmed_arg': a('Variant', '                    confirmed.get(field.getText());', 'Field text passed to confirmed when called, empty string included on the allow_empty enter leg; null when never called.'),
        'closed_called': a('bool', '                    closed.run();', 'True when canceled, cancel or back invokes closed, including the null or throwing attempt.'),
        'hidden': a('bool', '                    hide();', 'True only when the synchronous hide after a returning cancel, ok or enter callback runs; a throwing or null callback, an empty enter, a disabled ok and the posted back hide all leave it false. Owned generic line, deferred.'),
        'hide_posted': a('bool', '                closeOnBack(closed);', 'True on the back event: arc closeOnBack posts the hide to the app queue before running closed, so it stays posted even when closed is null or throws.'),
        'shown': a('bool', '                show();', 'True once the non-mobile dialog show runs, before keyboard focus and the cursor call, so a null def throws with the dialog already shown. Owned generic line, deferred.'),
        'keyboard_focus': a('bool', '                Core.scene.setKeyboardFocus(field);', 'True when the scene keyboard focus is set on the field after show, before the cursor call that a null def breaks.'),
        'cursor_position': a('Variant', '                field.setCursorPosition(def.length());', 'Java def length in UTF-16 code units, astral characters counting two; null on mobile, on a setup throw, or when def itself is null.'),
        'bundle_lookups': a('Array', 'Core.bundle.get(text.substring(1))', 'Bundle keys looked up in order: mobile description then title; non-mobile title label, content label, cancel label, ok label. Empty when nothing carries a lookup prefix.'),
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
        ('N2912', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2912', {})
    source_symbols.upsert_source_slice(GODOT, 'N2912', dict(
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
