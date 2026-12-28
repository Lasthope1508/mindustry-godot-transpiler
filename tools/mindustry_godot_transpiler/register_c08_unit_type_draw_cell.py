"""UnitType.drawCell(Unit) register (N2950, C8-57 SLOT-X2, MIRROR bundle). Ops-descriptor pure-draw frame (main-thread confirmed precedent N2923/N2950): ops descriptors and callee-result inputs. Semantics: applyColor first, then Draw.color(cellColor(unit)), Draw.rect(cellRegion, x, y, rotation-90), Draw.reset last with no try-finally: any throw cuts the rest and reset never runs. FREE-check at HEAD 635371a7: java_method exact/prefix/shorthand 0-hit for drawTrail/drawCell/drawLight; StatusEffect.draw(Unit) only timed overload N2921 (not shorthand, root stem reserved there); declaration and characteristic body literals 0-hit in exact_exprs (Draw.reset() generic owned deferred); registry stems (timed sibling only) and GD symbols 0-hit; planned register/test/proof files absent; N2950 free in ledger/GOAL/registry/git log, ledger 2413 / registry 25954 before slice. MIRROR bundle: bundle java_source contains /type/ (all four rows), so after all four register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/UnitType.java'
PROOF = '/root/C08UnitTypeDrawCellProof'
OWNER = 'SourceUnitTypeState.source_unit_type_draw_cell_state'
PREFIX = 'source_unit_type_draw_cell_state'
TESTS = ['test_c08_unit_type_draw_cell_registration', 'test_all_c08_unit_type_draw_cell_input_evidence_is_exact', 'test_unit_type_draw_cell_state', 'test_reference_graph_and_actual_c08_unit_type_draw_cell']
SLICE_SOURCES = ['core/src/mindustry/type/UnitType.java']
EXACT_EXPRS = ['    public void drawCell(Unit unit){', '        applyColor(unit);', '        Draw.color(cellColor(unit));', '        Draw.rect(cellRegion, unit.x, unit.y, unit.rotation - 90);']
JAVA_METHOD = 'UnitType.drawCell(Unit)'
JAVA_CLASS = 'mindustry.type.UnitType'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UnitType.drawCell(Unit) Windows Godot proof -- debt in GOAL.md section 5: the N2950 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor pure-draw frame (main-thread confirmed precedent N2923/N2950): ops descriptors and callee-result inputs; owned generic lines not re-claimed: Draw.reset() (owners incl N1033/N567) and closing brace lines.', 'Semantics: applyColor first, then Draw.color(cellColor(unit)), Draw.rect(cellRegion, x, y, rotation-90), Draw.reset last with no try-finally: any throw cuts the rest and reset never runs.', 'Bundled-slice note: the four N2950 methods (StatusEffect.draw(Unit); UnitType.drawTrail(Unit); UnitType.drawCell(Unit); UnitType.drawLight(Unit)) have their own register scripts merging into the SAME N2950 ledger entry; StatusEffect.draw lives in SourceContentRegistryRuntimeState after the timed delegate (Java order), the three UnitType methods in SourceUnitTypeState after drawSoftShadow alpha in Java order (draft home corrected, deviation recorded); merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/ (all four rows), so after all four register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 635371a7: java_method exact/prefix/shorthand 0-hit for drawTrail/drawCell/drawLight; StatusEffect.draw(Unit) only timed overload N2921 (not shorthand, root stem reserved there); declaration and characteristic body literals 0-hit in exact_exprs (Draw.reset() generic owned deferred); registry stems (timed sibling only) and GD symbols 0-hit; planned register/test/proof files absent; N2950 free in ledger/GOAL/registry/git log, ledger 2413 / registry 25954 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'unit_null': a('bool', '        applyColor(unit);', 'True when unit is null; explodes inside applyColor first.'),
        'apply_color_throws': a('bool', '        applyColor(unit);', 'True when applyColor itself throws.'),
        'cell_color': a('Variant', '        Draw.color(cellColor(unit));', 'cellColor(unit) callee result forwarded to Draw.color.'),
        'cell_color_throws': a('bool', '        Draw.color(cellColor(unit));', 'True when cellColor(unit) throws before Draw.color.'),
        'cell_region': a('Variant', '        Draw.rect(cellRegion, unit.x, unit.y, unit.rotation - 90);', 'Cell region token forwarded to Draw.rect.'),
        'unit_x': a('float', '        Draw.rect(cellRegion, unit.x, unit.y, unit.rotation - 90);', 'Unit x forwarded verbatim.'),
        'unit_y': a('float', '        Draw.rect(cellRegion, unit.x, unit.y, unit.rotation - 90);', 'Unit y forwarded verbatim.'),
        'unit_rotation': a('float', '        Draw.rect(cellRegion, unit.x, unit.y, unit.rotation - 90);', 'Unit rotation; rect angle is rotation - 90.'),
        'rect_throws': a('bool', '        Draw.rect(cellRegion, unit.x, unit.y, unit.rotation - 90);', 'True when Draw.rect throws; Draw.reset then never runs.'),
    }
    method_outputs = {
        'ops': a('Array', '        Draw.rect(cellRegion, unit.x, unit.y, unit.rotation - 90);', 'apply_color, draw_color, draw_rect, draw_reset in Java order as reached.'),
        'rect_angle': a('Variant', '        Draw.rect(cellRegion, unit.x, unit.y, unit.rotation - 90);', 'rotation - 90 once rect is reached, else null.'),
        'reset_called': a('bool', '        Draw.rect(cellRegion, unit.x, unit.y, unit.rotation - 90);', 'True only when Draw.reset after the rect ran.'),
        'thrown_error': a('Variant', '        applyColor(unit);', 'NullPointerException / callee throw token, else null.'),
        'thrown_stage': a('Variant', '        applyColor(unit);', 'apply_color, cell_color or draw_rect when thrown, else null.'),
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
        ('N2950', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2950', {})
    source_symbols.upsert_source_slice(GODOT, 'N2950', dict(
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
