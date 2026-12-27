"""UI.hideFollowUpMenu register (N2913, C8-49 SLOT-B1, canonical-only). Descriptor frame: the follow-up menu IntMap is a map descriptor input and the dialog a token. An absent id is an absolute no-op, no remove and no hide. A present id is removed from the map before hide runs on the removed dialog, so a null value throws after the removal and a throwing hide leaves the entry already gone; other entries are kept and the input map is never mutated. FREE-check at HEAD ec290616: java_method exact/prefix/bare 0-hit for all four B1 methods, characteristic body literals and declarations 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2913 free in ledger/GOAL/registry, ledger 2376 / registry 24306 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 127."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIHideFollowUpMenuProof'
OWNER = 'SourceUIState.source_ui_hide_follow_up_menu_state'
PREFIX = 'source_ui_hide_follow_up_menu_state'
TESTS = ['test_c08_ui_hide_follow_up_menu_registration', 'test_all_c08_ui_hide_follow_up_menu_input_evidence_is_exact', 'test_ui_hide_follow_up_menu_state', 'test_reference_graph_and_actual_c08_ui_hide_follow_up_menu']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['    public void hideFollowUpMenu(int menuId) {', '        if(!followUpMenus.containsKey(menuId)) return;', '        followUpMenus.remove(menuId).hide();']
JAVA_METHOD = 'UI.hideFollowUpMenu(int)'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.hideFollowUpMenu(int) Windows Godot proof -- debt in GOAL.md section 5: the N2913 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: followUpMenus is an IntMap descriptor input, dialogs are tokens, hide is an op descriptor with a throw flag. Owned generic lines not re-claimed: the closing brace line.', 'FREE-check at HEAD ec290616: java_method exact/prefix/bare 0-hit for all four B1 methods, characteristic body literals and declarations 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2913 free in ledger/GOAL/registry, ledger 2376 / registry 24306 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'menu_id': a('int', '    public void hideFollowUpMenu(int menuId) {', 'Menu id looked up in the map, negative and zero ids ordinary keys.'),
        'follow_up_menus': a('Dictionary', '        if(!followUpMenus.containsKey(menuId)) return;', 'Follow-up menu map by id to dialog token or null; the input itself never mutated.'),
        'hide_throws': a('bool', '        followUpMenus.remove(menuId).hide();', 'Whether the dialog hide throws, after the entry is already removed.'),
    }
    method_outputs = {
        'ops': a('Array', '        followUpMenus.remove(menuId).hide();', 'Ordered descriptor ops: contains_key always, then remove and hide only when present.'),
        'menus': a('Dictionary', '        followUpMenus.remove(menuId).hide();', 'Map after the call, the entry gone whenever it was present, even on a null value or throwing hide.'),
        'present': a('bool', '        if(!followUpMenus.containsKey(menuId)) return;', 'Whether the id was in the map; absent is an absolute no-op.'),
        'removed': a('bool', '        followUpMenus.remove(menuId).hide();', 'True when the entry was removed, before hide runs.'),
        'hide_called': a('bool', '        followUpMenus.remove(menuId).hide();', 'True when hide is invoked on the removed dialog, including the null and throwing attempts.'),
        'hidden': a('bool', '        followUpMenus.remove(menuId).hide();', 'True only when hide returns normally.'),
        'thrown_error': a('Variant', '        followUpMenus.remove(menuId).hide();', 'NullPointerException for a null value, hide_throw token for a throwing hide, else null.'),
        'thrown_stage': a('Variant', '        followUpMenus.remove(menuId).hide();', 'hide when the throw happens, else null; the entry is already removed either way.'),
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
        ('N2913', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2913', {})
    source_symbols.upsert_source_slice(GODOT, 'N2913', dict(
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
