"""UI.showInfoPopup(String,String,float,int,int,int,int,int) register (N2928, C8-52 SLOT-X3, canonical-only). Presentation-descriptor frame (main-thread confirmed precedent): the popups ObjectMap, table, update lambda, actions and scene add are ops descriptors. Two legs by info null. The delete leg removes by id first and only then removes the returned table, returning without creating anything; a null id there throws NullPointerException because arc ObjectMap.remove reads key.hashCode() on its first line, while a missing id removes nothing cleanly. The show leg creates the table first, and only for a non-null id puts it into the map before removing the replaced old table, so the map is never empty between; a null id registers nothing and anonymous popups stack undeletable by the delete leg. Setup then runs fill-parent before touchable disabled, the reverse of the fade and toast heads, registers the update lambda, and queues delay, remove and a run that removes the id from the map. Both the update lambda in the menu and the expiry run remove by id, not by identity, so a replaced old popup firing late evicts the newer mapping under the same id. Content aligns by the raw arc Align int, nests a black3 inner table with margin four holding the outline label, and pads top, left, bottom, right in parameter order; duration enters the delay verbatim, negative and NaN included, and the label bundle-resolves a leading at-sign or dollar with raw fallback. The scene add runs last, so a throwing add leaves the map holding the new table with the old already removed. FREE-check at HEAD 65c4ecdd: java_method exact/prefix/bare 0-hit, declaration and eleven characteristic body literals 0-hit in exact_exprs, the table creation, fill-parent, touchable and scene-add lines already owned by N2926, the update registration line already owned by N2927 and the generic return and lambda-close lines already owned, all deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2928 free in ledger/GOAL/registry/git log, ledger 2391 / registry 25095 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIShowInfoPopupProof'
OWNER = 'SourceUIState.source_ui_show_info_popup_state'
PREFIX = 'source_ui_show_info_popup_state'
TESTS = ['test_c08_ui_show_info_popup_registration', 'test_all_c08_ui_show_info_popup_input_evidence_is_exact', 'test_ui_show_info_popup_state', 'test_reference_graph_and_actual_c08_ui_show_info_popup']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['    public void showInfoPopup(@Nullable String info, @Nullable String id, float duration, int align, int top, int left, int bottom, int right){', '        if(info == null){ // null info allows deletion of old popups provided they have ids', '            var table = popups.remove(id);', '            if(table != null) table.remove();', '        if(id != null){', '            Table old = popups.put(id, table);', '            if(old != null) old.remove();', '            if(state.isMenu()){', '                table.remove();', '                if(id != null) popups.remove(id);', '        table.actions(Actions.delay(duration), Actions.remove(), Actions.run(() -> { if(id != null) popups.remove(id); }));', '        table.align(align).table(Styles.black3, t -> t.margin(4).add(info).style(Styles.outlineLabel)).pad(top, left, bottom, right);']
JAVA_METHOD = 'UI.showInfoPopup(String,String,float,int,int,int,int,int)'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.showInfoPopup(String,String,float,int,int,int,int,int) Windows Godot proof -- debt in GOAL.md section 5: the N2928 proof runs headless on Linux here and waits for a Windows Godot run.', 'Presentation-descriptor frame (main-thread confirmed precedent): the popups map, table, update lambda, actions and scene add are ops descriptors. Shared lines already owned and not re-claimed here: table creation, fill-parent, touchable and scene add by N2926, the update registration line by N2927, and the generic return and lambda-close lines by earlier slices. This slice claims only the declaration, the delete leg, the id guard with put-before-old-remove, the update lambda menu body, the delay/remove/run actions and the align/black3/pad content line. The function sits between show_info_toast (399) and has_announcement (616) by Java order over the functions actually present.', 'Arc callee facts pinned from upstream: ObjectMap.remove reads key.hashCode() first, so a null id in the delete leg throws NullPointerException before any map change, while put is only reached under the non-null id guard; arc Label setText resolves a leading at-sign or dollar with raw fallback. The delay frame after setup, table layout and the scene graph are not modeled beyond the update lambda and expiry run removing by id, evicting a newer mapping when a replaced popup fires late.', 'FREE-check at HEAD 65c4ecdd: java_method exact/prefix/bare 0-hit, declaration and eleven characteristic body literals 0-hit in exact_exprs, four shared lines owned by N2926, the update line owned by N2927 and two generic lines deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2928 free in ledger/GOAL/registry/git log, ledger 2391 / registry 25095 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'info': a('Variant', '        if(info == null){ // null info allows deletion of old popups provided they have ids', 'Info String or null; null selects the delete leg, non-null shows with arc label bundle resolution and raw fallback.'),
        'id': a('Variant', '            var table = popups.remove(id);', 'Popup id String or null; null throws in the delete leg through ObjectMap.remove, and registers nothing in the show leg.'),
        'duration': a('float', '        table.actions(Actions.delay(duration), Actions.remove(), Actions.run(() -> { if(id != null) popups.remove(id); }));', 'Delay duration verbatim, negative and NaN kept with no validation.'),
        'align': a('int', '        table.align(align).table(Styles.black3, t -> t.margin(4).add(info).style(Styles.outlineLabel)).pad(top, left, bottom, right);', 'Raw arc Align int forwarded to table.align with no validation.'),
        'top': a('int', '        table.align(align).table(Styles.black3, t -> t.margin(4).add(info).style(Styles.outlineLabel)).pad(top, left, bottom, right);', 'Top pad, first of the pad order top, left, bottom, right.'),
        'left': a('int', '        table.align(align).table(Styles.black3, t -> t.margin(4).add(info).style(Styles.outlineLabel)).pad(top, left, bottom, right);', 'Left pad, second of the pad order.'),
        'bottom': a('int', '        table.align(align).table(Styles.black3, t -> t.margin(4).add(info).style(Styles.outlineLabel)).pad(top, left, bottom, right);', 'Bottom pad, third of the pad order.'),
        'right': a('int', '        table.align(align).table(Styles.black3, t -> t.margin(4).add(info).style(Styles.outlineLabel)).pad(top, left, bottom, right);', 'Right pad, last of the pad order.'),
        'bundle_texts': a('Dictionary', '        table.align(align).table(Styles.black3, t -> t.margin(4).add(info).style(Styles.outlineLabel)).pad(top, left, bottom, right);', 'Core.bundle callee results by key for the arc label resolution; a missing key falls back to the raw text.'),
        'popups': a('Dictionary', '            Table old = popups.put(id, table);', 'Popups ObjectMap descriptor by id before the call; copied, never mutated in place, other ids kept.'),
        'scene_add_throws': a('bool', '        Core.scene.add(table);', 'Whether the scene add callee throws; the map already holds the new table and the old is already removed.'),
        'menu_at_update': a('bool', '            if(state.isMenu()){', 'Menu state when the registered update lambda later runs; true removes the table and then the id mapping.'),
        'actions_expired': a('bool', '        table.actions(Actions.delay(duration), Actions.remove(), Actions.run(() -> { if(id != null) popups.remove(id); }));', 'Whether the queued actions later expire; the remove action drops the table and the run removes the id mapping.'),
        'replaced_before_event': a('bool', '            Table old = popups.put(id, table);', 'Whether a newer popup replaced this id mapping before the update or expiry event; the old lambda then evicts the newer mapping by id.'),
    }
    method_outputs = {
        'ops': a('Array', '        table.actions(Actions.delay(duration), Actions.remove(), Actions.run(() -> { if(id != null) popups.remove(id); }));', 'Ordered descriptor ops: delete leg popups remove then optional table remove; show leg table create, optional popups put and old remove, fill parent, touchable, update register, actions, align, inner table, scene add, then optional update and expiry removals.'),
        'table': a('Variant', '        Table table = new Table();', 'New table descriptor in the show leg, null in the delete leg: fill parent true, touchable disabled, black3 background, inner margin 4, raw and display info, outline label style, align, pad, parent scene or null.'),
        'info_display': a('String', '        table.align(align).table(Styles.black3, t -> t.margin(4).add(info).style(Styles.outlineLabel)).pad(top, left, bottom, right);', 'Label text after arc resolution in the show leg, empty in the delete leg.'),
        'duration': a('float', '        table.actions(Actions.delay(duration), Actions.remove(), Actions.run(() -> { if(id != null) popups.remove(id); }));', 'Delay duration verbatim, negative and NaN kept.'),
        'align': a('int', '        table.align(align).table(Styles.black3, t -> t.margin(4).add(info).style(Styles.outlineLabel)).pad(top, left, bottom, right);', 'Align int verbatim, unvalidated.'),
        'pad': a('Array', '        table.align(align).table(Styles.black3, t -> t.margin(4).add(info).style(Styles.outlineLabel)).pad(top, left, bottom, right);', 'Pad values in top, left, bottom, right parameter order.'),
        'popups': a('Dictionary', '            Table old = popups.put(id, table);', 'Popups map after the call and any modeled event: put before old remove, delete and event removals by id, other ids kept.'),
        'popup_registered': a('bool', '        if(id != null){', 'True only when the show leg puts the new table under a non-null id.'),
        'old_table_removed': a('bool', '            if(old != null) old.remove();', 'True when a replaced old table existed under the id and was removed after the put.'),
        'deleted_table': a('Variant', '            var table = popups.remove(id);', 'Table returned by the delete leg map removal, or null when missing, in the show leg, or when a null id throws.'),
        'deleted_table_removed': a('bool', '            if(table != null) table.remove();', 'True only when the delete leg found a table and removed it from the scene.'),
        'update_registered': a('bool', '        table.update(() -> {', 'True in the show leg once the update lambda is registered, false in the delete leg.'),
        'table_removed_by_update': a('bool', '                table.remove();', 'True when the update lambda later runs in the menu and removes the table.'),
        'mapping_evicted_by_update': a('bool', '                if(id != null) popups.remove(id);', 'True when the menu update removes an id mapping, its own or a newer replacement.'),
        'table_removed_by_actions': a('bool', '        table.actions(Actions.delay(duration), Actions.remove(), Actions.run(() -> { if(id != null) popups.remove(id); }));', 'True when the queued remove action later expires and drops the table.'),
        'mapping_evicted_by_run': a('bool', '        table.actions(Actions.delay(duration), Actions.remove(), Actions.run(() -> { if(id != null) popups.remove(id); }));', 'True when the expiry run removes an id mapping, its own or a newer replacement.'),
        'newer_mapping_evicted': a('bool', '                if(id != null) popups.remove(id);', 'True when a replaced old popup fires late and evicts the newer mapping by id, the remove-by-id trap.'),
        'added_to_scene': a('bool', '        Core.scene.add(table);', 'True once the scene add runs; false in the delete leg or when the add throws.'),
        'thrown_error': a('Variant', '            var table = popups.remove(id);', 'NullPointerException for a null id in the delete leg, callee_throw for a throwing scene add, else null.'),
        'thrown_stage': a('Variant', '            var table = popups.remove(id);', 'popups_remove_null_id when the delete leg throws, scene_add when the add throws, else null.'),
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
        ('N2928', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2928', {})
    source_symbols.upsert_source_slice(GODOT, 'N2928', dict(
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
