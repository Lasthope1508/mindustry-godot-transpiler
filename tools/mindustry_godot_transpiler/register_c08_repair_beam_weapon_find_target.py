"""RepairBeamWeapon.findTarget(Unit,float,float,float,boolean,boolean) register (N2919, C8-50 SLOT-B3, MIRROR bundle). Descriptor frame. Semantics: targetUnits gates closest, a non-null out returns even when targetBuildings, findAllyTile only on null out with targetBuildings, both flags false calls no callee; unit null throws unit_team in whichever leg runs with no op recorded; air and ground never read; range forwarded verbatim. FREE-check at HEAD 0e7f232e: java_method exact/prefix/bare 0-hit for all six B3 methods, characteristic body literals 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2919 free in ledger/GOAL/registry, ledger 2382 / registry 24668 before slice. MIRROR bundle: after all six register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/weapons/RepairBeamWeapon.java'
PROOF = '/root/C08RepairBeamWeaponFindTargetProof'
OWNER = 'SourceWeaponsCoreState.source_repair_beam_weapon_find_target_state'
PREFIX = 'source_repair_beam_weapon_find_target_state'
TESTS = ['test_c08_repair_beam_weapon_find_target_registration', 'test_all_c08_repair_beam_weapon_find_target_input_evidence_is_exact', 'test_repair_beam_weapon_find_target_state', 'test_reference_graph_and_actual_c08_repair_beam_weapon_find_target']
SLICE_SOURCES = ['core/src/mindustry/type/weapons/RepairBeamWeapon.java']
EXACT_EXPRS = ['        var out = targetUnits ? Units.closest(unit.team, x, y, range, u -> u != unit && u.damaged()) :  null;', '        if(out != null || !targetBuildings) return out;', '        return Units.findAllyTile(unit.team, x, y, range, Building::damaged);']
JAVA_METHOD = 'RepairBeamWeapon.findTarget(Unit,float,float,float,boolean,boolean)'
JAVA_CLASS = 'mindustry.type.weapons.RepairBeamWeapon'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['RepairBeamWeapon.findTarget(Unit,float,float,float,boolean,boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2919 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame (main-thread confirmed precedent): callee-result inputs and ops descriptors; owned generic lines not re-claimed: declaration line shared verbatim with the Weapon sibling (owned N2916/N2917/N2544), super.load(); and super.init(); generic lines, closing brace line.', 'Semantics: targetUnits gates closest, a non-null out returns even when targetBuildings, findAllyTile only on null out with targetBuildings, both flags false calls no callee; unit null throws unit_team in whichever leg runs with no op recorded; air and ground never read; range forwarded verbatim.', 'Bundled-slice note: the six N2919 methods (RepairBeamWeapon.addStats(UnitType,Table); RepairBeamWeapon.load(); RepairBeamWeapon.findTarget(Unit,float,float,float,boolean,boolean); RepairBeamWeapon.checkTarget(Unit,Teamc,float,float,float); RepairBeamWeapon.shoot(Unit,WeaponMount,float,float,float); RepairBeamWeapon.init()) have their own register scripts merging into the SAME N2919 ledger entry; merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 0e7f232e: java_method exact/prefix/bare 0-hit for all six B3 methods, characteristic body literals 0-hit in exact_exprs (declaration lines shared with Weapon are decl-share generic, not re-claimed; super.load(); owned by 4 slices and super.init(); by 40, both deferred), registry stems and GD symbols 0-hit, planned files absent, N2919 free in ledger/GOAL/registry, ledger 2382 / registry 24668 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'unit_null': a('bool', '        var out = targetUnits ? Units.closest(unit.team, x, y, range, u -> u != unit && u.damaged()) :  null;', 'True for a null unit; unit.team throws in whichever callee leg runs.'),
        'unit_team': a('Variant', '        var out = targetUnits ? Units.closest(unit.team, x, y, range, u -> u != unit && u.damaged()) :  null;', 'Unit team forwarded to closest and findAllyTile.'),
        'x': a('float', '        var out = targetUnits ? Units.closest(unit.team, x, y, range, u -> u != unit && u.damaged()) :  null;', 'Search x forwarded verbatim.'),
        'y': a('float', '        var out = targetUnits ? Units.closest(unit.team, x, y, range, u -> u != unit && u.damaged()) :  null;', 'Search y forwarded verbatim.'),
        'target_range': a('float', '        var out = targetUnits ? Units.closest(unit.team, x, y, range, u -> u != unit && u.damaged()) :  null;', 'Search range forwarded verbatim, no shootY widening.'),
        'air': a('bool', '    protected Teamc findTarget(Unit unit, float x, float y, float range, boolean air, boolean ground){', 'Air flag, never read.'),
        'ground': a('bool', '    protected Teamc findTarget(Unit unit, float x, float y, float range, boolean air, boolean ground){', 'Ground flag, never read.'),
        'target_units': a('bool', '        var out = targetUnits ? Units.closest(unit.team, x, y, range, u -> u != unit && u.damaged()) :  null;', 'When false closest never runs and out starts null.'),
        'target_buildings': a('bool', '        if(out != null || !targetBuildings) return out;', 'When false a null out returns without findAllyTile.'),
        'closest_result': a('Variant', '        var out = targetUnits ? Units.closest(unit.team, x, y, range, u -> u != unit && u.damaged()) :  null;', 'Units.closest callee result with the u != unit and damaged predicate inside the callee.'),
        'closest_throws': a('bool', '        var out = targetUnits ? Units.closest(unit.team, x, y, range, u -> u != unit && u.damaged()) :  null;', 'True when Units.closest throws.'),
        'find_ally_tile_result': a('Variant', '        return Units.findAllyTile(unit.team, x, y, range, Building::damaged);', 'Units.findAllyTile callee result.'),
        'find_ally_tile_throws': a('bool', '        return Units.findAllyTile(unit.team, x, y, range, Building::damaged);', 'True when Units.findAllyTile throws.'),
    }
    method_outputs = {
        'ops': a('Array', '        var out = targetUnits ? Units.closest(unit.team, x, y, range, u -> u != unit && u.damaged()) :  null;', 'Ordered callee ops actually reached.'),
        'out': a('Variant', '        var out = targetUnits ? Units.closest(unit.team, x, y, range, u -> u != unit && u.damaged()) :  null;', 'The closest result or null before the building leg.'),
        'result': a('Variant', '        return Units.findAllyTile(unit.team, x, y, range, Building::damaged);', 'Returned target token or null.'),
        'closest_called': a('bool', '        var out = targetUnits ? Units.closest(unit.team, x, y, range, u -> u != unit && u.damaged()) :  null;', 'True when Units.closest was reached.'),
        'find_ally_tile_called': a('bool', '        return Units.findAllyTile(unit.team, x, y, range, Building::damaged);', 'True when Units.findAllyTile was reached.'),
        'thrown_error': a('Variant', '        var out = targetUnits ? Units.closest(unit.team, x, y, range, u -> u != unit && u.damaged()) :  null;', 'NullPointerException for unit.team or a callee throw token, else null.'),
        'thrown_stage': a('Variant', '        var out = targetUnits ? Units.closest(unit.team, x, y, range, u -> u != unit && u.damaged()) :  null;', 'unit_team, closest or find_ally_tile, else null.'),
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
        ('N2919', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2919', {})
    source_symbols.upsert_source_slice(GODOT, 'N2919', dict(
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
