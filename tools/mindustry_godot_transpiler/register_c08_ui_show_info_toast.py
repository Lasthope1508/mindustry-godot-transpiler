"""UI.showInfoToast(String,float) register (N2927, C8-52 SLOT-X2, canonical-only). Presentation-descriptor frame (main-thread confirmed precedent): the scene find, table, update lambda, actions and scene add are ops descriptors. The shared head matches the fade body of N2926 verbatim: the coreinfo element is found first and the table is built touchable-disabled and fill-parent before the margin guard reads coreinfo, so a missing coreinfo throws after the table setup with no update lambda and no assignment; the guard short-circuits a hidden coreinfo away from the menu state, and the margin is the preferred height over the scale factor over two, float32 left to right and unclamped. The update lambda is registered before the actions and removes the table once the state is the menu, leaving the last announcement token in place with no parent. The actions delay nine tenths of the duration then fade out one tenth, two separate float32 products taken verbatim, negative, NaN and infinite included, then remove. The content nests one level: a black3 inner table with margin four holding the outline label, pad top ten on the outer cell; the label resolves a leading at-sign or dollar through the bundle with raw fallback and reads null as empty. The scene add runs before the last announcement assignment, so a throwing add keeps the old announcement, and a new toast overwrites it without removing the old toast; this is the only body of the C8-52 five that assigns it. FREE-check at HEAD c7a0065f: java_method exact/prefix/bare 0-hit, declaration and five characteristic body literals 0-hit in exact_exprs, the six shared head and scene-add lines already owned by N2926 and the generic lambda close already owned, both deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2927 free in ledger/GOAL/registry/git log, ledger 2390 / registry 25069 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIShowInfoToastProof'
OWNER = 'SourceUIState.source_ui_show_info_toast_state'
PREFIX = 'source_ui_show_info_toast_state'
TESTS = ['test_c08_ui_show_info_toast_registration', 'test_all_c08_ui_show_info_toast_input_evidence_is_exact', 'test_ui_show_info_toast_state', 'test_reference_graph_and_actual_c08_ui_show_info_toast']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['    public void showInfoToast(String info, float duration){', '        table.update(() -> {', '            if(state.isMenu()) table.remove();', '        table.actions(Actions.delay(duration * 0.9f), Actions.fadeOut(duration * 0.1f, Interp.fade), Actions.remove());', '        table.top().table(Styles.black3, t -> t.margin(4).add(info).style(Styles.outlineLabel)).padTop(10);', '        lastAnnouncement = table;']
JAVA_METHOD = 'UI.showInfoToast(String,float)'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.showInfoToast(String,float) Windows Godot proof -- debt in GOAL.md section 5: the N2927 proof runs headless on Linux here and waits for a Windows Godot run.', 'Presentation-descriptor frame (main-thread confirmed precedent): scene find, table, update lambda, actions and scene add are ops descriptors. Shared lines already owned by N2926 and not re-claimed here: the coreinfo find, table creation, touchable and fill-parent setup, the margin guard line and the scene add line; the generic lambda close line is already owned by earlier slices. This slice claims only the declaration, the update registration and its menu remove, the delay/fade/remove actions, the nested black3 content line and the last announcement assignment. The function sits between add_desc_tooltip (380) and has_announcement (616) by Java order over the functions actually present.', 'Arc callee facts pinned from upstream: Group.find returns null when no descendant carries the name; Scl.scl() is scl(1f), a callee result here; arc Label setText resolves a leading at-sign or dollar with raw fallback and reads null as empty. The delay and fade action frames after setup, table layout and the scene graph are not modeled beyond the update lambda removing the table in the menu while the announcement token stays parentless.', 'FREE-check at HEAD c7a0065f: java_method exact/prefix/bare 0-hit, declaration and five characteristic body literals 0-hit in exact_exprs, six shared lines owned by N2926 plus the generic lambda close deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2927 free in ledger/GOAL/registry/git log, ledger 2390 / registry 25069 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'info': a('Variant', '        table.top().table(Styles.black3, t -> t.margin(4).add(info).style(Styles.outlineLabel)).padTop(10);', 'Info String or null; null reads as empty in the label, a leading at-sign or dollar bundle-resolves with raw fallback.'),
        'duration': a('float', '        table.actions(Actions.delay(duration * 0.9f), Actions.fadeOut(duration * 0.1f, Interp.fade), Actions.remove());', 'Toast duration split into a nine-tenths delay and a one-tenth fade, each a separate float32 product, negative, NaN and infinite kept with no validation.'),
        'bundle_texts': a('Dictionary', '        table.top().table(Styles.black3, t -> t.margin(4).add(info).style(Styles.outlineLabel)).padTop(10);', 'Core.bundle callee results by key for the arc label resolution; a missing key falls back to the raw text.'),
        'cinfo': a('Variant', '        var cinfo = Core.scene.find("coreinfo");', 'Core.scene.find callee result: null when no coreinfo element exists, else a descriptor with visible and pref_height; null throws at the guard after the table setup, before the update lambda.'),
        'scl_factor': a('float', '        if(cinfo.visible && !state.isMenu()) table.marginTop(cinfo.getPrefHeight() / Scl.scl() / 2);', 'Scl.scl() callee result; zero reads infinite in the margin division, nothing is clamped.'),
        'is_menu': a('bool', '        if(cinfo.visible && !state.isMenu()) table.marginTop(cinfo.getPrefHeight() / Scl.scl() / 2);', 'Menu state at show time, read only when coreinfo is visible; in the menu no margin is applied.'),
        'last_announcement': a('Variant', '        lastAnnouncement = table;', 'Previous last announcement token or null; overwritten by the new table only after the scene add, the old toast never removed.'),
        'scene_add_throws': a('bool', '        Core.scene.add(table);', 'Whether the scene add callee throws; the assignment after it then never runs and the old announcement stays.'),
        'menu_at_update': a('bool', '            if(state.isMenu()) table.remove();', 'Menu state when the registered update lambda later runs; true removes the table, leaving the announcement token parentless.'),
    }
    method_outputs = {
        'ops': a('Array', '        lastAnnouncement = table;', 'Ordered descriptor ops: find coreinfo, table create, touchable, fill parent, optional margin top, update register, actions, top, inner table, scene add, last announcement assign, optional update remove; a missing coreinfo stops after the fill parent op.'),
        'table': a('Dictionary', '        Table table = new Table();', 'Table descriptor: touchable disabled, fill parent true, margin top value or null, black3 background, inner margin 4, raw and display info, outline label style, pad top 10, parent scene or null.'),
        'info_display': a('String', '        table.top().table(Styles.black3, t -> t.margin(4).add(info).style(Styles.outlineLabel)).padTop(10);', 'Label text after arc resolution, null reading as empty and a missing key falling back to the raw text.'),
        'duration': a('float', '        table.actions(Actions.delay(duration * 0.9f), Actions.fadeOut(duration * 0.1f, Interp.fade), Actions.remove());', 'Toast duration verbatim, negative, NaN and infinite kept.'),
        'delay_duration': a('float', '        table.actions(Actions.delay(duration * 0.9f), Actions.fadeOut(duration * 0.1f, Interp.fade), Actions.remove());', 'Delay leg, duration times nine tenths as its own float32 product.'),
        'fade_duration': a('float', '        table.actions(Actions.delay(duration * 0.9f), Actions.fadeOut(duration * 0.1f, Interp.fade), Actions.remove());', 'Fade leg, duration times one tenth as its own float32 product; the two legs need not sum back to the duration.'),
        'margin_top': a('Variant', '        if(cinfo.visible && !state.isMenu()) table.marginTop(cinfo.getPrefHeight() / Scl.scl() / 2);', 'Applied margin top, preferred height over scale over two in float32, or null when the guard skips it.'),
        'margin_applied': a('bool', '        if(cinfo.visible && !state.isMenu()) table.marginTop(cinfo.getPrefHeight() / Scl.scl() / 2);', 'True only when coreinfo is visible and the state is not the menu.'),
        'is_menu_read': a('bool', '        if(cinfo.visible && !state.isMenu()) table.marginTop(cinfo.getPrefHeight() / Scl.scl() / 2);', 'True when the guard reaches the menu test, false when a hidden or missing coreinfo short-circuits it.'),
        'update_registered': a('bool', '        table.update(() -> {', 'True once the update lambda is registered before the actions; false when a missing coreinfo throws at the guard.'),
        'table_removed_by_update': a('bool', '            if(state.isMenu()) table.remove();', 'True when the update lambda later runs in the menu and removes the table; the announcement token stays, parentless.'),
        'added_to_scene': a('bool', '        Core.scene.add(table);', 'True once the scene add runs; false when a missing coreinfo throws at the guard or the add itself throws.'),
        'last_announcement': a('Variant', '        lastAnnouncement = table;', 'The new table after a successful scene add, else the previous announcement unchanged.'),
        'last_announcement_assigned': a('bool', '        lastAnnouncement = table;', 'True only when the assignment after the scene add runs, unlike the fade body that assigns nothing.'),
        'old_toast_removed': a('bool', '        lastAnnouncement = table;', 'Always false: overwriting the announcement never removes the old toast.'),
        'thrown_error': a('Variant', '        if(cinfo.visible && !state.isMenu()) table.marginTop(cinfo.getPrefHeight() / Scl.scl() / 2);', 'NullPointerException for a missing coreinfo at the guard, callee_throw for a throwing scene add, else null.'),
        'thrown_stage': a('Variant', '        if(cinfo.visible && !state.isMenu()) table.marginTop(cinfo.getPrefHeight() / Scl.scl() / 2);', 'cinfo_visible when the guard throws, scene_add when the add throws, else null.'),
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
        ('N2927', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2927', {})
    source_symbols.upsert_source_slice(GODOT, 'N2927', dict(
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
