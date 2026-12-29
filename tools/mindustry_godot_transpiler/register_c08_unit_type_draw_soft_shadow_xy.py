"""UnitType.drawSoftShadow(float,float,float,float) register (N2957, C8-58 SLOT-X5, MIRROR bundle). Ops-descriptor pure-draw frame (main-thread confirmed precedent N2923/N2924): ops descriptors and callee-result inputs. Semantics: real body behind the two N2921 delegates; Draw.color(0, 0, 0, 0.4 * alpha) first with alpha unclamped (negative passes), null region explodes at region.width after the color is set; size = max(region.width, region.height) * region.scl() (scale * Draw.scl) * softShadowScl float32; rect softShadowRegion size * 1.6 * Draw.xscl/yscl at rotation - 90; reset last, rect throw leaves color stuck. FREE-check at HEAD 296f0c9e: java_method exact/prefix/shorthand 0-hit for drawShield/drawShadow; drawSoftShadow only the two delegate overloads N2921 (not shorthand, four-arg callee body unported); declaration and characteristic body literals 0-hit in exact_exprs (Draw.color() generic owned deferred); registry stems (delegate siblings only) and GD symbols 0-hit; planned register/test/proof files absent; N2957 free in ledger/GOAL/registry/git log, ledger 2420 / registry 26347 before slice. MIRROR bundle: bundle java_source contains /type/ (all three rows), so after all three register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level. Deviation from draft recorded: real bodies read unit.hitSize() (not hitSize field), Lines.circleVertices(radius) (not 24), Tmp.c2 and unit.type.shieldColor(unit) with unit.hitTime(); drawShadow reads the floor.canShadow field (not a method), color alpha Pal.shadow.a * shadowAlpha and shadowRegion; drawSoftShadow uses Draw.color(0, 0, 0, ...) int zeros, rad = 1.6f local and Draw.xscl/Draw.yscl -- all pinned from upstream, draft shorthand corrected."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/UnitType.java'
PROOF = '/root/C08UnitTypeDrawSoftShadowXyProof'
OWNER = 'SourceUnitTypeState.source_unit_type_draw_soft_shadow_xy_state'
PREFIX = 'source_unit_type_draw_soft_shadow_xy_state'
TESTS = ['test_c08_unit_type_draw_soft_shadow_xy_registration', 'test_all_c08_unit_type_draw_soft_shadow_xy_input_evidence_is_exact', 'test_unit_type_draw_soft_shadow_xy_state', 'test_reference_graph_and_actual_c08_unit_type_draw_soft_shadow_xy']
SLICE_SOURCES = ['core/src/mindustry/type/UnitType.java']
EXACT_EXPRS = ['    public void drawSoftShadow(float x, float y, float rotation, float alpha){', '        Draw.color(0, 0, 0, 0.4f * alpha);', '        float rad = 1.6f;', '        float size = Math.max(region.width, region.height) * region.scl() * softShadowScl;', '        Draw.rect(softShadowRegion, x, y, size * rad * Draw.xscl, size * rad * Draw.yscl, rotation - 90);']
JAVA_METHOD = 'UnitType.drawSoftShadow(float,float,float,float)'
JAVA_CLASS = 'mindustry.type.UnitType'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UnitType.drawSoftShadow(float,float,float,float) Windows Godot proof -- debt in GOAL.md section 5: the N2957 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor pure-draw frame (main-thread confirmed precedent N2923/N2924): ops descriptors and callee-result inputs; owned generic lines not re-claimed: Draw.color() (owners incl N1691/N1710) and closing brace lines.', 'Semantics: real body behind the two N2921 delegates; Draw.color(0, 0, 0, 0.4 * alpha) first with alpha unclamped (negative passes), null region explodes at region.width after the color is set; size = max(region.width, region.height) * region.scl() (scale * Draw.scl) * softShadowScl float32; rect softShadowRegion size * 1.6 * Draw.xscl/yscl at rotation - 90; reset last, rect throw leaves color stuck.', 'Bundled-slice note: the three N2957 methods (UnitType.drawShield(Unit); UnitType.drawShadow(Unit); UnitType.drawSoftShadow(float,float,float,float)) have their own register scripts merging into the SAME N2957 ledger entry; GD in SourceUnitTypeState in Java order (drawShield/drawShadow before the N2921 drawSoftShadow delegates, four-arg body after the alpha delegate, before drawTrail); merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/ (all three rows), so after all three register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 296f0c9e: java_method exact/prefix/shorthand 0-hit for drawShield/drawShadow; drawSoftShadow only the two delegate overloads N2921 (not shorthand, four-arg callee body unported); declaration and characteristic body literals 0-hit in exact_exprs (Draw.color() generic owned deferred); registry stems (delegate siblings only) and GD symbols 0-hit; planned register/test/proof files absent; N2957 free in ledger/GOAL/registry/git log, ledger 2420 / registry 26347 before slice.', 'Deviation from draft recorded: real bodies read unit.hitSize() (not hitSize field), Lines.circleVertices(radius) (not 24), Tmp.c2 and unit.type.shieldColor(unit) with unit.hitTime(); drawShadow reads the floor.canShadow field (not a method), color alpha Pal.shadow.a * shadowAlpha and shadowRegion; drawSoftShadow uses Draw.color(0, 0, 0, ...) int zeros, rad = 1.6f local and Draw.xscl/Draw.yscl -- all pinned from upstream, draft shorthand corrected.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'x': a('float', '    public void drawSoftShadow(float x, float y, float rotation, float alpha){', 'Rect center x forwarded verbatim.'),
        'y': a('float', '    public void drawSoftShadow(float x, float y, float rotation, float alpha){', 'Rect center y forwarded verbatim.'),
        'rotation': a('float', '        Draw.rect(softShadowRegion, x, y, size * rad * Draw.xscl, size * rad * Draw.yscl, rotation - 90);', 'Rotation; rect angle is rotation - 90.'),
        'alpha': a('float', '        Draw.color(0, 0, 0, 0.4f * alpha);', 'Alpha scaled by 0.4 without clamp, negative included.'),
        'region_null': a('bool', '        float size = Math.max(region.width, region.height) * region.scl() * softShadowScl;', 'True when region is null; explodes after the color op.'),
        'region_width': a('int', '        float size = Math.max(region.width, region.height) * region.scl() * softShadowScl;', 'Region width; size uses max of width and height.'),
        'region_height': a('int', '        float size = Math.max(region.width, region.height) * region.scl() * softShadowScl;', 'Region height; size uses max of width and height.'),
        'region_scale': a('float', '        float size = Math.max(region.width, region.height) * region.scl() * softShadowScl;', 'Region scale; region.scl() is scale * Draw.scl.'),
        'draw_scl': a('float', '        float size = Math.max(region.width, region.height) * region.scl() * softShadowScl;', 'Draw.scl factor inside region.scl().'),
        'soft_shadow_scl': a('float', '        float size = Math.max(region.width, region.height) * region.scl() * softShadowScl;', 'Soft shadow scale, 1 default.'),
        'soft_shadow_region': a('Variant', '        Draw.rect(softShadowRegion, x, y, size * rad * Draw.xscl, size * rad * Draw.yscl, rotation - 90);', 'Soft shadow region token drawn in the rect.'),
        'draw_xscl': a('float', '        Draw.rect(softShadowRegion, x, y, size * rad * Draw.xscl, size * rad * Draw.yscl, rotation - 90);', 'Draw.xscl scaling the rect width.'),
        'draw_yscl': a('float', '        Draw.rect(softShadowRegion, x, y, size * rad * Draw.xscl, size * rad * Draw.yscl, rotation - 90);', 'Draw.yscl scaling the rect height.'),
        'rect_throws': a('bool', '        Draw.rect(softShadowRegion, x, y, size * rad * Draw.xscl, size * rad * Draw.yscl, rotation - 90);', 'True when Draw.rect throws; reset then never runs.'),
    }
    method_outputs = {
        'ops': a('Array', '        Draw.color(0, 0, 0, 0.4f * alpha);', 'draw_color, draw_rect, then draw_reset when reached.'),
        'color_alpha': a('float', '        Draw.color(0, 0, 0, 0.4f * alpha);', '0.4 * alpha float32, unclamped.'),
        'size': a('Variant', '        float size = Math.max(region.width, region.height) * region.scl() * softShadowScl;', 'max(region dims) * region.scl() * softShadowScl; null when region null.'),
        'rect_width': a('Variant', '        Draw.rect(softShadowRegion, x, y, size * rad * Draw.xscl, size * rad * Draw.yscl, rotation - 90);', 'size * 1.6 * Draw.xscl; null when region null.'),
        'rect_height': a('Variant', '        Draw.rect(softShadowRegion, x, y, size * rad * Draw.xscl, size * rad * Draw.yscl, rotation - 90);', 'size * 1.6 * Draw.yscl; null when region null.'),
        'rect_angle': a('Variant', '        Draw.rect(softShadowRegion, x, y, size * rad * Draw.xscl, size * rad * Draw.yscl, rotation - 90);', 'rotation - 90; null when region null.'),
        'reset_called': a('bool', '        Draw.color(0, 0, 0, 0.4f * alpha);', 'True only when the final reset ran.'),
        'thrown_error': a('Variant', '        float size = Math.max(region.width, region.height) * region.scl() * softShadowScl;', 'NullPointerException / DrawRectThrow token, else null.'),
        'thrown_stage': a('Variant', '        float size = Math.max(region.width, region.height) * region.scl() * softShadowScl;', 'region_width or draw_rect when thrown, else null.'),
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
