"""UI.newMenuDialog(String, String, String[][], Cons2<Integer, Dialog>) register (N2938, C8-55 SLOT-C1, canonical-only). Presentation-descriptor frame (main-thread confirmed precedent): the Dialog construction and initializer are an ordered ops descriptor returning a dialog descriptor, title, message and button labels resolve through the bundle as callee results, and the Cons2 button listener is a callee result; no real dialog is built and show is never called here. A null title throws IllegalArgumentException in the Dialog super constructor before any op. The initializer sets fill-parent true, removes the title table from the dialog root and re-adds it into cont at width 400, adds an accent image 400 wide pad 2 colspan 2 height 4 at the bottom, then a pane growing in x whose consumer runs before the pane is added: the message label 400 wide wrapped and centered on both axes, then one button row per non-empty options row. Option numbering counts only non-null cells in traversal order across rows; an empty row is skipped without a button row, a null cell is skipped but still occupies its column for the lastWidth size. Widths are Java int arithmetic: fullWidth 400 minus 8 per extra column, width truncating division, lastWidth the remainder, so a very long row goes negative. Null options throws at the for-each after the message is built and before the pane is added; a null row throws at its length read with earlier rows already built. A button event calls the listener with the final option and this dialog, so a null or throwing listener explodes only on the event, after construction. FREE-check at HEAD d9756fb5: java_method exact, prefix and bare 0-hit, declaration and 23 characteristic body literals 0-hit in exact_exprs and claimed here, the setFillParent(true) line owned by N2824, the cont.row() line owned by N2931 and the generic closing braces owned by earlier slices, all deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2938 free in ledger/GOAL/registry/git log, ledger 2401 / registry 25423 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UINewMenuDialogProof'
OWNER = 'SourceUIState.source_ui_new_menu_dialog_state'
PREFIX = 'source_ui_new_menu_dialog_state'
TESTS = ['test_c08_ui_new_menu_dialog_registration', 'test_all_c08_ui_new_menu_dialog_input_evidence_is_exact', 'test_ui_new_menu_dialog_state', 'test_reference_graph_and_actual_c08_ui_new_menu_dialog']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['    public Dialog newMenuDialog(String title, String message, String[][] options, Cons2<Integer, Dialog> buttonListener){', '        return new Dialog(title){{', '            removeChild(titleTable);', '            cont.add(titleTable).width(400f);', '            cont.image().width(400f).pad(2).colspan(2).height(4f).color(Pal.accent).bottom();', '            cont.pane(table -> {', '                table.add(message).width(400f).wrap().get().setAlignment(Align.center);', '                table.row();', '                int option = 0;', '                for(var optionsRow : options){', '                    if(optionsRow.length == 0) continue;', '                    Table buttonRow = table.row().table().get().row();', '                    int fullWidth = 400 - (optionsRow.length - 1) * 8; // adjust to count padding as well', '                    int width = fullWidth / optionsRow.length;', '                    int lastWidth = fullWidth - width * (optionsRow.length - 1); // take the rest of space for uneven table', '                    for(int i = 0; i < optionsRow.length; i++){', '                        if(optionsRow[i] == null) continue;', '                        String optionName = optionsRow[i];', '                        int finalOption = option;', '                        buttonRow.button(optionName, () -> buttonListener.get(finalOption, this))', '                                .size(i == optionsRow.length - 1 ? lastWidth : width, 50).pad(4);', '                        option++;', '            }).growX();', '        }};']
JAVA_METHOD = 'UI.newMenuDialog(String, String, String[][], Cons2<Integer, Dialog>)'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.newMenuDialog(String, String, String[][], Cons2<Integer, Dialog>) Windows Godot proof -- debt in GOAL.md section 5: the N2938 proof runs headless on Linux here and waits for a Windows Godot run.', 'Presentation-descriptor frame (main-thread confirmed precedent): the Dialog construction and initializer are an ordered ops descriptor returning a dialog descriptor, label bundle resolution is a callee result, and the Cons2 button listener is a callee result. This slice claims the declaration and 23 characteristic body literals; the setFillParent(true) line is owned by N2824, the cont.row() line by N2931 and the generic closing braces by earlier slices, all deferred without re-claim. The function sits between show_ok_text (645) and hide_follow_up_menu (727) by Java order, unlocking showMenu and showFollowUpMenu as callee-result slots.', 'Arc callee facts pinned: the Dialog super constructor throws IllegalArgumentException for a null title before any op and builds the title label and title table in the root, which the initializer removes and re-adds into cont at width 400; Table.pane(Cons) creates the inner table and runs the consumer before the ScrollPane is created and added, so null options or a null row explodes with the message built but the pane never added and growX never run; Label.setText resolves a leading at-sign or dollar through bundle.get(key, raw) with the raw text as fallback and treats null as empty, for the title, message and button labels alike, and a bare at-sign looks up the empty key; Label.setAlignment(int) forwards the same value to both axes, Align.center is 1; Pal.accent is ffd37f. Option numbering counts only non-null cells across rows, an empty row creates no button row, and a null cell still occupies its column so the lastWidth size applies only when the final column itself is non-null. Widths are Java int arithmetic with truncating division: fullWidth 400 minus 8 per extra column, width fullWidth over length, lastWidth the remainder; a 60-cell row gives fullWidth -72, width -1, lastWidth -13. No show call exists in the method; the dialog is returned unshown.', 'FREE-check at HEAD d9756fb5: java_method exact, prefix and bare 0-hit, declaration and 23 characteristic body literals 0-hit in exact_exprs, shared lines deferred to N2824 and N2931 without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2938 free in ledger/GOAL/registry/git log, ledger 2401 / registry 25423 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']



def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    decl = '    public Dialog newMenuDialog(String title, String message, String[][] options, Cons2<Integer, Dialog> buttonListener){'
    ret = '        return new Dialog(title){{'
    remove = '            removeChild(titleTable);'
    cont_add = '            cont.add(titleTable).width(400f);'
    image = '            cont.image().width(400f).pad(2).colspan(2).height(4f).color(Pal.accent).bottom();'
    pane = '            cont.pane(table -> {'
    msg = '                table.add(message).width(400f).wrap().get().setAlignment(Align.center);'
    tablerow = '                table.row();'
    option0 = '                int option = 0;'
    foropts = '                for(var optionsRow : options){'
    empty = '                    if(optionsRow.length == 0) continue;'
    btnrow = '                    Table buttonRow = table.row().table().get().row();'
    full = '                    int fullWidth = 400 - (optionsRow.length - 1) * 8; // adjust to count padding as well'
    widthl = '                    int width = fullWidth / optionsRow.length;'
    lastl = '                    int lastWidth = fullWidth - width * (optionsRow.length - 1); // take the rest of space for uneven table'
    fori = '                    for(int i = 0; i < optionsRow.length; i++){'
    nullcell = '                        if(optionsRow[i] == null) continue;'
    name = '                        String optionName = optionsRow[i];'
    final = '                        int finalOption = option;'
    button = '                        buttonRow.button(optionName, () -> buttonListener.get(finalOption, this))'
    size = '                                .size(i == optionsRow.length - 1 ? lastWidth : width, 50).pad(4);'
    inc = '                        option++;'
    growx = '            }).growX();'
    close = '        }};'
    fill = '            setFillParent(true);'
    controw = '            cont.row();'
    method_inputs = {
        'title': a('Variant', decl, 'Title String or null; null throws IllegalArgumentException in the Dialog super constructor before any op, a leading at-sign or dollar resolves through the bundle with raw fallback.'),
        'message': a('Variant', msg, 'Message String or null; null shows an empty label without throwing, a leading at-sign or dollar resolves through the bundle with raw fallback.'),
        'options': a('Variant', foropts, 'Options rows or null; null throws at the for-each after the message is built, a null row throws at its length read, an empty row is skipped, a null cell is skipped without taking an option number.'),
        'bundle_texts': a('Dictionary', msg, 'Bundle texts by key for the title, message and button labels; missing keys fall back to the raw text.'),
        'listener_present': a('bool', button, 'Whether the Cons2 button listener is non-null; null throws only when a button event fires, after construction.'),
        'listener_throws': a('bool', button, 'Whether the button listener throws when a button event fires.'),
        'event_option': a('int', final, 'Descriptor button event: the option number clicked, or negative for no event; the listener receives that option and this dialog.'),
    }
    method_outputs = {
        'ops': a('Array', decl, 'Ordered descriptor ops: dialog create, fill-parent, title table remove and cont add, rows, accent image, pane consumer with message and button rows, pane add and growX, then the button event leg; empty when the title is null, and no show op ever.'),
        'dialog': a('Dictionary', ret, 'Returned dialog descriptor with title, message, fill-parent true, title table width 400, accent image, pane state, buttons and shown false; unshown because the method never calls show.'),
        'title': a('Variant', decl, 'Dialog title as given, null included.'),
        'title_display': a('String', ret, 'Resolved title display: at-sign or dollar bundle resolved with raw fallback, otherwise verbatim; empty when the title is null.'),
        'message': a('Variant', msg, 'Message as given, null included.'),
        'message_display': a('String', msg, 'Message label display: null empty, at-sign or dollar bundle resolved with raw fallback, otherwise verbatim.'),
        'message_width': a('float', msg, 'Message label width, 400.'),
        'label_align': a('int', msg, 'Message label alignment, Align.center value 1.'),
        'line_align': a('int', msg, 'Message line alignment, Align.center value 1, the one-argument setAlignment forwarding to both axes.'),
        'fill_parent': a('bool', fill, 'Fill-parent set true by the initializer and never overwritten.'),
        'title_table_width': a('float', cont_add, 'Width of the title table re-added into cont, 400.'),
        'image_width': a('float', image, 'Accent image width, 400.'),
        'image_pad': a('int', image, 'Accent image pad, 2.'),
        'image_colspan': a('int', image, 'Accent image colspan, 2.'),
        'image_height': a('float', image, 'Accent image height, 4.'),
        'image_color': a('String', image, 'Accent image color, Pal.accent ffd37f.'),
        'image_bottom': a('bool', image, 'Accent image bottom alignment, true.'),
        'pane_added': a('bool', pane, 'True once the pane consumer completes and the ScrollPane is added; false when options or a row is null.'),
        'pane_grow_x': a('bool', growx, 'True once growX runs on the pane cell after the consumer; false on the null options or null row legs.'),
        'buttons': a('Array', button, 'Button descriptors in traversal order with option number counting only non-null cells, row, column, raw text, resolved display, width, height 50 and pad 4.'),
        'rows': a('Array', btnrow, 'Per-row descriptors with length, fullWidth, width, lastWidth and button count; an empty row records null widths and no button row.'),
        'option_count': a('int', option0, 'Total options numbered, counting only non-null cells across all rows built before any throw.'),
        'bundle_lookups': a('Array', msg, 'Bundle keys looked up in order: the title key when prefixed, the message key when prefixed, then each built button key when prefixed; empty when the title is null.'),
        'shown': a('bool', decl, 'Always false: the method builds and returns the dialog without calling show.'),
        'returned': a('bool', ret, 'True when the dialog is returned; false when the title, options or a row is null.'),
        'listener_called': a('bool', button, 'True when a button event called the listener with the option and this dialog.'),
        'listener_option': a('Variant', final, 'Option passed to the listener on a button event, else null.'),
        'thrown_error': a('Variant', decl, 'illegal_argument for a null title, null_pointer for null options, a null row or a null listener on event, callee_throw for a throwing listener, else null.'),
        'thrown_stage': a('Variant', decl, 'dialog_create, options_for_each, options_row_length or listener_get, else null.'),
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
        ('N2938', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2938', {})
    source_symbols.upsert_source_slice(GODOT, 'N2938', dict(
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
