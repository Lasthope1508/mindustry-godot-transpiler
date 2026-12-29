"""UnitType.drawShadow(Unit) register (N2957, C8-58 SLOT-X5, MIRROR bundle). Ops-descriptor pure-draw frame (main-thread confirmed precedent N2923/N2924): ops descriptors and callee-result inputs. Semantics: e = clamp(elevation, shadowElevation, 1) * shadowElevationScl * (1 - drownTime) float32, offset shadowTX/TY = -12/-13; dest from the floor canShadow field, null floor explodes before assignment keeping old shadowAlpha; shadowAlpha snaps to dest when negative else approachDelta 0.11 * Time.delta (mutation in draw); color alpha Pal.shadow.a (0.22) * shadowAlpha, rect shadowRegion at recomputed offset rotation - 90, reset last with rect throw leaving color stuck. FREE-check at HEAD 296f0c9e: java_method exact/prefix/shorthand 0-hit for drawShield/drawShadow; drawSoftShadow only the two delegate overloads N2921 (not shorthand, four-arg callee body unported); declaration and characteristic body literals 0-hit in exact_exprs (Draw.color() generic owned deferred); registry stems (delegate siblings only) and GD symbols 0-hit; planned register/test/proof files absent; N2957 free in ledger/GOAL/registry/git log, ledger 2420 / registry 26347 before slice. MIRROR bundle: bundle java_source contains /type/ (all three rows), so after all three register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level. Deviation from draft recorded: real bodies read unit.hitSize() (not hitSize field), Lines.circleVertices(radius) (not 24), Tmp.c2 and unit.type.shieldColor(unit) with unit.hitTime(); drawShadow reads the floor.canShadow field (not a method), color alpha Pal.shadow.a * shadowAlpha and shadowRegion; drawSoftShadow uses Draw.color(0, 0, 0, ...) int zeros, rad = 1.6f local and Draw.xscl/Draw.yscl -- all pinned from upstream, draft shorthand corrected."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/UnitType.java'
PROOF = '/root/C08UnitTypeDrawShadowProof'
OWNER = 'SourceUnitTypeState.source_unit_type_draw_shadow_state'
PREFIX = 'source_unit_type_draw_shadow_state'
TESTS = ['test_c08_unit_type_draw_shadow_registration', 'test_all_c08_unit_type_draw_shadow_input_evidence_is_exact', 'test_unit_type_draw_shadow_state', 'test_reference_graph_and_actual_c08_unit_type_draw_shadow']
SLICE_SOURCES = ['core/src/mindustry/type/UnitType.java']
EXACT_EXPRS = ['    public void drawShadow(Unit unit){', '        float e = Mathf.clamp(unit.elevation, shadowElevation, 1f) * shadowElevationScl * (1f - unit.drownTime);', '        float x = unit.x + shadowTX * e, y = unit.y + shadowTY * e;', '        Floor floor = world.floorWorld(x, y);', '        float dest = floor.canShadow ? 1f : 0f;', '        unit.shadowAlpha = unit.shadowAlpha < 0 ? dest : Mathf.approachDelta(unit.shadowAlpha, dest, 0.11f);', '        Draw.color(Pal.shadow, Pal.shadow.a * unit.shadowAlpha);', '        Draw.rect(shadowRegion, unit.x + shadowTX * e, unit.y + shadowTY * e, unit.rotation - 90);']
JAVA_METHOD = 'UnitType.drawShadow(Unit)'
JAVA_CLASS = 'mindustry.type.UnitType'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UnitType.drawShadow(Unit) Windows Godot proof -- debt in GOAL.md section 5: the N2957 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor pure-draw frame (main-thread confirmed precedent N2923/N2924): ops descriptors and callee-result inputs; owned generic lines not re-claimed: Draw.color() (owners incl N1691/N1710) and closing brace lines.', 'Semantics: e = clamp(elevation, shadowElevation, 1) * shadowElevationScl * (1 - drownTime) float32, offset shadowTX/TY = -12/-13; dest from the floor canShadow field, null floor explodes before assignment keeping old shadowAlpha; shadowAlpha snaps to dest when negative else approachDelta 0.11 * Time.delta (mutation in draw); color alpha Pal.shadow.a (0.22) * shadowAlpha, rect shadowRegion at recomputed offset rotation - 90, reset last with rect throw leaving color stuck.', 'Bundled-slice note: the three N2957 methods (UnitType.drawShield(Unit); UnitType.drawShadow(Unit); UnitType.drawSoftShadow(float,float,float,float)) have their own register scripts merging into the SAME N2957 ledger entry; GD in SourceUnitTypeState in Java order (drawShield/drawShadow before the N2921 drawSoftShadow delegates, four-arg body after the alpha delegate, before drawTrail); merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/ (all three rows), so after all three register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 296f0c9e: java_method exact/prefix/shorthand 0-hit for drawShield/drawShadow; drawSoftShadow only the two delegate overloads N2921 (not shorthand, four-arg callee body unported); declaration and characteristic body literals 0-hit in exact_exprs (Draw.color() generic owned deferred); registry stems (delegate siblings only) and GD symbols 0-hit; planned register/test/proof files absent; N2957 free in ledger/GOAL/registry/git log, ledger 2420 / registry 26347 before slice.', 'Deviation from draft recorded: real bodies read unit.hitSize() (not hitSize field), Lines.circleVertices(radius) (not 24), Tmp.c2 and unit.type.shieldColor(unit) with unit.hitTime(); drawShadow reads the floor.canShadow field (not a method), color alpha Pal.shadow.a * shadowAlpha and shadowRegion; drawSoftShadow uses Draw.color(0, 0, 0, ...) int zeros, rad = 1.6f local and Draw.xscl/Draw.yscl -- all pinned from upstream, draft shorthand corrected.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'unit_null': a('bool', '        float e = Mathf.clamp(unit.elevation, shadowElevation, 1f) * shadowElevationScl * (1f - unit.drownTime);', 'True when unit is null; explodes at the elevation read.'),
        'elevation': a('float', '        float e = Mathf.clamp(unit.elevation, shadowElevation, 1f) * shadowElevationScl * (1f - unit.drownTime);', 'Unit elevation clamped to [shadowElevation, 1].'),
        'shadow_elevation': a('float', '        float e = Mathf.clamp(unit.elevation, shadowElevation, 1f) * shadowElevationScl * (1f - unit.drownTime);', 'Lower clamp bound, 0.11 after init default.'),
        'shadow_elevation_scl': a('float', '        float e = Mathf.clamp(unit.elevation, shadowElevation, 1f) * shadowElevationScl * (1f - unit.drownTime);', 'Elevation scale, 1 default.'),
        'drown_time': a('float', '        float e = Mathf.clamp(unit.elevation, shadowElevation, 1f) * shadowElevationScl * (1f - unit.drownTime);', 'Drown time; factor (1 - drownTime).'),
        'unit_x': a('float', '        float x = unit.x + shadowTX * e, y = unit.y + shadowTY * e;', 'Unit x; shadow x adds shadowTX (-12) * e.'),
        'unit_y': a('float', '        float x = unit.x + shadowTX * e, y = unit.y + shadowTY * e;', 'Unit y; shadow y adds shadowTY (-13) * e.'),
        'floor_null': a('bool', '        Floor floor = world.floorWorld(x, y);', 'True when floorWorld returns null; explodes at canShadow, alpha kept.'),
        'floor_can_shadow': a('bool', '        float dest = floor.canShadow ? 1f : 0f;', 'Floor canShadow field; dest is 1 or 0.'),
        'shadow_alpha': a('float', '        unit.shadowAlpha = unit.shadowAlpha < 0 ? dest : Mathf.approachDelta(unit.shadowAlpha, dest, 0.11f);', 'Prior unit.shadowAlpha; negative snaps to dest.'),
        'time_delta': a('float', '        unit.shadowAlpha = unit.shadowAlpha < 0 ? dest : Mathf.approachDelta(unit.shadowAlpha, dest, 0.11f);', 'Time.delta scaling the 0.11 approach speed.'),
        'shadow_region': a('Variant', '        Draw.rect(shadowRegion, unit.x + shadowTX * e, unit.y + shadowTY * e, unit.rotation - 90);', 'Shadow region token drawn in the rect.'),
        'unit_rotation': a('float', '        Draw.rect(shadowRegion, unit.x + shadowTX * e, unit.y + shadowTY * e, unit.rotation - 90);', 'Unit rotation; rect angle is rotation - 90.'),
        'rect_throws': a('bool', '        Draw.rect(shadowRegion, unit.x + shadowTX * e, unit.y + shadowTY * e, unit.rotation - 90);', 'True when Draw.rect throws; reset then never runs.'),
    }
    method_outputs = {
        'ops': a('Array', '        Draw.color(Pal.shadow, Pal.shadow.a * unit.shadowAlpha);', 'draw_color, draw_rect, then draw_reset when reached.'),
        'e': a('Variant', '        float e = Mathf.clamp(unit.elevation, shadowElevation, 1f) * shadowElevationScl * (1f - unit.drownTime);', 'Clamped scaled elevation factor; null when unit null.'),
        'x': a('Variant', '        float x = unit.x + shadowTX * e, y = unit.y + shadowTY * e;', 'Shadow x = unit.x - 12 * e; null when unit null.'),
        'y': a('Variant', '        float x = unit.x + shadowTX * e, y = unit.y + shadowTY * e;', 'Shadow y = unit.y - 13 * e; null when unit null.'),
        'dest': a('Variant', '        float dest = floor.canShadow ? 1f : 0f;', '1 when canShadow else 0; null when floor null or unit null.'),
        'shadow_alpha': a('Variant', '        unit.shadowAlpha = unit.shadowAlpha < 0 ? dest : Mathf.approachDelta(unit.shadowAlpha, dest, 0.11f);', 'New shadowAlpha, or the old value when floor null; null when unit null.'),
        'color_alpha': a('Variant', '        Draw.color(Pal.shadow, Pal.shadow.a * unit.shadowAlpha);', '0.22 * new shadowAlpha; null when thrown before.'),
        'rect_angle': a('Variant', '        Draw.rect(shadowRegion, unit.x + shadowTX * e, unit.y + shadowTY * e, unit.rotation - 90);', 'rotation - 90; null when thrown before.'),
        'reset_called': a('bool', '        Draw.color(Pal.shadow, Pal.shadow.a * unit.shadowAlpha);', 'True only when the final reset ran.'),
        'thrown_error': a('Variant', '        float e = Mathf.clamp(unit.elevation, shadowElevation, 1f) * shadowElevationScl * (1f - unit.drownTime);', 'NullPointerException / DrawRectThrow token, else null.'),
        'thrown_stage': a('Variant', '        float e = Mathf.clamp(unit.elevation, shadowElevation, 1f) * shadowElevationScl * (1f - unit.drownTime);', 'unit_elevation, floor_can_shadow or draw_rect when thrown, else null.'),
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
        ('N2957', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2957', {})
    source_symbols.upsert_source_slice(GODOT, 'N2957', dict(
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
