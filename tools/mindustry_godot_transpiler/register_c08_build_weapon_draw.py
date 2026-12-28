"""BuildWeapon.draw(Unit,WeaponMount) register (N2955, C8-58 SLOT-X3, MIRROR bundle). Ops-descriptor pure-draw frame (precedent MirrorFilter.draw N2923 / Planet.drawClouds N2924): super draw op first unconditionally, building gate guards only the beam leg, z saved inside the gate and restored after drawBuildingBeam so a beam throw leaves z unrestored; mount rotation read only when rotate, recoil read on every gate leg. FREE-check at HEAD 8275fcc1: java_method exact/prefix/bare 0-hit for BuildWeapon.draw/MineWeapon.draw/RepairBeamWeapon.draw; characteristic body literals 0-hit in exact_exprs (shared decl/super/Draw.z lines claimed once in the BuildWeapon leg, if-mining line owner N2920, heal cast line owner N2925, @Override owner N2723, closing braces generic); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2955 free in ledger/GOAL/registry/git log, ledger 2418 / registry 26152 before slice. MIRROR bundle: bundle java_source contains /type/ (all three rows), so after all three register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/weapons/BuildWeapon.java'
PROOF = '/root/C08BuildWeaponDrawProof'
OWNER = 'SourceWeaponsCoreState.source_build_weapon_draw_state'
PREFIX = 'source_build_weapon_draw_state'
TESTS = ['test_c08_build_weapon_draw_registration', 'test_all_c08_build_weapon_draw_input_evidence_is_exact', 'test_build_weapon_draw_state', 'test_reference_graph_and_actual_c08_build_weapon_draw']
SLICE_SOURCES = ['core/src/mindustry/type/weapons/BuildWeapon.java']
EXACT_EXPRS = ['    public void draw(Unit unit, WeaponMount mount){', '        super.draw(unit, mount);', '        if(unit.activelyBuilding()){', '            float', '            z = Draw.z(),', '            rotation = unit.rotation - 90,', '            weaponRotation  = rotation + (rotate ? mount.rotation : 0),', '            wx = unit.x + Angles.trnsx(rotation, x, y) + Angles.trnsx(weaponRotation, 0, -mount.recoil),', '            wy = unit.y + Angles.trnsy(rotation, x, y) + Angles.trnsy(weaponRotation, 0, -mount.recoil),', '            px = wx + Angles.trnsx(weaponRotation, this.shootX, this.shootY),', '            py = wy + Angles.trnsy(weaponRotation, this.shootX, this.shootY);', '            unit.drawBuildingBeam(px, py);', '            Draw.z(z);']
JAVA_METHOD = 'BuildWeapon.draw(Unit,WeaponMount)'
JAVA_CLASS = 'mindustry.type.weapons.BuildWeapon'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['BuildWeapon.draw(Unit,WeaponMount) Windows Godot proof -- debt in GOAL.md section 5: the N2955 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor pure-draw frame (precedent N2923/N2924): super/beam/z ops descriptors with real trns float32 in GD; owned generic lines not re-claimed: @Override (owner N2723) and closing brace lines; shared decl/super.draw/Draw.z(z) literals claimed once here in the BuildWeapon leg, deferred in the Mine/Repair legs.', 'Semantics: super.draw first even when the gate is closed or mount is null; unit null explodes at activelyBuilding after super; z saved before rotation; weaponRotation adds mount.rotation only when rotate (no baseRotation); wx/wy subtract mount.recoil along weaponRotation; beam throw skips the Draw.z(z) restore.', 'Bundled-slice note: the three N2955 methods (BuildWeapon.draw(Unit,WeaponMount); MineWeapon.draw(Unit,WeaponMount); RepairBeamWeapon.draw(Unit,WeaponMount)) have their own register scripts merging into the SAME N2955 ledger entry; all live in SourceWeaponsCoreState in Java order per class (repair draw between update and init, build draw after build update, mine draw after mine update); merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/ (all three rows), so after all three register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 8275fcc1: java_method exact/prefix/bare 0-hit for BuildWeapon.draw/MineWeapon.draw/RepairBeamWeapon.draw; characteristic body literals 0-hit in exact_exprs (shared decl/super/Draw.z lines claimed once in the BuildWeapon leg, if-mining line owner N2920, heal cast line owner N2925, @Override owner N2723, closing braces generic); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2955 free in ledger/GOAL/registry/git log, ledger 2418 / registry 26152 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'super_throws': a('bool', '        super.draw(unit, mount);', 'True when super.draw throws; cuts the gate read.'),
        'unit_null': a('bool', '        if(unit.activelyBuilding()){', 'True when unit is null; explodes at activelyBuilding after super.'),
        'actively_building': a('bool', '        if(unit.activelyBuilding()){', 'Gate result; false returns after super only.'),
        'rotate': a('bool', '            weaponRotation  = rotation + (rotate ? mount.rotation : 0),', 'Weapon rotate flag; gates the mount.rotation read.'),
        'mount_null': a('bool', '            weaponRotation  = rotation + (rotate ? mount.rotation : 0),', 'True when mount is null; explodes at rotation when rotate, else at recoil.'),
        'mount_rotation': a('float', '            weaponRotation  = rotation + (rotate ? mount.rotation : 0),', 'Mount rotation added only when rotate.'),
        'mount_recoil': a('float', '            wx = unit.x + Angles.trnsx(rotation, x, y) + Angles.trnsx(weaponRotation, 0, -mount.recoil),', 'Mount recoil subtracted along weaponRotation.'),
        'unit_rotation': a('float', '            rotation = unit.rotation - 90,', 'Unit rotation; rotation = unit.rotation - 90.'),
        'unit_x': a('float', '            wx = unit.x + Angles.trnsx(rotation, x, y) + Angles.trnsx(weaponRotation, 0, -mount.recoil),', 'Unit x.'),
        'unit_y': a('float', '            wy = unit.y + Angles.trnsy(rotation, x, y) + Angles.trnsy(weaponRotation, 0, -mount.recoil),', 'Unit y.'),
        'weapon_x': a('float', '            wx = unit.x + Angles.trnsx(rotation, x, y) + Angles.trnsx(weaponRotation, 0, -mount.recoil),', 'Weapon x offset.'),
        'weapon_y': a('float', '            wy = unit.y + Angles.trnsy(rotation, x, y) + Angles.trnsy(weaponRotation, 0, -mount.recoil),', 'Weapon y offset.'),
        'shoot_x': a('float', '            px = wx + Angles.trnsx(weaponRotation, this.shootX, this.shootY),', 'Shoot x offset for px.'),
        'shoot_y': a('float', '            py = wy + Angles.trnsy(weaponRotation, this.shootX, this.shootY);', 'Shoot y offset for py.'),
        'prior_z': a('float', '            z = Draw.z(),', 'Draw.z() saved inside the gate.'),
        'beam_throws': a('bool', '            unit.drawBuildingBeam(px, py);', 'True when drawBuildingBeam throws; z restore skipped.'),
    }
    method_outputs = {
        'ops': a('Array', '        super.draw(unit, mount);', 'Super draw op, then beam and z restore ops inside the gate.'),
        'gate': a('Variant', '        if(unit.activelyBuilding()){', 'activelyBuilding result; null when super threw or unit null.'),
        'z_saved': a('Variant', '            z = Draw.z(),', 'Saved Draw.z(); null outside the gate.'),
        'rotation': a('Variant', '            rotation = unit.rotation - 90,', 'unit.rotation - 90 float32; null outside the gate.'),
        'weapon_rotation': a('Variant', '            weaponRotation  = rotation + (rotate ? mount.rotation : 0),', 'rotation + (rotate ? mount.rotation : 0); null before computed.'),
        'wx': a('Variant', '            wx = unit.x + Angles.trnsx(rotation, x, y) + Angles.trnsx(weaponRotation, 0, -mount.recoil),', 'Beam origin x; null before computed.'),
        'wy': a('Variant', '            wy = unit.y + Angles.trnsy(rotation, x, y) + Angles.trnsy(weaponRotation, 0, -mount.recoil),', 'Beam origin y; null before computed.'),
        'px': a('Variant', '            px = wx + Angles.trnsx(weaponRotation, this.shootX, this.shootY),', 'Beam target x; null before computed.'),
        'py': a('Variant', '            py = wy + Angles.trnsy(weaponRotation, this.shootX, this.shootY);', 'Beam target y; null before computed.'),
        'z_restored': a('bool', '            Draw.z(z);', 'True only when Draw.z(z) ran.'),
        'thrown_error': a('Variant', '    public void draw(Unit unit, WeaponMount mount){', 'SuperThrow/NullPointerException/BeamThrow, else null.'),
        'thrown_stage': a('Variant', '    public void draw(Unit unit, WeaponMount mount){', 'super_draw/unit_actively_building/mount_rotation/mount_recoil/draw_building_beam, else null.'),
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
