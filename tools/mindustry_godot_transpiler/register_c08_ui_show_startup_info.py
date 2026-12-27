"""UI.showStartupInfo(String) register (N2930, C8-53 SLOT-X2, canonical-only). Presentation-descriptor frame (main-thread confirmed precedent): the Dialog anonymous initializer is an ordered ops descriptor, the info and ok labels resolve through the bundle as callee results, no real dialog is built. The empty title never touches the Dialog constructor null check, and the whole initializer runs before show: the content cell grows horizontally, the info label sits in a margin 15 content table at width 400 wrapped, and the one-argument setAlignment(Align.left) sets both labelAlign and lineAlign to 8 in arc Label, unlike the center pair of the parked dialogs before it. The ok button at 110 by 50 pad 4 hides synchronously, closeOnBack with no argument posts the hide on escape or back before running the empty callback, and there is no enter key handler, no hidden listener and no fill-parent, so enter does nothing. A null info does not throw: arc Label skips setText for null and shows empty; a leading at-sign or dollar resolves through the bundle with the raw text as fallback when the key is missing, and the ok button label resolves the same way. A throwing show leaves the initializer ops complete and the dialog unshown. FREE-check at HEAD 767055b5: java_method exact/prefix/bare 0-hit, declaration and the getCell, content and buttons literals 0-hit in exact_exprs and claimed here because SLOT-X1 is parked unported, the generic dialog open, closeOnBack and show lines already owned by N2824 and deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2930 free in ledger/GOAL/registry/git log, ledger 2393 / registry 25152 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIShowStartupInfoProof'
OWNER = 'SourceUIState.source_ui_show_startup_info_state'
PREFIX = 'source_ui_show_startup_info_state'
TESTS = ['test_c08_ui_show_startup_info_registration', 'test_all_c08_ui_show_startup_info_input_evidence_is_exact', 'test_ui_show_startup_info_state', 'test_reference_graph_and_actual_c08_ui_show_startup_info']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['    public void showStartupInfo(String info){', '            getCell(cont).growX();', '            cont.margin(15).add(info).width(400f).wrap().get().setAlignment(Align.left);', '            buttons.button("@ok", this::hide).size(110, 50).pad(4);']
JAVA_METHOD = 'UI.showStartupInfo(String)'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.showStartupInfo(String) Windows Godot proof -- debt in GOAL.md section 5: the N2930 proof runs headless on Linux here and waits for a Windows Godot run.', 'Presentation-descriptor frame (main-thread confirmed precedent): the Dialog initializer is an ordered ops descriptor and label bundle resolution is a callee result. The generic dialog open, closeOnBack and show lines are already owned by N2824 and deferred without re-claim; this slice claims the declaration, the getCell grow, the margin 15 width 400 wrap Align.left content line and the ok buttons line, which the draft expected to defer to SLOT-X1, but SLOT-X1 showInfoOnHidden is parked unported so they are exact here. The function sits between show_label (440) and has_announcement (616) by Java order over the functions actually present, leaving the parked 456 and 466 gap.', 'Arc callee facts pinned: Align.left is 8 and Label.setAlignment(int) forwards the same value to both labelAlign and lineAlign, so both axes read 8; Label.setText resolves a leading at-sign or dollar through bundle.get(key, raw) with the raw text as fallback and treats null as empty; Dialog.closeOnBack() delegates to closeOnBack with an empty callback, posting hide on escape or back before the callback runs, asymmetric with the synchronous ok hide. No enter keyDown, hidden listener or setFillParent exists in this body.', 'FREE-check at HEAD 767055b5: java_method exact/prefix/bare 0-hit, declaration and three characteristic body literals 0-hit in exact_exprs, generic dialog lines deferred to N2824 without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2930 free in ledger/GOAL/registry/git log, ledger 2393 / registry 25152 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']



def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'info': a('Variant', '            cont.margin(15).add(info).width(400f).wrap().get().setAlignment(Align.left);', 'Info String or null; null shows an empty label without throwing, a leading at-sign or dollar resolves through the bundle with raw fallback.'),
        'bundle_texts': a('Dictionary', '            cont.margin(15).add(info).width(400f).wrap().get().setAlignment(Align.left);', 'Bundle texts by key for the info label and the ok button label; missing keys fall back to the raw text.'),
        'event': a('String', '            buttons.button("@ok", this::hide).size(110, 50).pad(4);', 'Descriptor event after show: none, ok hides synchronously, back posts the hide before the empty callback, enter does nothing.'),
        'show_throws': a('bool', '    public void showStartupInfo(String info){', 'Whether the final show callee throws after the whole initializer ran; the dialog stays unshown.'),
    }
    method_outputs = {
        'ops': a('Array', '            getCell(cont).growX();', 'Ordered descriptor ops: dialog create, content cell grow, margin, add text, one-arg alignment, ok button, closeOnBack, show, then the event leg.'),
        'dialog': a('Dictionary', '    public void showStartupInfo(String info){', 'Dialog descriptor with empty title, margin 15 content, width 400 wrapped label, both alignments 8, ok button 110 by 50 pad 4, no fill-parent.'),
        'title': a('String', '    public void showStartupInfo(String info){', 'Dialog title, always the empty string in this body.'),
        'title_display': a('String', '    public void showStartupInfo(String info){', 'Resolved title display, empty.'),
        'info_display': a('String', '            cont.margin(15).add(info).width(400f).wrap().get().setAlignment(Align.left);', 'Info label display: null empty, at-sign or dollar bundle resolved with raw fallback, otherwise verbatim.'),
        'ok_display': a('String', '            buttons.button("@ok", this::hide).size(110, 50).pad(4);', 'Ok button label display resolved from the bundle with raw fallback.'),
        'cont_margin': a('int', '            cont.margin(15).add(info).width(400f).wrap().get().setAlignment(Align.left);', 'Content margin, 15 on all sides.'),
        'label_width': a('float', '            cont.margin(15).add(info).width(400f).wrap().get().setAlignment(Align.left);', 'Info label cell width, 400.'),
        'wrap': a('bool', '            cont.margin(15).add(info).width(400f).wrap().get().setAlignment(Align.left);', 'Info label wraps, true.'),
        'label_align': a('int', '            cont.margin(15).add(info).width(400f).wrap().get().setAlignment(Align.left);', 'Label alignment from the one-argument call, Align.left = 8.'),
        'line_align': a('int', '            cont.margin(15).add(info).width(400f).wrap().get().setAlignment(Align.left);', 'Line alignment from the same one-argument call, also 8.'),
        'ok_size': a('Array', '            buttons.button("@ok", this::hide).size(110, 50).pad(4);', 'Ok button size, 110 by 50.'),
        'ok_pad': a('int', '            buttons.button("@ok", this::hide).size(110, 50).pad(4);', 'Ok button pad, 4.'),
        'shown': a('bool', '    public void showStartupInfo(String info){', 'True once show completes; false when show throws.'),
        'hidden': a('bool', '            buttons.button("@ok", this::hide).size(110, 50).pad(4);', 'True only when the ok event hides synchronously.'),
        'hide_posted': a('bool', '            buttons.button("@ok", this::hide).size(110, 50).pad(4);', 'True only when the back event posts the hide before the empty callback.'),
        'enter_closes': a('bool', '            buttons.button("@ok", this::hide).size(110, 50).pad(4);', 'Always false: this body registers no enter key handler.'),
        'hidden_listener_registered': a('bool', '            buttons.button("@ok", this::hide).size(110, 50).pad(4);', 'Always false: this body registers no hidden listener.'),
        'fill_parent': a('bool', '            getCell(cont).growX();', 'Always false: this body never sets fill-parent.'),
        'bundle_lookups': a('Array', '            cont.margin(15).add(info).width(400f).wrap().get().setAlignment(Align.left);', 'Bundle keys looked up in order: the info key when prefixed, then ok.'),
        'thrown_error': a('Variant', '    public void showStartupInfo(String info){', 'callee_throw when show throws, else null.'),
        'thrown_stage': a('Variant', '    public void showStartupInfo(String info){', 'show for the throwing stage, else null.'),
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
        ('N2930', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2930', {})
    source_symbols.upsert_source_slice(GODOT, 'N2930', dict(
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
