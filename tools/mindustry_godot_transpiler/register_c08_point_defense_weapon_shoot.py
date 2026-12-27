"""PointDefenseWeapon.shoot(Unit,WeaponMount,float,float,float) register (N2920, C8-50 SLOT-B4, MIRROR bundle). Descriptor frame. Semantics: mount null throws mount_target; a null or non bullet target returns as an absolute no-op with recoil and heat untouched; bulletDamage is bullet.damage times unit.damageMultiplier times rules unitDamage evaluated left to right in float32, bullet null before unit null; target damage strictly greater than bulletDamage is set down by bulletDamage with damage read twice, equal or less removes the target with no zero setter; beam, shoot and hit effects then the shoot sound with the random input run in order, any throw cuts the later effects and the recoil and heat hard assign of 1. FREE-check at HEAD 9ee49ff6: java_method exact/prefix/bare 0-hit for all three B4 methods, characteristic body literals 0-hit in exact_exprs (owned generic lines deferred, see below), registry stems and GD symbols 0-hit, planned files absent, N2920 free in ledger/GOAL/registry, ledger 2383 / registry 24753 before slice. MIRROR bundle: bundle java_source contains /type/, so after all three register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/weapons/PointDefenseWeapon.java'
PROOF = '/root/C08PointDefenseWeaponShootProof'
OWNER = 'SourceWeaponsCoreState.source_point_defense_weapon_shoot_state'
PREFIX = 'source_point_defense_weapon_shoot_state'
TESTS = ['test_c08_point_defense_weapon_shoot_registration', 'test_all_c08_point_defense_weapon_shoot_input_evidence_is_exact', 'test_point_defense_weapon_shoot_state', 'test_reference_graph_and_actual_c08_point_defense_weapon_shoot']
SLICE_SOURCES = ['core/src/mindustry/type/weapons/PointDefenseWeapon.java']
EXACT_EXPRS = ['        if(!(mount.target instanceof Bullet target)) return;', '        float bulletDamage = bullet.damage * unit.damageMultiplier() * state.rules.unitDamage(unit.team);', '        if(target.damage() > bulletDamage){', '            target.damage(target.damage() - bulletDamage);', '        beamEffect.at(shootX, shootY, rotation, color, new Vec2().set(target));', '        bullet.shootEffect.at(shootX, shootY, rotation, color);', '        bullet.hitEffect.at(target.x, target.y, color);', '        shootSound.at(shootX, shootY, Mathf.random(0.9f, 1.1f));']
JAVA_METHOD = 'PointDefenseWeapon.shoot(Unit,WeaponMount,float,float,float)'
JAVA_CLASS = 'mindustry.type.weapons.PointDefenseWeapon'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['PointDefenseWeapon.shoot(Unit,WeaponMount,float,float,float) Windows Godot proof -- debt in GOAL.md section 5: the N2920 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame (main-thread confirmed precedent): callee-result inputs and ops descriptors; owned generic lines not re-claimed: declaration line shared verbatim with the Weapon shoot family, target.remove(); owned by nine slices, mount.recoil = 1f; owned N845/N867, mount.heat = 1f; owned N843, closing brace lines.', 'Semantics: mount null throws mount_target; a null or non bullet target returns as an absolute no-op with recoil and heat untouched; bulletDamage is bullet.damage times unit.damageMultiplier times rules unitDamage evaluated left to right in float32, bullet null before unit null; target damage strictly greater than bulletDamage is set down by bulletDamage with damage read twice, equal or less removes the target with no zero setter; beam, shoot and hit effects then the shoot sound with the random input run in order, any throw cuts the later effects and the recoil and heat hard assign of 1.', 'Bundled-slice note: the three N2920 methods (BuildWeapon.update(Unit,WeaponMount); MineWeapon.update(Unit,WeaponMount); PointDefenseWeapon.shoot(Unit,WeaponMount,float,float,float)) have their own register scripts merging into the SAME N2920 ledger entry; merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/, so after all three register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 9ee49ff6: java_method exact/prefix/bare 0-hit for all three B4 methods, characteristic body literals 0-hit in exact_exprs (owned generic lines deferred, see below), registry stems and GD symbols 0-hit, planned files absent, N2920 free in ledger/GOAL/registry, ledger 2383 / registry 24753 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'mount_null': a('bool', '        if(!(mount.target instanceof Bullet target)) return;', 'True for a null mount; mount.target throws first.'),
        'mount_target': a('Variant', '        if(!(mount.target instanceof Bullet target)) return;', 'Mount target descriptor with is_bullet, damage, x and y, or null.'),
        'bullet_null': a('bool', '        float bulletDamage = bullet.damage * unit.damageMultiplier() * state.rules.unitDamage(unit.team);', 'True for a null bullet; bullet.damage throws before the unit read.'),
        'bullet_damage': a('float', '        float bulletDamage = bullet.damage * unit.damageMultiplier() * state.rules.unitDamage(unit.team);', 'Bullet damage field, first factor.'),
        'unit_null': a('bool', '        float bulletDamage = bullet.damage * unit.damageMultiplier() * state.rules.unitDamage(unit.team);', 'True for a null unit; damageMultiplier throws after the bullet read.'),
        'unit_damage_multiplier': a('float', '        float bulletDamage = bullet.damage * unit.damageMultiplier() * state.rules.unitDamage(unit.team);', 'Unit damage multiplier, second factor.'),
        'unit_team': a('Variant', '        float bulletDamage = bullet.damage * unit.damageMultiplier() * state.rules.unitDamage(unit.team);', 'Unit team passed to rules unitDamage.'),
        'unit_damage_result': a('float', '        float bulletDamage = bullet.damage * unit.damageMultiplier() * state.rules.unitDamage(unit.team);', 'Rules unitDamage callee result, third factor.'),
        'color': a('Variant', '        beamEffect.at(shootX, shootY, rotation, color, new Vec2().set(target));', 'Weapon color passed to the three effects.'),
        'shoot_x': a('float', '        beamEffect.at(shootX, shootY, rotation, color, new Vec2().set(target));', 'Shoot x for beam, shoot effect and sound.'),
        'shoot_y': a('float', '        beamEffect.at(shootX, shootY, rotation, color, new Vec2().set(target));', 'Shoot y for beam, shoot effect and sound.'),
        'rotation': a('float', '        beamEffect.at(shootX, shootY, rotation, color, new Vec2().set(target));', 'Rotation for beam and shoot effects.'),
        'random_result': a('float', '        shootSound.at(shootX, shootY, Mathf.random(0.9f, 1.1f));', 'Mathf.random(0.9f, 1.1f) callee result for the sound pitch.'),
        'beam_effect_null': a('bool', '        beamEffect.at(shootX, shootY, rotation, color, new Vec2().set(target));', 'True for a null beam effect.'),
        'shoot_effect_null': a('bool', '        bullet.shootEffect.at(shootX, shootY, rotation, color);', 'True for a null bullet shoot effect.'),
        'hit_effect_null': a('bool', '        bullet.hitEffect.at(target.x, target.y, color);', 'True for a null bullet hit effect.'),
        'shoot_sound_null': a('bool', '        shootSound.at(shootX, shootY, Mathf.random(0.9f, 1.1f));', 'True for a null shoot sound.'),
        'beam_effect_throws': a('bool', '        beamEffect.at(shootX, shootY, rotation, color, new Vec2().set(target));', 'True when the beam effect throws.'),
        'shoot_effect_throws': a('bool', '        bullet.shootEffect.at(shootX, shootY, rotation, color);', 'True when the shoot effect throws.'),
        'hit_effect_throws': a('bool', '        bullet.hitEffect.at(target.x, target.y, color);', 'True when the hit effect throws.'),
        'shoot_sound_throws': a('bool', '        shootSound.at(shootX, shootY, Mathf.random(0.9f, 1.1f));', 'True when the shoot sound throws.'),
        'mount_recoil': a('float', '        if(!(mount.target instanceof Bullet target)) return;', 'Mount recoil before the shot.'),
        'mount_heat': a('float', '        if(!(mount.target instanceof Bullet target)) return;', 'Mount heat before the shot.'),
    }
    method_outputs = {
        'ops': a('Array', '        beamEffect.at(shootX, shootY, rotation, color, new Vec2().set(target));', 'Damage or remove op then the four effect ops in order.'),
        'bullet_damage': a('Variant', '        float bulletDamage = bullet.damage * unit.damageMultiplier() * state.rules.unitDamage(unit.team);', 'Computed bullet damage float32, null before it is computed.'),
        'target_damage_after': a('Variant', '            target.damage(target.damage() - bulletDamage);', 'Damage value set on the strictly greater leg, else null.'),
        'target_removed': a('bool', '        if(target.damage() > bulletDamage){', 'True when the equal or less leg removed the target.'),
        'damage_reads': a('int', '        if(target.damage() > bulletDamage){', 'Target damage getter reads: two on the setter leg, one on remove.'),
        'mount_recoil': a('float', '        if(!(mount.target instanceof Bullet target)) return;', 'Mount recoil after the shot, hard assigned 1 on completion.'),
        'mount_heat': a('float', '        if(!(mount.target instanceof Bullet target)) return;', 'Mount heat after the shot, hard assigned 1 on completion.'),
        'thrown_error': a('Variant', '        if(!(mount.target instanceof Bullet target)) return;', 'NullPointerException or effect throw token, else null.'),
        'thrown_stage': a('Variant', '        if(!(mount.target instanceof Bullet target)) return;', 'mount_target, bullet_damage, unit_damage_multiplier or an effect stage.'),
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
        ('N2920', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2920', {})
    source_symbols.upsert_source_slice(GODOT, 'N2920', dict(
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
