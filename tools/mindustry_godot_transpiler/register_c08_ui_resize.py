"""UI.resize(int, int) register (N2941, C8-55 SLOT-C2, canonical-only). Descriptor scene/event frame (main-thread confirmed precedent): Core.scene presence, the scene resize and the ResizeEvent fire are descriptor ops, and updateMargins is the real GD callee from N2913 called directly, so its margins, custom padding, portrait flag and throws are callee results, not remodeled. A null scene returns at once: updateMargins, the scene resize and the event never run, whatever the other inputs say, and the input margins come back untouched. Otherwise updateMargins runs first and its throw (safe insets, settings, null or short insets) stops the method with the callee partial margins kept and neither the scene resize nor the event run. Then Core.scene.resize(width, height) takes both ints verbatim, negative, zero and int extremes included, with no clamping; a throwing resize skips the event. Last Events.fire(new ResizeEvent()) fires a fresh event of that class; arc fire runs listeners in registration order, so a throwing listener propagates after the fire started and later listeners are cut, pinned here as event_fired true with the throw recorded. The function sits between update_margins (250) and get_icon (278) by Java order, a separate insertion cluster from the menu trio. FREE-check at HEAD 3c1bb15d: java_method exact, prefix and bare 0-hit, declaration at this four-space site and the four characteristic body literals 0-hit in exact_exprs and claimed here (the eight-space declaration literal is owned by N2737 World.Context.resize and is not this site), the Override line owned by N2723 and the generic closing brace owned by earlier slices, both deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2941 free in ledger/GOAL/registry/git log, ledger 2404 / registry 25521 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIResizeProof'
OWNER = 'SourceUIState.source_ui_resize_state'
PREFIX = 'source_ui_resize_state'
TESTS = ['test_c08_ui_resize_registration', 'test_all_c08_ui_resize_input_evidence_is_exact', 'test_ui_resize_state', 'test_reference_graph_and_actual_c08_ui_resize']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['    public void resize(int width, int height){', '        if(Core.scene == null) return;', '        updateMargins();', '        Core.scene.resize(width, height);', '        Events.fire(new ResizeEvent());']
JAVA_METHOD = 'UI.resize(int, int)'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.resize(int, int) Windows Godot proof -- debt in GOAL.md section 5: the N2941 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor scene/event frame (main-thread confirmed precedent): scene presence, the scene resize and the ResizeEvent fire are descriptor ops; updateMargins is the real GD callee owned by N2913 called directly, so margins, custom padding, portrait and callee throws are callee results. This slice claims the declaration at this four-space site and the four characteristic body literals; the eight-space declaration literal owned by N2737 (World.Context.resize) is a different site, the Override line is owned by N2723 and the generic closing brace by earlier slices, all deferred without re-claim. The function sits between update_margins (250) and get_icon (278) by Java order. Draft deviation: the draft expected the declaration deferred to N2737, but that owner holds the eight-space literal, so the four-space declaration here was 0-hit and is claimed exact.', 'Arc callee facts pinned: Scene.resize(int, int) delegates to viewport.update(width, height, true) with both ints verbatim and no clamping, so negative, zero and extreme sizes pass through. Events.fire(T) fires by the event class and runs listeners in registration order with no catch, so a throwing listener propagates and cuts later listeners; the event here is a fresh ResizeEvent, an empty EventType class with no fields. The null-scene guard runs before updateMargins, so a null scene also skips the safe-insets and settings reads inside the callee.', 'FREE-check at HEAD 3c1bb15d: java_method exact, prefix and bare 0-hit, declaration and four characteristic body literals 0-hit in exact_exprs, shared lines deferred to N2723, N2737 and earlier slices without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2941 free in ledger/GOAL/registry/git log, ledger 2404 / registry 25521 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 135.']



def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    decl = '    public void resize(int width, int height){'
    guard = '        if(Core.scene == null) return;'
    margins_call = '        updateMargins();'
    scene_resize = '        Core.scene.resize(width, height);'
    fire = '        Events.fire(new ResizeEvent());'
    insets_line = '        int[] insets = Core.graphics.getSafeInsets();'
    padding_line = '        int customPadding = (int)Scl.scl(Core.settings.getInt("uiEdgePadding", 0));'
    portrait_line = '        if(Core.graphics.getHeight() > Core.graphics.getWidth()){'
    margin_line = '        Core.scene.marginLeft = insets[0];'
    method_inputs = {
        'scene_present': a('bool', guard, 'Whether Core.scene is non-null; false returns at once with no callee, resize or event.'),
        'width': a('int', decl, 'Resize width forwarded verbatim to the scene, negative, zero and extremes included.'),
        'height': a('int', decl, 'Resize height forwarded verbatim to the scene, negative, zero and extremes included.'),
        'insets': a('Variant', insets_line, 'Safe insets array for the updateMargins callee, or null; null and short arrays throw inside the callee.'),
        'insets_throws': a('bool', insets_line, 'Whether getSafeInsets throws inside the callee.'),
        'edge_padding': a('int', padding_line, 'uiEdgePadding setting value read inside the callee.'),
        'scl_factor': a('float', padding_line, 'Scl factor applied to the edge padding inside the callee.'),
        'settings_throws': a('bool', padding_line, 'Whether the settings read throws inside the callee.'),
        'graphics_width': a('int', portrait_line, 'Graphics width the callee compares for portrait; distinct from the resize width.'),
        'graphics_height': a('int', portrait_line, 'Graphics height the callee compares for portrait; distinct from the resize height.'),
        'margins': a('Dictionary', margin_line, 'Scene margins before the callee overwrites them; returned untouched on the null-scene leg, input not mutated.'),
        'scene_resize_throws': a('bool', scene_resize, 'Whether Core.scene.resize throws, skipping the event.'),
        'event_listener_throws': a('bool', fire, 'Whether a ResizeEvent listener throws during the fire, after the fire started.'),
    }
    method_outputs = {
        'ops': a('Array', decl, 'Ordered descriptor ops: scene_null_check, then the callee ops, then scene_resize, then events_fire.'),
        'scene_present': a('bool', guard, 'Scene presence as given.'),
        'width': a('int', decl, 'Resize width as given.'),
        'height': a('int', decl, 'Resize height as given.'),
        'returned_early': a('bool', guard, 'True only on the null-scene early return.'),
        'update_margins_called': a('bool', margins_call, 'True once updateMargins is entered; false on the null-scene leg.'),
        'margins': a('Dictionary', margin_line, 'Resulting margins: callee result, partial on callee throw, input copy on the null-scene leg.'),
        'custom_padding': a('Variant', padding_line, 'Callee custom padding, or null when the callee never computed it.'),
        'portrait': a('Variant', portrait_line, 'Callee portrait flag, or null when the callee threw before comparing.'),
        'scene_resize_called': a('bool', scene_resize, 'True once Core.scene.resize is entered, throwing leg included.'),
        'resize_width': a('Variant', scene_resize, 'Width passed to the scene resize, or null when it never ran.'),
        'resize_height': a('Variant', scene_resize, 'Height passed to the scene resize, or null when it never ran.'),
        'event_fired': a('bool', fire, 'True once Events.fire is entered, throwing listener included; false when skipped.'),
        'event_type': a('Variant', fire, 'ResizeEvent once fired, else null.'),
        'thrown_error': a('Variant', decl, 'Callee throw kinds from updateMargins, callee_throw for a throwing scene resize or listener, else null.'),
        'thrown_stage': a('Variant', decl, 'get_safe_insets, settings_get_int or insets_index from the callee, scene_resize, events_fire, else null.'),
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
        ('N2941', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2941', {})
    source_symbols.upsert_source_slice(GODOT, 'N2941', dict(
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
