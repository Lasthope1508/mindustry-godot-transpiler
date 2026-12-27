"""UI.showText(String, String, int) register (N2932, C8-53 SLOT-X5, canonical-only). Presentation-descriptor frame (main-thread confirmed precedent): the Dialog anonymous initializer is an ordered ops descriptor, the title, text and ok labels resolve through the bundle as callee results, no real dialog is built. The title is a real dialog title, so a null title throws IllegalArgumentException in the Dialog constructor before any initializer op, while an at-sign or dollar title resolves through the bundle with the raw text as fallback. The initializer starts with an empty content row, then the Pal.accent image at width 400 pad 2 colspan 2 height 4, then the width 400 wrapped text label with the align int forwarded verbatim to both setAlignment axes, unvalidated, and no content margin and no fill-parent, unlike the margin 15 dialogs before it. A null text does not throw: arc Label skips setText for null and shows empty; a prefixed text resolves with raw fallback, as does the ok button label at 110 by 50 pad 4, which hides synchronously, while closeOnBack with no argument posts the hide on escape or back before running the empty callback, and there is no enter key handler and no hidden listener, so enter does nothing. A throwing show leaves the initializer ops complete and the dialog unshown. FREE-check at HEAD 900f74e6: java_method exact/prefix/bare 0-hit (the two-argument delegate at 530 is parked unported, no shorthand credit), declaration and the accent image and text alignment literals 0-hit in exact_exprs and claimed here, the Dialog title open line already owned by N2912, the content row line by N2931, the ok buttons line by N2930 and the closeOnBack and show lines by N2824, all deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2932 free in ledger/GOAL/registry/git log, ledger 2395 / registry 25220 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIShowTextAlignProof'
OWNER = 'SourceUIState.source_ui_show_text_align_state'
PREFIX = 'source_ui_show_text_align_state'
TESTS = ['test_c08_ui_show_text_align_registration', 'test_all_c08_ui_show_text_align_input_evidence_is_exact', 'test_ui_show_text_align_state', 'test_reference_graph_and_actual_c08_ui_show_text_align']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['    public void showText(String titleText, String text, int align){', '            cont.image().width(400f).pad(2).colspan(2).height(4f).color(Pal.accent);', '            cont.add(text).width(400f).wrap().get().setAlignment(align, align);']
JAVA_METHOD = 'UI.showText(String, String, int)'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.showText(String, String, int) Windows Godot proof -- debt in GOAL.md section 5: the N2932 proof runs headless on Linux here and waits for a Windows Godot run.', 'Presentation-descriptor frame (main-thread confirmed precedent): the Dialog initializer is an ordered ops descriptor and label bundle resolution is a callee result. The Dialog title open line is already owned by N2912, the content row line by N2931, the ok buttons line by N2930 and the closeOnBack and show lines by N2824, all deferred without re-claim; the draft expected the row and buttons lines to defer to SLOT-X3 and SLOT-X1, but both are parked unported, so the real owners are N2931 and N2930. This slice claims the declaration, the accent image line and the text alignment line. The function sits between show_exception_text (504) and has_announcement (616) by Java order over the functions actually present, leaving the parked delegate at 530 unported.', 'Arc callee facts pinned: the Dialog constructor throws IllegalArgumentException for a null title before the initializer runs; Label.setText resolves a leading at-sign or dollar through bundle.get(key, raw) with the raw text as fallback and treats null as empty, for the title label, the text label and the ok button label alike; Pal.accent is ffd37f; Dialog.closeOnBack() delegates to closeOnBack with an empty callback, posting hide on escape or back before the callback runs, asymmetric with the synchronous ok hide. The align int is forwarded verbatim to both axes with no validation, there is no content margin, no fill-parent, no enter keyDown and no hidden listener in this body.', 'FREE-check at HEAD 900f74e6: java_method exact/prefix/bare 0-hit, declaration and two characteristic body literals 0-hit in exact_exprs, generic and shared dialog lines deferred to N2912, N2931, N2930 and N2824 without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2932 free in ledger/GOAL/registry/git log, ledger 2395 / registry 25220 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']



def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    decl = '    public void showText(String titleText, String text, int align){'
    image = '            cont.image().width(400f).pad(2).colspan(2).height(4f).color(Pal.accent);'
    add = '            cont.add(text).width(400f).wrap().get().setAlignment(align, align);'
    method_inputs = {
        'title_text': a('Variant', decl, 'Title String or null; null throws IllegalArgumentException in the Dialog constructor before any op, a leading at-sign or dollar resolves through the bundle with raw fallback.'),
        'text': a('Variant', add, 'Text String or null; null shows an empty label without throwing, a leading at-sign or dollar resolves through the bundle with raw fallback.'),
        'align': a('int', add, 'Align int forwarded verbatim to both setAlignment axes, unvalidated.'),
        'bundle_texts': a('Dictionary', add, 'Bundle texts by key for the title, text and ok button labels; missing keys fall back to the raw text.'),
        'event': a('String', decl, 'Descriptor event after show: none, ok hides synchronously, back posts the hide before the empty callback, enter does nothing.'),
        'show_throws': a('bool', decl, 'Whether the final show callee throws after the whole initializer ran; the dialog stays unshown.'),
    }
    method_outputs = {
        'ops': a('Array', decl, 'Ordered descriptor ops: dialog create, empty content row, accent image, row, add text, two-axis alignment, row, ok button, closeOnBack, show, then the event leg; empty when the title is null.'),
        'dialog': a('Dictionary', decl, 'Dialog descriptor with the given title, accent image, width 400 wrapped label, verbatim align on both axes, ok button 110 by 50 pad 4, no content margin, no fill-parent.'),
        'title': a('Variant', decl, 'Dialog title as given, null included.'),
        'title_display': a('String', decl, 'Resolved title display: at-sign or dollar bundle resolved with raw fallback, otherwise verbatim; empty when the title is null.'),
        'text_display': a('String', add, 'Text label display: null empty, at-sign or dollar bundle resolved with raw fallback, otherwise verbatim.'),
        'ok_display': a('String', decl, 'Ok button label display resolved from the bundle with raw fallback; empty when the title is null.'),
        'image_width': a('float', image, 'Accent image cell width, 400.'),
        'image_pad': a('int', image, 'Accent image pad, 2.'),
        'image_colspan': a('int', image, 'Accent image colspan, 2.'),
        'image_height': a('float', image, 'Accent image height, 4.'),
        'image_color': a('String', image, 'Accent image color, Pal.accent ffd37f.'),
        'label_width': a('float', add, 'Text label cell width, 400.'),
        'wrap': a('bool', add, 'Text label wraps, true.'),
        'label_align': a('int', add, 'Label alignment, the align argument verbatim.'),
        'line_align': a('int', add, 'Line alignment, the same align argument verbatim.'),
        'ok_size': a('Array', decl, 'Ok button size, 110 by 50.'),
        'ok_pad': a('int', decl, 'Ok button pad, 4.'),
        'shown': a('bool', decl, 'True once show completes; false when the title is null or show throws.'),
        'hidden': a('bool', decl, 'True only when the ok event hides synchronously.'),
        'hide_posted': a('bool', decl, 'True only when the back event posts the hide before the empty callback.'),
        'enter_closes': a('bool', decl, 'Always false: this body registers no enter key handler.'),
        'hidden_listener_registered': a('bool', decl, 'Always false: this body registers no hidden listener.'),
        'fill_parent': a('bool', decl, 'Always false: this body never sets fill-parent.'),
        'cont_margin_set': a('bool', decl, 'Always false: this body never sets a content margin.'),
        'bundle_lookups': a('Array', add, 'Bundle keys looked up in order: the title key when prefixed, the text key when prefixed, then ok; empty when the title is null.'),
        'thrown_error': a('Variant', decl, 'illegal_argument for a null title, callee_throw when show throws, else null.'),
        'thrown_stage': a('Variant', decl, 'dialog_create for a null title, show for the throwing show, else null.'),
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
        ('N2932', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2932', {})
    source_symbols.upsert_source_slice(GODOT, 'N2932', dict(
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
