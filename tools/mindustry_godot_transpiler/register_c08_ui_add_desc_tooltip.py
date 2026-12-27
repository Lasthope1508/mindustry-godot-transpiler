"""UI.addDescTooltip register (N2913, C8-49 SLOT-B1, canonical-only). Presentation-descriptor frame (main-thread confirmed, N2827/N2828/N2910/N2911/N2912 precedent): the tooltip and listener are ops descriptors, the proof builds no real UI. A null description returns before the element is touched, so a null element with a null description does not throw. Otherwise the arc Tooltip constructor runs the contents consumer immediately -- black8 background, margin 4, description label in light gray with arc label bundle resolution and raw fallback -- sets container alpha 0.2, scale 0.05 and touchable disabled, the anonymous initializer then sets allowMobile, and only after all of that does addListener run, so a null element throws with the tooltip already built. Every call adds one more listener, never deduped. The container position override ignores its x and y, records the target actor, packs before positioning at the element stage coordinates with Align.topLeft, and sets the origin to the element height. FREE-check at HEAD ec290616: java_method exact/prefix/bare 0-hit for all four B1 methods, characteristic body literals and declarations 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2913 free in ledger/GOAL/registry, ledger 2376 / registry 24306 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 127."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/UI.java'
PROOF = '/root/C08UIAddDescTooltipProof'
OWNER = 'SourceUIState.source_ui_add_desc_tooltip_state'
PREFIX = 'source_ui_add_desc_tooltip_state'
TESTS = ['test_c08_ui_add_desc_tooltip_registration', 'test_all_c08_ui_add_desc_tooltip_input_evidence_is_exact', 'test_ui_add_desc_tooltip_state', 'test_reference_graph_and_actual_c08_ui_add_desc_tooltip']
SLICE_SOURCES = ['core/src/mindustry/core/UI.java']
EXACT_EXPRS = ['    public void addDescTooltip(Element elem, String description){', '        if(description == null) return;', '        elem.addListener(new Tooltip(t -> t.background(Styles.black8).margin(4f).add(description).color(Color.lightGray)){', '                allowMobile = true;', '            protected void setContainerPosition(Element element, float x, float y){', '                this.targetActor = element;', '                Vec2 pos = element.localToStageCoordinates(Tmp.v1.set(0, 0));', '                container.pack();', '                container.setPosition(pos.x, pos.y, Align.topLeft);', '                container.setOrigin(0, element.getHeight());']
JAVA_METHOD = 'UI.addDescTooltip(Element,String)'
JAVA_CLASS = 'mindustry.core.UI'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UI.addDescTooltip(Element,String) Windows Godot proof -- debt in GOAL.md section 5: the N2913 proof runs headless on Linux here and waits for a Windows Godot run.', 'Presentation-descriptor frame (main-thread confirmed precedent): tooltip, listener and container are ops descriptors; the event input simulates one setContainerPosition invocation after setup. Owned generic lines not re-claimed: initializer and closing brace lines.', 'Arc callee facts pinned from upstream: the Tooltip constructor runs the contents consumer at construction, then sets container alpha 0.2, scale 0.05 and touchable disabled, instant defaulting true; arc Label setText resolves a leading at-sign or dollar through the bundle with the raw text as missing-key fallback; Table margin values are Scl-scaled by the callee, recorded raw here; Align.topLeft is 10. Hover show and hide timing, manager behavior and layout are not modeled.', 'FREE-check at HEAD ec290616: java_method exact/prefix/bare 0-hit for all four B1 methods, characteristic body literals and declarations 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2913 free in ledger/GOAL/registry, ledger 2376 / registry 24306 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'elem': a('Variant', '        elem.addListener(new Tooltip(t -> t.background(Styles.black8).margin(4f).add(description).color(Color.lightGray)){', 'Element token or null. Null with a null description returns early; null with a description throws at addListener after the tooltip is built.'),
        'description': a('Variant', '        if(description == null) return;', 'Description String or null; null returns before the element is touched. A leading at-sign or dollar bundle-resolves in the label with raw fallback.'),
        'bundle_texts': a('Dictionary', '        elem.addListener(new Tooltip(t -> t.background(Styles.black8).margin(4f).add(description).color(Color.lightGray)){', 'Core.bundle callee results by key for the arc label resolution; a missing key falls back to the raw description.'),
        'existing_listeners': a('int', '        elem.addListener(new Tooltip(t -> t.background(Styles.black8).margin(4f).add(description).color(Color.lightGray)){', 'Listener count before the call; each call adds exactly one more with no dedupe.'),
        'event': a('String', '            protected void setContainerPosition(Element element, float x, float y){', 'Descriptor event after setup: none or set_container_position. No event runs when the description is null or the listener was never added.'),
        'event_element': a('Variant', '                this.targetActor = element;', 'Element passed to the position override, recorded as target actor before use; null throws at the stage coordinate read.'),
        'element_pos': a('Array', '                Vec2 pos = element.localToStageCoordinates(Tmp.v1.set(0, 0));', 'Stage coordinates of the element origin, the callee result the container is placed at.'),
        'element_height': a('float', '                container.setOrigin(0, element.getHeight());', 'Element height, becoming the container origin y after positioning.'),
        'event_x': a('float', '            protected void setContainerPosition(Element element, float x, float y){', 'Passed x, ignored entirely by the override.'),
        'event_y': a('float', '            protected void setContainerPosition(Element element, float x, float y){', 'Passed y, ignored entirely by the override.'),
    }
    method_outputs = {
        'ops': a('Array', '        elem.addListener(new Tooltip(t -> t.background(Styles.black8).margin(4f).add(description).color(Color.lightGray)){', 'Ordered descriptor ops: tooltip construction and contents, container setup, allow_mobile, add_listener, then the event ops. Empty on the null description return.'),
        'returned_early': a('bool', '        if(description == null) return;', 'True only on the null description return, element untouched.'),
        'tooltip': a('Variant', '        elem.addListener(new Tooltip(t -> t.background(Styles.black8).margin(4f).add(description).color(Color.lightGray)){', 'Tooltip descriptor: black8 background, raw margin 4, raw and display description, light gray, allow mobile, container alpha, scale and touchable, instant. Present even when a null element throws; null on the early return.'),
        'listener_added': a('bool', '        elem.addListener(new Tooltip(t -> t.background(Styles.black8).margin(4f).add(description).color(Color.lightGray)){', 'True when addListener actually runs on a non-null element.'),
        'listener_count': a('int', '        elem.addListener(new Tooltip(t -> t.background(Styles.black8).margin(4f).add(description).color(Color.lightGray)){', 'Existing count plus one when added, unchanged otherwise; repeat calls keep adding.'),
        'thrown_error': a('Variant', '        elem.addListener(new Tooltip(t -> t.background(Styles.black8).margin(4f).add(description).color(Color.lightGray)){', 'NullPointerException for a null element at addListener or a null event element, else null.'),
        'thrown_stage': a('Variant', '                Vec2 pos = element.localToStageCoordinates(Tmp.v1.set(0, 0));', 'Stage of the throw: add_listener or local_to_stage_coordinates; null when nothing throws.'),
        'target_actor': a('Variant', '                this.targetActor = element;', 'Event element recorded before the coordinate read, null when the event never runs or the element is null.'),
        'container_position': a('Variant', '                container.setPosition(pos.x, pos.y, Align.topLeft);', 'Container position from the element stage coordinates with top_left align value 10, never from the passed x and y; null before the event.'),
        'container_origin': a('Variant', '                container.setOrigin(0, element.getHeight());', 'Container origin zero and the element height, set after positioning; null before the event.'),
        'packed_before_position': a('bool', '                container.pack();', 'True when the event packs the container before setting its position.'),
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
