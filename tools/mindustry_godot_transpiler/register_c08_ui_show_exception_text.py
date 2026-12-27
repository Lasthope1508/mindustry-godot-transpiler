"""UI.showException(String, Throwable) register (N2931, C8-53 SLOT-X4, canonical-only). Presentation-descriptor frame (main-thread confirmed precedent): the Dialog anonymous initializer is an ordered ops descriptor, Strings.getFinalMessage and neatError are callee results, and no real dialog is built. A null loading fragment returns absolutely before text or the throwable are read; otherwise the fragment hides before the dialog is created, and a hide throw builds nothing. The final cause message is read first in the initializer, so a null throwable throws there after the hide; then fill-parent, margin 15, the error title and scarlet image at colspan 2, and the composed text row. An at-sign text resolves through bundle get with the marked missing-key form and no raw fallback, unlike label resolution, a bare at-sign gives the empty-key marked form, a null text throws at startsWith mid-initializer, and a non-null message appends the lightgray suffix while a null message appends nothing. The collapser starts collapsed with its pane and neat error built in the constructor; details is a 180 by 50 toggle checked when expanded, ok is 110 by 50 with no pad and hides synchronously, back posts the hide before the empty callback, and there is no enter handler. FREE-check at HEAD 5ffab9bc: java_method exact/prefix/bare 0-hit with the one-argument delegate parked unported, declaration and nine characteristic body literals 0-hit in exact_exprs including cont.row claimed here because SLOT-X3 is parked unported, the fragment hide line owned by N2794 and the generic dialog open, fill-parent, margin, scarlet image, closeOnBack and show lines owned by N2824, all deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2931 free in ledger/GOAL/registry/git log, ledger 2394 / registry 25178 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIShowExceptionTextProof'
OWNER = 'SourceUIState.source_ui_show_exception_text_state'
PREFIX = 'source_ui_show_exception_text_state'
TESTS = ['test_c08_ui_show_exception_text_registration', 'test_all_c08_ui_show_exception_text_input_evidence_is_exact', 'test_ui_show_exception_text_state', 'test_reference_graph_and_actual_c08_ui_show_exception_text']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['    public void showException(String text, Throwable exc){', '        if(loadfrag == null) return;', '            String message = Strings.getFinalMessage(exc);', '            cont.add("@error.title").colspan(2);', '            cont.row();', '            cont.add((text.startsWith("@") ? Core.bundle.get(text.substring(1)) : text) + (message == null ? "" : "\\n[lightgray](" + message + ")")).colspan(2).wrap().growX().center().get().setAlignment(Align.center);', '            Collapser col = new Collapser(base -> base.pane(t -> t.margin(14f).add(Strings.neatError(exc)).color(Color.lightGray).left()), true);', '            cont.button("@details", Styles.togglet, col::toggle).size(180f, 50f).checked(b -> !col.isCollapsed()).fillX().right();', '            cont.button("@ok", this::hide).size(110, 50).fillX().left();', '            cont.add(col).colspan(2).pad(2);']
JAVA_METHOD = 'UI.showException(String, Throwable)'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.showException(String, Throwable) Windows Godot proof -- debt in GOAL.md section 5: the N2931 proof runs headless on Linux here and waits for a Windows Godot run.', 'Presentation-descriptor frame (main-thread confirmed precedent): the Dialog initializer is an ordered ops descriptor and getFinalMessage/neatError are callee results. The fragment hide line is owned by N2794 and the generic dialog open, fill-parent, margin 15, scarlet image colspan, closeOnBack and show lines are owned by N2824, all deferred without re-claim; cont.row is exact here because SLOT-X3 showErrorMessage is parked unported, a deviation from the draft which expected X3 to claim it. The function sits between show_startup_info (476) and has_announcement (616) by Java order over the functions actually present, leaving the parked gaps before it; the one-argument delegate at 500 is not ported.', 'Arc callee facts pinned: Strings.getFinalMessage returns the last non-null message along the cause chain and throws on a null throwable at getMessage; I18NBundle.get returns the key surrounded by triple question marks when missing, so explicit at-sign resolution has no raw fallback and a bare at-sign yields six question marks; Collapser cons runs in the constructor after the table is added, toggle flips collapsed, and the details checked supplier reads the negation of collapsed. Label display of the composed text still resolves a leading at-sign or dollar with raw fallback.', 'FREE-check at HEAD 5ffab9bc: java_method exact/prefix/bare 0-hit, declaration and nine characteristic body literals 0-hit in exact_exprs, owned generic lines deferred to N2794/N2824 without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2931 free in ledger/GOAL/registry/git log, ledger 2394 / registry 25178 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']



def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'loadfrag_present': a('bool', '        if(loadfrag == null) return;', 'Whether the loading fragment exists; null is an absolute no-op before text or the throwable are read.'),
        'loadfrag_hide_throws': a('bool', '        loadfrag.hide();', 'Whether hiding the loading fragment throws before the dialog is created.'),
        'text': a('Variant', '            cont.add((text.startsWith("@") ? Core.bundle.get(text.substring(1)) : text) + (message == null ? "" : "\\n[lightgray](" + message + ")")).colspan(2).wrap().growX().center().get().setAlignment(Align.center);', 'Text String or null; null throws at startsWith mid-initializer, an at-sign prefix resolves through bundle get with the marked missing-key form.'),
        'exc_present': a('bool', '            String message = Strings.getFinalMessage(exc);', 'Whether the throwable exists; null throws in getFinalMessage after the fragment hid and the dialog was created.'),
        'exc_messages': a('Array', '            String message = Strings.getFinalMessage(exc);', 'Cause-chain messages in order, nulls allowed; the final message is the last non-null entry.'),
        'neat_error': a('String', '            Collapser col = new Collapser(base -> base.pane(t -> t.margin(14f).add(Strings.neatError(exc)).color(Color.lightGray).left()), true);', 'Neat error callee result computed when the collapser pane is built in the constructor.'),
        'bundle_texts': a('Dictionary', '            cont.add((text.startsWith("@") ? Core.bundle.get(text.substring(1)) : text) + (message == null ? "" : "\\n[lightgray](" + message + ")")).colspan(2).wrap().growX().center().get().setAlignment(Align.center);', 'Bundle texts by key for the error title, explicit text lookup and button labels.'),
        'event': a('String', '            cont.button("@ok", this::hide).size(110, 50).fillX().left();', 'Descriptor event after show: none, ok hides synchronously, back posts the hide, details toggles the collapser, enter does nothing.'),
        'show_throws': a('bool', '    public void showException(String text, Throwable exc){', 'Whether the final show callee throws after the whole initializer ran; the dialog stays unshown.'),
    }
    method_outputs = {
        'ops': a('Array', '        if(loadfrag == null) return;', 'Ordered descriptor ops from fragment hide through dialog build and show, then the event leg.'),
        'dialog': a('Dictionary', '    public void showException(String text, Throwable exc){', 'Dialog descriptor, empty when the guard returns or construction stops early.'),
        'message': a('Variant', '            String message = Strings.getFinalMessage(exc);', 'Final cause message, the last non-null chain entry, or null.'),
        'composed_text': a('Variant', '            cont.add((text.startsWith("@") ? Core.bundle.get(text.substring(1)) : text) + (message == null ? "" : "\\n[lightgray](" + message + ")")).colspan(2).wrap().growX().center().get().setAlignment(Align.center);', 'Composed text after explicit bundle resolution and the lightgray message suffix.'),
        'text_display': a('Variant', '            cont.add((text.startsWith("@") ? Core.bundle.get(text.substring(1)) : text) + (message == null ? "" : "\\n[lightgray](" + message + ")")).colspan(2).wrap().growX().center().get().setAlignment(Align.center);', 'Label display of the composed text, resolving a leading at-sign or dollar with raw fallback.'),
        'error_title_display': a('Variant', '            cont.add("@error.title").colspan(2);', 'Error title label display resolved from the bundle with raw fallback.'),
        'details_display': a('Variant', '            cont.button("@details", Styles.togglet, col::toggle).size(180f, 50f).checked(b -> !col.isCollapsed()).fillX().right();', 'Details button label display resolved from the bundle with raw fallback.'),
        'ok_display': a('Variant', '            cont.button("@ok", this::hide).size(110, 50).fillX().left();', 'Ok button label display resolved from the bundle with raw fallback.'),
        'fill_parent': a('bool', '    public void showException(String text, Throwable exc){', 'True once the initializer sets fill-parent.'),
        'cont_margin': a('int', '    public void showException(String text, Throwable exc){', 'Content margin, 15 once built.'),
        'image_width': a('float', '    public void showException(String text, Throwable exc){', 'Scarlet image width, 300.'),
        'image_pad': a('int', '    public void showException(String text, Throwable exc){', 'Scarlet image pad, 2.'),
        'image_colspan': a('int', '    public void showException(String text, Throwable exc){', 'Scarlet image colspan, 2.'),
        'image_height': a('float', '    public void showException(String text, Throwable exc){', 'Scarlet image height, 4.'),
        'image_color': a('Variant', '    public void showException(String text, Throwable exc){', 'Scarlet image color name.'),
        'text_colspan': a('int', '            cont.add((text.startsWith("@") ? Core.bundle.get(text.substring(1)) : text) + (message == null ? "" : "\\n[lightgray](" + message + ")")).colspan(2).wrap().growX().center().get().setAlignment(Align.center);', 'Composed text colspan, 2.'),
        'wrap': a('bool', '            cont.add((text.startsWith("@") ? Core.bundle.get(text.substring(1)) : text) + (message == null ? "" : "\\n[lightgray](" + message + ")")).colspan(2).wrap().growX().center().get().setAlignment(Align.center);', 'Composed text wraps, true.'),
        'grow_x': a('bool', '            cont.add((text.startsWith("@") ? Core.bundle.get(text.substring(1)) : text) + (message == null ? "" : "\\n[lightgray](" + message + ")")).colspan(2).wrap().growX().center().get().setAlignment(Align.center);', 'Composed text grows horizontally, true.'),
        'label_align': a('int', '            cont.add((text.startsWith("@") ? Core.bundle.get(text.substring(1)) : text) + (message == null ? "" : "\\n[lightgray](" + message + ")")).colspan(2).wrap().growX().center().get().setAlignment(Align.center);', 'Composed text alignment, Align.center = 1.'),
        'collapser_collapsed': a('bool', '            Collapser col = new Collapser(base -> base.pane(t -> t.margin(14f).add(Strings.neatError(exc)).color(Color.lightGray).left()), true);', 'Collapser collapsed state, true at build, false after a details toggle.'),
        'collapser_margin': a('float', '            Collapser col = new Collapser(base -> base.pane(t -> t.margin(14f).add(Strings.neatError(exc)).color(Color.lightGray).left()), true);', 'Collapser pane margin, 14.'),
        'collapser_text': a('Variant', '            Collapser col = new Collapser(base -> base.pane(t -> t.margin(14f).add(Strings.neatError(exc)).color(Color.lightGray).left()), true);', 'Neat error text placed in the collapser pane at construction.'),
        'collapser_color': a('Variant', '            Collapser col = new Collapser(base -> base.pane(t -> t.margin(14f).add(Strings.neatError(exc)).color(Color.lightGray).left()), true);', 'Collapser text color name, lightGray.'),
        'details_size': a('Array', '            cont.button("@details", Styles.togglet, col::toggle).size(180f, 50f).checked(b -> !col.isCollapsed()).fillX().right();', 'Details button size, 180 by 50 as floats.'),
        'details_checked': a('bool', '            cont.button("@details", Styles.togglet, col::toggle).size(180f, 50f).checked(b -> !col.isCollapsed()).fillX().right();', 'Details toggle checked state, the negation of collapsed.'),
        'ok_size': a('Array', '            cont.button("@ok", this::hide).size(110, 50).fillX().left();', 'Ok button size, 110 by 50.'),
        'ok_has_pad': a('bool', '            cont.button("@ok", this::hide).size(110, 50).fillX().left();', 'Always false: this ok button has no pad call.'),
        'shown': a('bool', '    public void showException(String text, Throwable exc){', 'True once show completes.'),
        'hidden': a('bool', '            cont.button("@ok", this::hide).size(110, 50).fillX().left();', 'True only when the ok event hides synchronously.'),
        'hide_posted': a('bool', '            cont.button("@ok", this::hide).size(110, 50).fillX().left();', 'True only when the back event posts the hide before the empty callback.'),
        'bundle_lookups': a('Array', '            cont.add((text.startsWith("@") ? Core.bundle.get(text.substring(1)) : text) + (message == null ? "" : "\\n[lightgray](" + message + ")")).colspan(2).wrap().growX().center().get().setAlignment(Align.center);', 'Bundle keys looked up in construction order.'),
        'thrown_error': a('Variant', '    public void showException(String text, Throwable exc){', 'callee_throw or NullPointerException for the throwing leg, else null.'),
        'thrown_stage': a('Variant', '    public void showException(String text, Throwable exc){', 'Throwing stage name, else null.'),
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
        ('N2931', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2931', {})
    source_symbols.upsert_source_slice(GODOT, 'N2931', dict(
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
