"""UI.showInfoFade(String,float) register (N2926, C8-52 SLOT-X1, canonical-only). Presentation-descriptor frame (main-thread confirmed precedent): the scene find, table, actions and scene add are ops descriptors. The coreinfo element is found first and the table is built touchable-disabled and fill-parent before the margin guard reads coreinfo, so a missing coreinfo throws after the table setup but before any action or scene add. The guard short-circuits: a hidden coreinfo never reads the menu state, and the margin is the preferred height over the scale factor over two, float32 left to right and unclamped, so a zero scale reads infinite and a negative preferred height keeps its sign. The fade-out then remove actions take the duration verbatim, negative and NaN included, with no validation. The info label resolves a leading at-sign or dollar through the bundle with raw fallback and reads null as empty, the body itself resolving nothing. No last announcement is assigned and no update lambda is registered, unlike the toast slot that follows, so the announcement state is untouched. The one-arg delegate at UI.java:365 stays unported, its stem reserved. FREE-check at HEAD 68cc3216: java_method exact/prefix/bare 0-hit, declaration and all eight body literals 0-hit in exact_exprs, registry stem and GD symbol 0-hit, planned files absent, N2926 free in ledger/GOAL/registry/git log, ledger 2389 / registry 25049 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIShowInfoFadeDurationProof'
OWNER = 'SourceUIState.source_ui_show_info_fade_duration_state'
PREFIX = 'source_ui_show_info_fade_duration_state'
TESTS = ['test_c08_ui_show_info_fade_duration_registration', 'test_all_c08_ui_show_info_fade_duration_input_evidence_is_exact', 'test_ui_show_info_fade_duration_state', 'test_reference_graph_and_actual_c08_ui_show_info_fade_duration']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['    public void showInfoFade(String info, float duration){', '        var cinfo = Core.scene.find("coreinfo");', '        Table table = new Table();', '        table.touchable = Touchable.disabled;', '        table.setFillParent(true);', '        if(cinfo.visible && !state.isMenu()) table.marginTop(cinfo.getPrefHeight() / Scl.scl() / 2);', '        table.actions(Actions.fadeOut(duration, Interp.fade), Actions.remove());', '        table.top().add(info).style(Styles.outlineLabel).padTop(10);', '        Core.scene.add(table);']
JAVA_METHOD = 'UI.showInfoFade(String,float)'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.showInfoFade(String,float) Windows Godot proof -- debt in GOAL.md section 5: the N2926 proof runs headless on Linux here and waits for a Windows Godot run.', 'Presentation-descriptor frame (main-thread confirmed precedent): scene find, table, actions and scene add are ops descriptors. The one-arg delegate showInfoFade(String) at UI.java:365-367 is not ported in this slice and its stem ui_show_info_fade stays reserved; this slice registers only the two-arg body. Insertion deviation from the C8-52 draft: the draft placed this function after a delegate function that does not exist in the GD home, so it sits between show_text_input (305) and add_desc_tooltip (380) by Java order over the functions actually present.', 'Arc callee facts pinned from upstream: Group.find returns null when no descendant carries the name; Scl.scl() is scl(1f), a callee result here; arc Label setText resolves a leading at-sign or dollar with raw fallback and reads null as empty. The fade action frames after setup, table layout and the scene graph are not modeled; no last announcement assignment and no update registration exist in this body to model.', 'FREE-check at HEAD 68cc3216: java_method exact/prefix/bare 0-hit, declaration and all eight body literals 0-hit in exact_exprs, registry stem and GD symbol 0-hit, planned files absent, N2926 free in ledger/GOAL/registry/git log, ledger 2389 / registry 25049 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'info': a('Variant', '        table.top().add(info).style(Styles.outlineLabel).padTop(10);', 'Info String or null; null reads as empty in the label, a leading at-sign or dollar bundle-resolves with raw fallback.'),
        'duration': a('float', '        table.actions(Actions.fadeOut(duration, Interp.fade), Actions.remove());', 'Fade duration verbatim into fadeOut, negative, zero and NaN kept with no validation.'),
        'bundle_texts': a('Dictionary', '        table.top().add(info).style(Styles.outlineLabel).padTop(10);', 'Core.bundle callee results by key for the arc label resolution; a missing key falls back to the raw text.'),
        'cinfo': a('Variant', '        var cinfo = Core.scene.find("coreinfo");', 'Core.scene.find callee result: null when no coreinfo element exists, else a descriptor with visible and pref_height; null throws at the guard after the table setup.'),
        'scl_factor': a('float', '        if(cinfo.visible && !state.isMenu()) table.marginTop(cinfo.getPrefHeight() / Scl.scl() / 2);', 'Scl.scl() callee result; zero reads infinite in the margin division, nothing is clamped.'),
        'is_menu': a('bool', '        if(cinfo.visible && !state.isMenu()) table.marginTop(cinfo.getPrefHeight() / Scl.scl() / 2);', 'Menu state, read only when coreinfo is visible; in the menu no margin is applied.'),
        'last_announcement': a('Variant', '    public void showInfoFade(String info, float duration){', 'Previous last announcement token or null, never assigned or removed by this body.'),
    }
    method_outputs = {
        'ops': a('Array', '        Core.scene.add(table);', 'Ordered descriptor ops: find coreinfo, table create, touchable, fill parent, optional margin top, actions, top, add text, scene add; a missing coreinfo stops after the fill parent op.'),
        'table': a('Dictionary', '        Table table = new Table();', 'Table descriptor: touchable disabled, fill parent true, margin top value or null, raw and display info, outline label style, pad top 10.'),
        'info_display': a('String', '        table.top().add(info).style(Styles.outlineLabel).padTop(10);', 'Label text after arc resolution, null reading as empty and a missing key falling back to the raw text.'),
        'duration': a('float', '        table.actions(Actions.fadeOut(duration, Interp.fade), Actions.remove());', 'Fade duration verbatim, negative and NaN kept.'),
        'margin_top': a('Variant', '        if(cinfo.visible && !state.isMenu()) table.marginTop(cinfo.getPrefHeight() / Scl.scl() / 2);', 'Applied margin top, preferred height over scale over two in float32, or null when the guard skips it.'),
        'margin_applied': a('bool', '        if(cinfo.visible && !state.isMenu()) table.marginTop(cinfo.getPrefHeight() / Scl.scl() / 2);', 'True only when coreinfo is visible and the state is not the menu.'),
        'is_menu_read': a('bool', '        if(cinfo.visible && !state.isMenu()) table.marginTop(cinfo.getPrefHeight() / Scl.scl() / 2);', 'True when the guard reaches the menu test, false when a hidden or missing coreinfo short-circuits it.'),
        'added_to_scene': a('bool', '        Core.scene.add(table);', 'True once the scene add runs last; false when a missing coreinfo throws at the guard.'),
        'last_announcement': a('Variant', '    public void showInfoFade(String info, float duration){', 'The previous announcement, unchanged: this body assigns nothing.'),
        'last_announcement_assigned': a('bool', '    public void showInfoFade(String info, float duration){', 'Always false, unlike the toast body that assigns after its scene add.'),
        'update_registered': a('bool', '    public void showInfoFade(String info, float duration){', 'Always false: no update lambda self-removes this table in the menu.'),
        'thrown_error': a('Variant', '        if(cinfo.visible && !state.isMenu()) table.marginTop(cinfo.getPrefHeight() / Scl.scl() / 2);', 'NullPointerException for a missing coreinfo at the guard, else null.'),
        'thrown_stage': a('Variant', '        if(cinfo.visible && !state.isMenu()) table.marginTop(cinfo.getPrefHeight() / Scl.scl() / 2);', 'cinfo_visible when the guard throws, else null.'),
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
        ('N2926', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2926', {})
    source_symbols.upsert_source_slice(GODOT, 'N2926', dict(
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
