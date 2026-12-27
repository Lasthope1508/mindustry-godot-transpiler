"""UI.updateMargins register (N2913, C8-49 SLOT-B1, canonical-only). Descriptor frame (main-thread confirmed precedent): scene margins are a state descriptor, graphics and settings are callee inputs, no real scene is built. Safe insets are read first and the scaled edge padding second, both before any margin assignment, so a callee throw leaves every margin untouched; the padding cast truncates toward zero and negative padding subtracts. The four margins are then overwritten from the insets in left, right, top, bottom order, a null or short insets array throwing after the assignments already made, extra elements ignored. Only after the overwrite does strict portrait (height greater than width) add the padding to top and bottom, square and landscape adding it to left and right, so a repeat call resets from the insets instead of accumulating. FREE-check at HEAD ec290616: java_method exact/prefix/bare 0-hit for all four B1 methods, characteristic body literals and declarations 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2913 free in ledger/GOAL/registry, ledger 2376 / registry 24306 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 127."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIUpdateMarginsProof'
OWNER = 'SourceUIState.source_ui_update_margins_state'
PREFIX = 'source_ui_update_margins_state'
TESTS = ['test_c08_ui_update_margins_registration', 'test_all_c08_ui_update_margins_input_evidence_is_exact', 'test_ui_update_margins_state', 'test_reference_graph_and_actual_c08_ui_update_margins']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['    public void updateMargins(){', '        int[] insets = Core.graphics.getSafeInsets();', '        int customPadding = (int)Scl.scl(Core.settings.getInt("uiEdgePadding", 0));', '        Core.scene.marginLeft = insets[0];', '        Core.scene.marginRight = insets[1];', '        Core.scene.marginTop = insets[2];', '        Core.scene.marginBottom = insets[3];', '        if(Core.graphics.getHeight() > Core.graphics.getWidth()){', '            Core.scene.marginTop += customPadding;', '            Core.scene.marginBottom += customPadding;', '            Core.scene.marginLeft += customPadding;', '            Core.scene.marginRight += customPadding;']
JAVA_METHOD = 'UI.updateMargins()'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.updateMargins() Windows Godot proof -- debt in GOAL.md section 5: the N2913 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: scene margin state descriptor; insets, edge padding setting, Scl factor and graphics size are callee inputs, callee throws modeled by flags. Owned generic lines not re-claimed: the else brace and closing brace lines.', 'Arc callee facts pinned from upstream: Scl.scl(amount) multiplies by the current scale factor; the Java float to int cast truncates toward zero, saturates outside the int range and reads NaN as zero. Draft clarification: the insets read precedes the settings read, so an insets throw precedes any settings access.', 'FREE-check at HEAD ec290616: java_method exact/prefix/bare 0-hit for all four B1 methods, characteristic body literals and declarations 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2913 free in ledger/GOAL/registry, ledger 2376 / registry 24306 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'insets': a('Variant', '        int[] insets = Core.graphics.getSafeInsets();', 'Safe insets array or null, read before the settings. Null throws at the first index after the padding is computed; a short array assigns partially then throws; extra elements are ignored.'),
        'insets_throws': a('bool', '        int[] insets = Core.graphics.getSafeInsets();', 'Whether getSafeInsets throws, before the settings are read and before any margin changes.'),
        'edge_padding': a('int', '        int customPadding = (int)Scl.scl(Core.settings.getInt("uiEdgePadding", 0));', 'The uiEdgePadding setting value, default 0, scaled then cast to int truncating toward zero; negative values subtract from the margins.'),
        'scl_factor': a('float', '        int customPadding = (int)Scl.scl(Core.settings.getInt("uiEdgePadding", 0));', 'Arc Scl scale factor multiplied into the setting before the truncating cast, float32 product.'),
        'settings_throws': a('bool', '        int customPadding = (int)Scl.scl(Core.settings.getInt("uiEdgePadding", 0));', 'Whether the settings read throws, after the insets read and before any margin assignment.'),
        'width': a('int', '        if(Core.graphics.getHeight() > Core.graphics.getWidth()){', 'Graphics width, read after the height in the strict portrait test.'),
        'height': a('int', '        if(Core.graphics.getHeight() > Core.graphics.getWidth()){', 'Graphics height, read before the width; portrait is strict, a square screen takes the left and right leg.'),
        'margins': a('Dictionary', '        Core.scene.marginLeft = insets[0];', 'Scene margins before the call by left, right, top, bottom; overwritten from the insets, the input itself never mutated.'),
    }
    method_outputs = {
        'ops': a('Array', '        Core.scene.marginLeft = insets[0];', 'Ordered descriptor ops: get_safe_insets, settings_get_int, scl, the margin assignments made, get_height, get_width, then the two margin adds.'),
        'margins': a('Dictionary', '        Core.scene.marginBottom = insets[3];', 'Margins after the call, partial on a short insets throw and unchanged on a callee throw.'),
        'custom_padding': a('Variant', '        int customPadding = (int)Scl.scl(Core.settings.getInt("uiEdgePadding", 0));', 'Truncated scaled padding, negative kept; null when a callee throw precedes its computation.'),
        'portrait': a('Variant', '        if(Core.graphics.getHeight() > Core.graphics.getWidth()){', 'Strict height greater than width; null when a throw precedes the size read.'),
        'thrown_error': a('Variant', '        Core.scene.marginLeft = insets[0];', 'callee_throw, NullPointerException for null insets, ArrayIndexOutOfBoundsException for short insets, else null.'),
        'thrown_stage': a('Variant', '        Core.scene.marginLeft = insets[0];', 'Stage of the throw: get_safe_insets, settings_get_int or insets_index; null when nothing throws.'),
        'insets_read': a('bool', '        int[] insets = Core.graphics.getSafeInsets();', 'True once the insets read returns, before the settings read.'),
        'settings_read': a('bool', '        int customPadding = (int)Scl.scl(Core.settings.getInt("uiEdgePadding", 0));', 'True once the settings read returns and the padding is computed.'),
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
