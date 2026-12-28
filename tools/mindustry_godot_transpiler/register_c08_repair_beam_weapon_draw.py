"""RepairBeamWeapon.draw(Unit,WeaponMount) register (N2955, C8-58 SLOT-X3, MIRROR bundle). Ops-descriptor pure-draw frame (precedent MirrorFilter.draw N2923 / Planet.drawClouds N2924): super draw op first, heal cast before the unit.canShoot gate, weaponRotation ignores mount rotation while the beam angle adds it, null/controllable target passes null, beam width adds absin(widthSinScl, widthSinMag) at Time.time (arc 2-arg absin), z restore skipped on a beam throw. FREE-check at HEAD 8275fcc1: java_method exact/prefix/bare 0-hit for BuildWeapon.draw/MineWeapon.draw/RepairBeamWeapon.draw; characteristic body literals 0-hit in exact_exprs (shared decl/super/Draw.z lines claimed once in the BuildWeapon leg, if-mining line owner N2920, heal cast line owner N2925, @Override owner N2723, closing braces generic); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2955 free in ledger/GOAL/registry/git log, ledger 2418 / registry 26152 before slice. MIRROR bundle: bundle java_source contains /type/ (all three rows), so after all three register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/weapons/RepairBeamWeapon.java'
PROOF = '/root/C08RepairBeamWeaponDrawProof'
OWNER = 'SourceWeaponsCoreState.source_repair_beam_weapon_draw_state'
PREFIX = 'source_repair_beam_weapon_draw_state'
TESTS = ['test_c08_repair_beam_weapon_draw_registration', 'test_all_c08_repair_beam_weapon_draw_input_evidence_is_exact', 'test_repair_beam_weapon_draw_state', 'test_reference_graph_and_actual_c08_repair_beam_weapon_draw']
SLICE_SOURCES = ['core/src/mindustry/type/weapons/RepairBeamWeapon.java']
EXACT_EXPRS = ['        if(unit.canShoot()){', '            float', '                weaponRotation = unit.rotation - 90,', '                wx = unit.x + Angles.trnsx(weaponRotation, x, y),', '                wy = unit.y + Angles.trnsy(weaponRotation, x, y),', '                z = Draw.z();', '            RepairTurret.drawBeam(wx, wy, unit.rotation + mount.rotation, shootY, unit.id, mount.target == null || controllable ? null : (Sized)mount.target, unit.team, heal.strength,', '            pulseStroke, pulseRadius, beamWidth + Mathf.absin(widthSinScl, widthSinMag), heal.lastEnd, heal.offset, laserColor, laserTopColor,', '            laser, laserEnd, laserTop, laserTopEnd);']
JAVA_METHOD = 'RepairBeamWeapon.draw(Unit,WeaponMount)'
JAVA_CLASS = 'mindustry.type.weapons.RepairBeamWeapon'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['RepairBeamWeapon.draw(Unit,WeaponMount) Windows Godot proof -- debt in GOAL.md section 5: the N2955 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor pure-draw frame (precedent N2923/N2924): super/drawBeam/z ops descriptors with real trns/absin float32 in GD; owned lines not re-claimed: shared decl/super.draw/Draw.z(z) literals (claimed in the BuildWeapon leg of this bundle), heal cast line (owner N2925), @Override (owner N2723) and closing brace lines.', 'Semantics: super.draw first; wrong-type mount cast explodes before unit.canShoot is read, null mount passes the cast and explodes at mount.rotation inside the beam args after wx/wy/z; gate is unit.canShoot() not mount.shoot; beam angle unit.rotation + mount.rotation while weaponRotation is unit.rotation - 90; target null or controllable passes null else Sized cast; beamWidth + absin(widthSinScl, widthSinMag) at Time.time; beam throw skips the Draw.z(z) restore.', 'Bundled-slice note: the three N2955 methods (BuildWeapon.draw(Unit,WeaponMount); MineWeapon.draw(Unit,WeaponMount); RepairBeamWeapon.draw(Unit,WeaponMount)) have their own register scripts merging into the SAME N2955 ledger entry; all live in SourceWeaponsCoreState in Java order per class (repair draw between update and init, build draw after build update, mine draw after mine update); merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/ (all three rows), so after all three register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 8275fcc1: java_method exact/prefix/bare 0-hit for BuildWeapon.draw/MineWeapon.draw/RepairBeamWeapon.draw; characteristic body literals 0-hit in exact_exprs (shared decl/super/Draw.z lines claimed once in the BuildWeapon leg, if-mining line owner N2920, heal cast line owner N2925, @Override owner N2723, closing braces generic); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2955 free in ledger/GOAL/registry/git log, ledger 2418 / registry 26152 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'super_throws': a('bool', '        super.draw(unit, mount);', 'True when super.draw throws; cuts the cast.'),
        'unit_null': a('bool', '        if(unit.canShoot()){', 'True when unit is null; explodes at canShoot after the cast.'),
        'mount_null': a('bool', '        HealBeamMount heal = (HealBeamMount)mount;', 'True when mount is null; passes the cast, explodes at mount.rotation in the beam args.'),
        'mount_is_heal': a('bool', '        HealBeamMount heal = (HealBeamMount)mount;', 'False with a non-null mount explodes ClassCastException at the cast.'),
        'can_shoot': a('bool', '        if(unit.canShoot()){', 'unit.canShoot() gate; false returns after super and cast.'),
        'unit_rotation': a('float', '                weaponRotation = unit.rotation - 90,', 'Unit rotation for weaponRotation and beam angle.'),
        'unit_x': a('float', '                wx = unit.x + Angles.trnsx(weaponRotation, x, y),', 'Unit x.'),
        'unit_y': a('float', '                wy = unit.y + Angles.trnsy(weaponRotation, x, y),', 'Unit y.'),
        'weapon_x': a('float', '                wx = unit.x + Angles.trnsx(weaponRotation, x, y),', 'Weapon x offset.'),
        'weapon_y': a('float', '                wy = unit.y + Angles.trnsy(weaponRotation, x, y),', 'Weapon y offset.'),
        'mount_rotation': a('float', '            RepairTurret.drawBeam(wx, wy, unit.rotation + mount.rotation, shootY, unit.id, mount.target == null || controllable ? null : (Sized)mount.target, unit.team, heal.strength,', 'Mount rotation added to the beam angle only.'),
        'shoot_y': a('float', '            RepairTurret.drawBeam(wx, wy, unit.rotation + mount.rotation, shootY, unit.id, mount.target == null || controllable ? null : (Sized)mount.target, unit.team, heal.strength,', 'Shoot y passed to drawBeam.'),
        'unit_id': a('int', '            RepairTurret.drawBeam(wx, wy, unit.rotation + mount.rotation, shootY, unit.id, mount.target == null || controllable ? null : (Sized)mount.target, unit.team, heal.strength,', 'Unit id passed to drawBeam.'),
        'mount_target': a('Variant', '            RepairTurret.drawBeam(wx, wy, unit.rotation + mount.rotation, shootY, unit.id, mount.target == null || controllable ? null : (Sized)mount.target, unit.team, heal.strength,', 'Mount target; null passes null.'),
        'mount_target_sized': a('bool', '            RepairTurret.drawBeam(wx, wy, unit.rotation + mount.rotation, shootY, unit.id, mount.target == null || controllable ? null : (Sized)mount.target, unit.team, heal.strength,', 'False with a non-null non-controllable target explodes at the Sized cast.'),
        'controllable': a('bool', '            RepairTurret.drawBeam(wx, wy, unit.rotation + mount.rotation, shootY, unit.id, mount.target == null || controllable ? null : (Sized)mount.target, unit.team, heal.strength,', 'True passes a null target regardless.'),
        'unit_team': a('Variant', '            RepairTurret.drawBeam(wx, wy, unit.rotation + mount.rotation, shootY, unit.id, mount.target == null || controllable ? null : (Sized)mount.target, unit.team, heal.strength,', 'Unit team passed to drawBeam.'),
        'heal_strength': a('float', '            RepairTurret.drawBeam(wx, wy, unit.rotation + mount.rotation, shootY, unit.id, mount.target == null || controllable ? null : (Sized)mount.target, unit.team, heal.strength,', 'Heal strength passed to drawBeam.'),
        'pulse_stroke': a('float', '            pulseStroke, pulseRadius, beamWidth + Mathf.absin(widthSinScl, widthSinMag), heal.lastEnd, heal.offset, laserColor, laserTopColor,', 'Pulse stroke passed to drawBeam.'),
        'pulse_radius': a('float', '            pulseStroke, pulseRadius, beamWidth + Mathf.absin(widthSinScl, widthSinMag), heal.lastEnd, heal.offset, laserColor, laserTopColor,', 'Pulse radius passed to drawBeam.'),
        'beam_width': a('float', '            pulseStroke, pulseRadius, beamWidth + Mathf.absin(widthSinScl, widthSinMag), heal.lastEnd, heal.offset, laserColor, laserTopColor,', 'Base beam width before absin.'),
        'width_sin_scl': a('float', '            pulseStroke, pulseRadius, beamWidth + Mathf.absin(widthSinScl, widthSinMag), heal.lastEnd, heal.offset, laserColor, laserTopColor,', 'absin scale for the beam width.'),
        'width_sin_mag': a('float', '            pulseStroke, pulseRadius, beamWidth + Mathf.absin(widthSinScl, widthSinMag), heal.lastEnd, heal.offset, laserColor, laserTopColor,', 'absin magnitude for the beam width.'),
        'time': a('float', '            pulseStroke, pulseRadius, beamWidth + Mathf.absin(widthSinScl, widthSinMag), heal.lastEnd, heal.offset, laserColor, laserTopColor,', 'Time.time for the 2-arg absin.'),
        'heal_last_end': a('Variant', '            pulseStroke, pulseRadius, beamWidth + Mathf.absin(widthSinScl, widthSinMag), heal.lastEnd, heal.offset, laserColor, laserTopColor,', 'Heal lastEnd passed to drawBeam.'),
        'heal_offset': a('Variant', '            pulseStroke, pulseRadius, beamWidth + Mathf.absin(widthSinScl, widthSinMag), heal.lastEnd, heal.offset, laserColor, laserTopColor,', 'Heal offset passed to drawBeam.'),
        'laser_color': a('Variant', '            pulseStroke, pulseRadius, beamWidth + Mathf.absin(widthSinScl, widthSinMag), heal.lastEnd, heal.offset, laserColor, laserTopColor,', 'Laser color passed to drawBeam.'),
        'laser_top_color': a('Variant', '            pulseStroke, pulseRadius, beamWidth + Mathf.absin(widthSinScl, widthSinMag), heal.lastEnd, heal.offset, laserColor, laserTopColor,', 'Laser top color passed to drawBeam.'),
        'laser': a('Variant', '            laser, laserEnd, laserTop, laserTopEnd);', 'Laser region passed to drawBeam.'),
        'laser_end': a('Variant', '            laser, laserEnd, laserTop, laserTopEnd);', 'Laser end region passed to drawBeam.'),
        'laser_top': a('Variant', '            laser, laserEnd, laserTop, laserTopEnd);', 'Laser top region passed to drawBeam.'),
        'laser_top_end': a('Variant', '            laser, laserEnd, laserTop, laserTopEnd);', 'Laser top end region passed to drawBeam.'),
        'prior_z': a('float', '                z = Draw.z();', 'Draw.z() saved inside the gate.'),
        'beam_throws': a('bool', '            RepairTurret.drawBeam(wx, wy, unit.rotation + mount.rotation, shootY, unit.id, mount.target == null || controllable ? null : (Sized)mount.target, unit.team, heal.strength,', 'True when drawBeam throws; z restore skipped.'),
    }
    method_outputs = {
        'ops': a('Array', '            RepairTurret.drawBeam(wx, wy, unit.rotation + mount.rotation, shootY, unit.id, mount.target == null || controllable ? null : (Sized)mount.target, unit.team, heal.strength,', 'Super draw op, then drawBeam and z restore ops inside the gate.'),
        'can_shoot': a('Variant', '        if(unit.canShoot()){', 'Gate result; null when super/cast/unit exploded first.'),
        'weapon_rotation': a('Variant', '                weaponRotation = unit.rotation - 90,', 'unit.rotation - 90 float32; null outside the gate.'),
        'wx': a('Variant', '                wx = unit.x + Angles.trnsx(weaponRotation, x, y),', 'Beam origin x; null before computed.'),
        'wy': a('Variant', '                wy = unit.y + Angles.trnsy(weaponRotation, x, y),', 'Beam origin y; null before computed.'),
        'z_saved': a('Variant', '                z = Draw.z();', 'Saved Draw.z(); null outside the gate.'),
        'beam_angle': a('Variant', '            RepairTurret.drawBeam(wx, wy, unit.rotation + mount.rotation, shootY, unit.id, mount.target == null || controllable ? null : (Sized)mount.target, unit.team, heal.strength,', 'unit.rotation + mount.rotation; null before computed.'),
        'beam_target': a('Variant', '            RepairTurret.drawBeam(wx, wy, unit.rotation + mount.rotation, shootY, unit.id, mount.target == null || controllable ? null : (Sized)mount.target, unit.team, heal.strength,', 'Target passed to drawBeam, null when absent or controllable.'),
        'beam_width_value': a('Variant', '            pulseStroke, pulseRadius, beamWidth + Mathf.absin(widthSinScl, widthSinMag), heal.lastEnd, heal.offset, laserColor, laserTopColor,', 'beamWidth + absin(widthSinScl,widthSinMag) float32; null before computed.'),
        'z_restored': a('bool', '            Draw.z(z);', 'True only when Draw.z(z) ran.'),
        'thrown_error': a('Variant', '    public void draw(Unit unit, WeaponMount mount){', 'SuperThrow/ClassCastException/NullPointerException/BeamThrow, else null.'),
        'thrown_stage': a('Variant', '    public void draw(Unit unit, WeaponMount mount){', 'super_draw/mount_cast/unit_can_shoot/mount_rotation/target_cast/draw_beam, else null.'),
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
        ('N2955', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2955', {})
    source_symbols.upsert_source_slice(GODOT, 'N2955', dict(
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
