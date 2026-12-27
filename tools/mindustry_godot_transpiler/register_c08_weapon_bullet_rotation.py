"""Weapon.bulletRotation(Unit,WeaponMount,float,float) register (N2916, C8-50 SLOT-A1, MIRROR bundle). TWIN-REGISTER: the declaration and the return body are already exact_exprs of N838 and N862, quoted there as evidence for the bulletRotation call inside Weapon.bullet/update, and the body is also in N2541; no GD function existed and java_method was 0-hit, the same evidence-only shape as Net.client/N804 taken at N2887. This register claims NO exact_exprs for the method and names owners N838/N862/N2541. Descriptor frame: rotate true returns unit.rotation + mount.rotation with no baseRotation and without reading bullet position or aim; rotate false returns Angles.angle(bulletX, bulletY, mount.aimX, mount.aimY) + (unit.rotation - unit.angleTo(mount.aimX, mount.aimY)) + baseRotation with no angle normalization, evaluated left to right so a null mount throws on mount.aimX before unit.rotation is read. FREE-check at HEAD 92e204ca: java_method exact/prefix/bare 0-hit for all six A1 methods, characteristic body literals and declarations 0-hit in exact_exprs except the bulletRotation twin pair, registry stems and GD symbols 0-hit, planned files absent, N2916 free in ledger/GOAL/registry, ledger 2379 / registry 24429 before slice. MIRROR bundle: bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule, including the two io/ TypeIO owners) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Weapon.java'
PROOF = '/root/C08WeaponBulletRotationProof'
OWNER = 'SourceWeaponsCoreState.source_weapon_bullet_rotation_state'
PREFIX = 'source_weapon_bullet_rotation_state'
TESTS = ['test_c08_weapon_bullet_rotation_registration', 'test_all_c08_weapon_bullet_rotation_input_evidence_is_exact', 'test_weapon_bullet_rotation_state', 'test_reference_graph_and_actual_c08_weapon_bullet_rotation']
SLICE_SOURCES = ['core/src/mindustry/type/Weapon.java']
EXACT_EXPRS = []
JAVA_METHOD = 'Weapon.bulletRotation(Unit,WeaponMount,float,float)'
JAVA_CLASS = 'mindustry.type.Weapon'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Weapon.bulletRotation(Unit,WeaponMount,float,float) Windows Godot proof -- debt in GOAL.md section 5: the N2916 proof runs headless on Linux here and waits for a Windows Godot run.', 'TWIN-REGISTER: declaration and return body already owned as exact_exprs by N838 and N862 (evidence for the bulletRotation call in Weapon.bullet/update), body also in N2541; this slice claims no exact_exprs for the method and does not re-claim the owned lines. Owned generic lines not re-claimed: the twin declaration, return and closing brace lines.', 'Descriptor frame (main-thread confirmed precedent): Angles.angle and Position.angleTo computed with the port angle helper already used by the update_aim shoot_angle leg; semantics: rotate leg adds unit and mount rotation only, baseRotation and bullet/aim unread; fixed leg angle(bullet to aim) + (unit rotation - angle(unit to aim)) + baseRotation, no normalization, left-to-right null order mount.aimX before unit.rotation.', 'Bundled-slice note: the six N2916 methods (TypeIO.writePayload(Writes,Payload); TypeIO.readPayload(Reads); Weapon.hasStats(UnitType); Weapon.findTarget(Unit,float,float,float,boolean,boolean); Weapon.checkTarget(Unit,Teamc,float,float,float); Weapon.bulletRotation(Unit,WeaponMount,float,float)) have their own register scripts merging into the SAME N2916 ledger entry; merge idempotent and order preserving. The exact-empty twin bulletRotation registers last and combined fields are reordered to draft order afterwards.', "MIRROR bundle: bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule, including the two io/ TypeIO owners) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 92e204ca: java_method exact/prefix/bare 0-hit for all six A1 methods, characteristic body literals and declarations 0-hit in exact_exprs except the bulletRotation twin pair, registry stems and GD symbols 0-hit, planned files absent, N2916 free in ledger/GOAL/registry, ledger 2379 / registry 24429 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'rotate': a('bool', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'Weapon rotate field selecting the leg.'),
        'unit_null': a('bool', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'True for a null unit, throwing on unit.rotation at its evaluation point.'),
        'unit_rotation': a('float', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'Unit rotation in degrees, never normalized.'),
        'unit_x': a('float', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'Unit x for angleTo in the fixed leg.'),
        'unit_y': a('float', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'Unit y for angleTo in the fixed leg.'),
        'mount_null': a('bool', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'True for a null mount, throwing on mount.rotation or mount.aimX by leg.'),
        'mount_rotation': a('float', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'Mount rotation in degrees for the rotate leg.'),
        'mount_aim_x': a('float', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'Mount aim x for the fixed leg.'),
        'mount_aim_y': a('float', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'Mount aim y for the fixed leg.'),
        'bullet_x': a('float', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'Bullet spawn x for the fixed leg; unread in the rotate leg.'),
        'bullet_y': a('float', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'Bullet spawn y for the fixed leg; unread in the rotate leg.'),
        'base_rotation': a('float', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'Weapon baseRotation, added only in the fixed leg.'),
    }
    method_outputs = {
        'bullet_rotation': a('Variant', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'Computed rotation in float32 with no normalization; null on throw.'),
        'angle_bullet_to_aim': a('Variant', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'Angles.angle(bulletX, bulletY, aimX, aimY) in the fixed leg, else null.'),
        'angle_unit_to_aim': a('Variant', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'unit.angleTo(aimX, aimY) in the fixed leg, else null.'),
        'base_rotation_added': a('bool', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'True only in the fixed leg.'),
        'bullet_position_read': a('bool', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'True only in the fixed leg; the rotate leg never reads bulletX/bulletY.'),
        'aim_read': a('bool', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'True only in the fixed leg; the rotate leg never reads the aim.'),
        'thrown_error': a('Variant', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'NullPointerException for a null unit or mount at its evaluation point, else null.'),
        'thrown_stage': a('Variant', '    protected float bulletRotation(Unit unit, WeaponMount mount, float bulletX, float bulletY){', 'unit_rotation, mount_rotation or mount_aim_x by leg and evaluation order, else null.'),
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
        ('N2916', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2916', {})
    source_symbols.upsert_source_slice(GODOT, 'N2916', dict(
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
