"""UI.showLabel(String,int,float,float,float,int) register (N2929, C8-52 SLOT-X4, canonical-only). Entity/descriptor frame (main-thread confirmed precedent): the labels IntMap and the WorldLabel are map and entity descriptors, create/add/remove are ops and callee results, no real entity is built. Two legs by info null. The delete leg removes the label from the map first and only then calls remove on it, returning without creating anything; the int id has no null-key trap, a missing id removes nothing cleanly, and the map entry is already gone even when the label remove callee throws. The show leg reads labels.get(id, WorldLabel::create) with arc IntMap supplier semantics: a stored non-null label is reused as the same object, while an absent id or a stored null runs the supplier and puts its result, even a null result, which then throws NullPointerException at the first field assignment with the map already holding null. Exactly five fields are overwritten in order, x, y, text, flags and duration, so a reused label keeps its old fontSize, parent and z instead of resetting to the WorldLabelComp defaults. The flags int narrows through a Java byte cast and wraps, 256 to 0 and 128 to -128. Duration and position are stored verbatim, negative and NaN included; expiry semantics live in WorldLabelComp.update outside this body. The text is assigned straight to the field with no Label and no bundle resolution, so a leading at-sign stays literal, unlike the fade, toast and popup slices. The entity add runs last, so a throwing add leaves the map and all five fields already updated. FREE-check at HEAD 5e4d2304: java_method exact/prefix/bare 0-hit, declaration and ten characteristic body literals 0-hit in exact_exprs, the generic return line already owned and deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2929 free in ledger/GOAL/registry/git log, ledger 2392 / registry 25129 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIShowLabelProof'
OWNER = 'SourceUIState.source_ui_show_label_state'
PREFIX = 'source_ui_show_label_state'
TESTS = ['test_c08_ui_show_label_registration', 'test_all_c08_ui_show_label_input_evidence_is_exact', 'test_ui_show_label_state', 'test_reference_graph_and_actual_c08_ui_show_label']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['    public void showLabel(@Nullable String info, int id, float duration, float worldx, float worldy, int flags){', '        if(info == null){ // null info allows deletion of old labels provided they have ids', '            var label = labels.remove(id);', '            if(label != null) label.remove();', '        var label = labels.get(id, WorldLabel::create); // todo: pool?', '        label.x = worldx;', '        label.y = worldy;', '        label.text = info;', '        label.flags = (byte)flags; // flag | flag2 at call site turns it into an int so the flags param here has to be int or casting has to be done at every call site', '        label.duration = duration;', '        label.add();']
JAVA_METHOD = 'UI.showLabel(String,int,float,float,float,int)'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.showLabel(String,int,float,float,float,int) Windows Godot proof -- debt in GOAL.md section 5: the N2929 proof runs headless on Linux here and waits for a Windows Godot run.', 'Entity/descriptor frame (main-thread confirmed precedent): the labels IntMap and the WorldLabel are descriptors, create/add/remove are ops and callee results. The generic return line is already owned by earlier slices and deferred without re-claim; this slice claims the declaration, both legs, the supplier get, the five field assignments in order and the final add. The function sits between show_info_popup (415) and has_announcement (616) by Java order over the functions actually present.', 'Arc and upstream callee facts pinned: IntMap.get(id, supplier) returns a stored non-null value as-is, otherwise runs the supplier and puts its result even when null, so a stored null is overwritten and a null supplier result throws at label.x with null already in the map; IntMap.remove on an int id has no null-key trap. WorldLabelComp defaults are text sample text, fontSize 1, z Layer.playerName + 1 = 151, flags flagBackground|flagOutline = 3, parent null and duration 0, and a reused label keeps its old fontSize, parent and z because only x, y, text, flags and duration are overwritten. Expiry in WorldLabelComp.update, entity pooling and the draw path are outside this body and not modeled.', 'FREE-check at HEAD 5e4d2304: java_method exact/prefix/bare 0-hit, declaration and ten characteristic body literals 0-hit in exact_exprs, the generic return line deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2929 free in ledger/GOAL/registry/git log, ledger 2392 / registry 25129 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'info': a('Variant', '        if(info == null){ // null info allows deletion of old labels provided they have ids', 'Info String or null; null selects the delete leg, non-null is assigned straight to the text field with no bundle resolution.'),
        'id': a('int', '            var label = labels.remove(id);', 'Label id int key of the labels IntMap; no null-key trap in either leg.'),
        'duration': a('float', '        label.duration = duration;', 'Duration stored verbatim, negative, zero and NaN kept; expiry lives in WorldLabelComp.update outside this body.'),
        'worldx': a('float', '        label.x = worldx;', 'World x assigned verbatim to the label x field.'),
        'worldy': a('float', '        label.y = worldy;', 'World y assigned verbatim to the label y field.'),
        'flags': a('int', '        label.flags = (byte)flags; // flag | flag2 at call site turns it into an int so the flags param here has to be int or casting has to be done at every call site', 'Flags int narrowed through a Java byte cast with wrap, 256 to 0 and 128 to -128.'),
        'labels': a('Dictionary', '        var label = labels.get(id, WorldLabel::create); // todo: pool?', 'Labels IntMap descriptor by int id before the call; copied, never mutated in place, other ids kept.'),
        'created_label': a('Variant', '        var label = labels.get(id, WorldLabel::create); // todo: pool?', 'WorldLabel.create supplier result descriptor, used only when no non-null label is stored; a null result is put in the map and then throws at the x assignment.'),
        'label_remove_throws': a('bool', '            if(label != null) label.remove();', 'Whether the delete leg label remove callee throws; the map entry is already erased.'),
        'label_add_throws': a('bool', '        label.add();', 'Whether the final entity add callee throws; the map and all five fields are already updated.'),
    }
    method_outputs = {
        'ops': a('Array', '        label.add();', 'Ordered descriptor ops: delete leg labels remove then optional label remove; show leg labels get, optional create and put, the five field assignments in order, then label add.'),
        'label': a('Variant', '        var label = labels.get(id, WorldLabel::create); // todo: pool?', 'Label descriptor after the five assignments in the show leg, null in the delete leg or when the supplier result is null; fontSize, parent and z keep their previous values.'),
        'labels': a('Dictionary', '            var label = labels.remove(id);', 'Labels map after the call: delete removes the entry first, show puts only on the supplier leg, other ids kept.'),
        'label_created': a('bool', '        var label = labels.get(id, WorldLabel::create); // todo: pool?', 'True when the supplier ran because the id was absent or stored null.'),
        'label_reused': a('bool', '        var label = labels.get(id, WorldLabel::create); // todo: pool?', 'True when a stored non-null label was reused as the same object.'),
        'deleted_label': a('Variant', '            var label = labels.remove(id);', 'Label returned by the delete leg map removal, or null when missing or in the show leg.'),
        'deleted_label_removed': a('bool', '            if(label != null) label.remove();', 'True only when the delete leg found a label and its remove callee completed.'),
        'added': a('bool', '        label.add();', 'True once the final entity add completes; false in the delete leg or when the add throws.'),
        'flags_byte': a('int', '        label.flags = (byte)flags; // flag | flag2 at call site turns it into an int so the flags param here has to be int or casting has to be done at every call site', 'Flags after the Java byte narrowing wrap.'),
        'text': a('String', '        label.text = info;', 'Text assigned to the label verbatim in the show leg, empty in the delete leg; a leading at-sign stays literal.'),
        'duration': a('float', '        label.duration = duration;', 'Duration verbatim, negative and NaN kept.'),
        'thrown_error': a('Variant', '        label.x = worldx;', 'NullPointerException for a null supplier result, callee_throw for a throwing remove or add, else null.'),
        'thrown_stage': a('Variant', '        label.x = worldx;', 'label_x_assign, label_remove or label_add for the throwing stage, else null.'),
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
        ('N2929', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2929', {})
    source_symbols.upsert_source_slice(GODOT, 'N2929', dict(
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
