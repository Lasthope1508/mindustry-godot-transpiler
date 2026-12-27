"""RepairBeamWeapon.update(Unit,WeaponMount) register (N2925, C8-51 SLOT-C1, MIRROR single-owner). Descriptor/entity frame (main-thread confirmed precedent): super.update/raycastEachWorld/healEffect.at/u.heal are ops descriptors and callee-result inputs; Angles.trnsx/trnsy/within/angle, Vec2 sub/limit/add and Mathf.lerpDelta/num computed for real in GD via existing SourceMathState helpers. Semantics: super first; weaponRotation = unit.rotation - 90 with no baseRotation; cast before mount.shoot snapshot; manual leg clears heal.target, copies aim when canShoot, cone check only when rotate is false, lastEnd sub/limit(range())/add with bullet-null exploding after sub, raycast snap to first same-team damaged building at tile*tilesize with no half-tile offset, targetUnits manual leg is a TODO no-op; strength lerpDelta toward num(autoTarget ? mount.target != null : canShoot); effect timer increments only past canShoot/Building/damaged legs and hard-resets to 0 after at; heal amount left-to-right float32 with recent-damage multiplier only for buildings. FREE-check at HEAD 30991e60: java_method exact/prefix-anchored/shorthand 0-hit, declaration and characteristic body literals 0-hit in exact_exprs (owned generic lines deferred, see below), registry stem and GD symbol 0-hit, planned register/test/proof files absent, N2925 free in ledger/GOAL/registry/git log, ledger 2388 / registry 24994 before slice. MIRROR: java_source contains /type/ (type/weapons/), single-owner bundle; register rebuilds type_slices and type_api_contracts shards (slices before contracts) and the mirror key is verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/weapons/RepairBeamWeapon.java'
PROOF = '/root/C08RepairBeamWeaponUpdateProof'
OWNER = 'SourceWeaponsCoreState.source_repair_beam_weapon_update_state'
PREFIX = 'source_repair_beam_weapon_update_state'
TESTS = ['test_c08_repair_beam_weapon_update_registration', 'test_all_c08_repair_beam_weapon_update_input_evidence_is_exact', 'test_repair_beam_weapon_update_state', 'test_reference_graph_and_actual_c08_repair_beam_weapon_update']
SLICE_SOURCES = ['core/src/mindustry/type/weapons/RepairBeamWeapon.java']
EXACT_EXPRS = ['    public void update(Unit unit, WeaponMount mount){', '        super.update(unit, mount);', '        weaponRotation = unit.rotation - 90,', '        wx = unit.x + Angles.trnsx(weaponRotation, x, y),', '        wy = unit.y + Angles.trnsy(weaponRotation, x, y);', '        HealBeamMount heal = (HealBeamMount)mount;', '        boolean canShoot = mount.shoot;', '        if(!autoTarget){', '            heal.target = null;', '                heal.lastEnd.set(heal.aimX, heal.aimY);', '                if(!rotate && !Angles.within(Angles.angle(wx, wy, heal.aimX, heal.aimY), unit.rotation, shootCone)){', '                    canShoot = false;', '            heal.lastEnd.sub(wx, wy).limit(range()).add(wx, wy);', '            if(targetBuildings){', '                World.raycastEachWorld(wx, wy, heal.lastEnd.x, heal.lastEnd.y, (x, y) -> {', '                    var build = Vars.world.build(x, y);', '                    if(build != null && build.team == unit.team && build.damaged()){', '                        heal.target = build;', '                        heal.lastEnd.set(x * tilesize, y * tilesize);', '        heal.strength = Mathf.lerpDelta(heal.strength, Mathf.num(autoTarget ? mount.target != null : canShoot), 0.2f);', '        if(canShoot && mount.target instanceof Building b && b.damaged() && (heal.effectTimer += Time.delta) >= reload){', '            healEffect.at(b.x, b.y, 0f, healColor, b.block);', '            heal.effectTimer = 0f;', '        if(canShoot && mount.target instanceof Healthc u){', '            float baseAmount = repairSpeed * heal.strength * Time.delta + fractionRepairSpeed * heal.strength * Time.delta * u.maxHealth() / 100f;', '            u.heal((u instanceof Building b && b.wasRecentlyDamaged() ? recentDamageMultiplier : 1f) * baseAmount);']
JAVA_METHOD = 'RepairBeamWeapon.update(Unit,WeaponMount)'
JAVA_CLASS = 'mindustry.type.weapons.RepairBeamWeapon'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['RepairBeamWeapon.update(Unit,WeaponMount) Windows Godot proof -- debt in GOAL.md section 5: the N2925 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor/entity frame (main-thread confirmed precedent): ops descriptors and callee-result inputs, real Angles/Vec2/Mathf math in GD; owned generic lines not re-claimed: @Override, return true;, return false;, }); and closing brace lines.', 'Semantics: super first; weaponRotation = unit.rotation - 90 no baseRotation; cast then mount.shoot snapshot; manual clear/aim/cone/limit/raycast snap at tile*tilesize; strength lerpDelta toward num(auto ? target != null : canShoot); effect timer gated increment and hard reset; heal float32 left-to-right with recent-damage multiplier for buildings only.', 'MIRROR: java_source contains /type/ (type/weapons/), single-owner bundle; register rebuilds type_slices and type_api_contracts shards (slices before contracts) and the mirror key is verified at JSON level.', 'FREE-check at HEAD 30991e60: java_method exact/prefix-anchored/shorthand 0-hit, declaration and characteristic body literals 0-hit in exact_exprs (owned generic lines deferred, see above), registry stem and GD symbol 0-hit, planned register/test/proof files absent, N2925 free in ledger/GOAL/registry/git log, ledger 2388 / registry 24994 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'super_throws': a('bool', '        super.update(unit, mount);', 'True when the super update itself throws before anything is read.'),
        'unit_null': a('bool', '        weaponRotation = unit.rotation - 90,', 'True when unit is null; explodes reading unit.rotation after super.'),
        'unit_x': a('float', '        wx = unit.x + Angles.trnsx(weaponRotation, x, y),', 'Unit x added to the trnsx leg.'),
        'unit_y': a('float', '        wy = unit.y + Angles.trnsy(weaponRotation, x, y);', 'Unit y added to the trnsy leg.'),
        'unit_rotation': a('float', '        weaponRotation = unit.rotation - 90,', 'Unit rotation; weaponRotation is this minus 90, no baseRotation.'),
        'unit_team': a('Variant', '                    if(build != null && build.team == unit.team && build.damaged()){', 'Unit team compared against raycast building teams.'),
        'weapon_x': a('float', '        wx = unit.x + Angles.trnsx(weaponRotation, x, y),', 'Weapon x field fed to trnsx.'),
        'weapon_y': a('float', '        wy = unit.y + Angles.trnsy(weaponRotation, x, y);', 'Weapon y field fed to trnsy.'),
        'mount_null': a('bool', '        HealBeamMount heal = (HealBeamMount)mount;', 'True when mount is null; cast passes, mount.shoot explodes.'),
        'mount_is_heal': a('bool', '        HealBeamMount heal = (HealBeamMount)mount;', 'False models a non-HealBeamMount mount; ClassCastException.'),
        'mount_shoot': a('bool', '        boolean canShoot = mount.shoot;', 'Mount shoot snapshot taken after super update.'),
        'mount_target': a('Variant', '        heal.strength = Mathf.lerpDelta(heal.strength, Mathf.num(autoTarget ? mount.target != null : canShoot), 0.2f);', 'Mount target token dict or null, read after super update.'),
        'auto_target': a('bool', '        autoTarget = true;', 'Auto-target flag, initializer default true; false is the manual leg.'),
        'rotate': a('bool', '        rotate = true;', 'Rotate flag, initializer default true; true short-circuits the cone check.'),
        'shoot_cone': a('float', '                if(!rotate && !Angles.within(Angles.angle(wx, wy, heal.aimX, heal.aimY), unit.rotation, shootCone)){', 'Cone margin for the manual aim within check.'),
        'heal_target': a('Variant', '            heal.target = null;', 'Current heal target token before the manual leg clears it.'),
        'heal_aim_x': a('float', '                heal.lastEnd.set(heal.aimX, heal.aimY);', 'Manual aim x copied into lastEnd when canShoot.'),
        'heal_aim_y': a('float', '                heal.lastEnd.set(heal.aimX, heal.aimY);', 'Manual aim y copied into lastEnd when canShoot.'),
        'heal_last_end_x': a('float', '            heal.lastEnd.sub(wx, wy).limit(range()).add(wx, wy);', 'Current lastEnd x before the manual leg.'),
        'heal_last_end_y': a('float', '            heal.lastEnd.sub(wx, wy).limit(range()).add(wx, wy);', 'Current lastEnd y before the manual leg.'),
        'bullet_null': a('bool', '            heal.lastEnd.sub(wx, wy).limit(range()).add(wx, wy);', 'True when bullet is null; range() explodes after sub, before limit/add.'),
        'bullet_range': a('float', '            heal.lastEnd.sub(wx, wy).limit(range()).add(wx, wy);', 'Bullet range returned by range() for the limit leg.'),
        'target_buildings': a('bool', '    public boolean targetBuildings = false, targetUnits = true;', 'Target-buildings flag, default false; gates the raycast snap.'),
        'target_units': a('bool', '    public boolean targetBuildings = false, targetUnits = true;', 'Target-units flag, default true; manual leg is a TODO no-op.'),
        'raycast_builds': a('Dictionary', '                    var build = Vars.world.build(x, y);', 'Map of tile key to building token dict or absent for null build.'),
        'heal_strength': a('float', '        heal.strength = Mathf.lerpDelta(heal.strength, Mathf.num(autoTarget ? mount.target != null : canShoot), 0.2f);', 'Current beam strength before lerpDelta.'),
        'heal_effect_timer': a('float', '        if(canShoot && mount.target instanceof Building b && b.damaged() && (heal.effectTimer += Time.delta) >= reload){', 'Current effect timer before the periodic effect leg.'),
        'time_delta': a('float', '        if(canShoot && mount.target instanceof Building b && b.damaged() && (heal.effectTimer += Time.delta) >= reload){', 'Time.delta for lerp, effect timer and heal amount.'),
        'reload': a('float', '        reload = 1f;', 'Reload threshold, initializer default 1.'),
        'heal_effect_null': a('bool', '            healEffect.at(b.x, b.y, 0f, healColor, b.block);', 'True when healEffect is null; at explodes after timer increment.'),
        'heal_color': a('Variant', '            healEffect.at(b.x, b.y, 0f, healColor, b.block);', 'Heal color forwarded to the effect at call.'),
        'heal_effect_throws': a('bool', '            healEffect.at(b.x, b.y, 0f, healColor, b.block);', 'True when healEffect.at itself throws; timer not reset.'),
        'heal_throws': a('bool', '            u.heal((u instanceof Building b && b.wasRecentlyDamaged() ? recentDamageMultiplier : 1f) * baseAmount);', 'True when the heal call itself throws.'),
        'repair_speed': a('float', '    public float repairSpeed = 0.3f;', 'Repair speed, default 0.3.'),
        'fraction_repair_speed': a('float', '    public float fractionRepairSpeed = 0f;', 'Fraction repair speed, default 0.'),
        'recent_damage_multiplier': a('float', '    public float recentDamageMultiplier = 0.1f;', 'Recent-damage multiplier, default 0.1.'),
    }
    method_outputs = {
        'ops': a('Array', '        super.update(unit, mount);', 'Ordered op descriptors: super_update, raycast, effect, heal.'),
        'weapon_rotation': a('Variant', '        weaponRotation = unit.rotation - 90,', 'Unit rotation minus 90, or null before computed.'),
        'wx': a('Variant', '        wx = unit.x + Angles.trnsx(weaponRotation, x, y),', 'Weapon world x, or null before computed.'),
        'wy': a('Variant', '        wy = unit.y + Angles.trnsy(weaponRotation, x, y);', 'Weapon world y, or null before computed.'),
        'can_shoot': a('Variant', '        boolean canShoot = mount.shoot;', 'Shoot snapshot, possibly turned off by the cone leg.'),
        'heal_target': a('Variant', '                        heal.target = build;', 'Heal target after manual clear and possible raycast snap.'),
        'last_end_x': a('float', '                        heal.lastEnd.set(x * tilesize, y * tilesize);', 'Last end x after limit or snap, tile times tilesize on snap.'),
        'last_end_y': a('float', '                        heal.lastEnd.set(x * tilesize, y * tilesize);', 'Last end y after limit or snap.'),
        'aim_angle': a('Variant', '                if(!rotate && !Angles.within(Angles.angle(wx, wy, heal.aimX, heal.aimY), unit.rotation, shootCone)){', 'Manual aim angle when the cone check computed it, else null.'),
        'within_result': a('Variant', '                if(!rotate && !Angles.within(Angles.angle(wx, wy, heal.aimX, heal.aimY), unit.rotation, shootCone)){', 'Within result when computed, else null.'),
        'raycast_cells': a('Array', '                World.raycastEachWorld(wx, wy, heal.lastEnd.x, heal.lastEnd.y, (x, y) -> {', 'Bresenham tile cells visited in order.'),
        'strength': a('float', '        heal.strength = Mathf.lerpDelta(heal.strength, Mathf.num(autoTarget ? mount.target != null : canShoot), 0.2f);', 'Beam strength after lerpDelta.'),
        'strength_num': a('Variant', '        heal.strength = Mathf.lerpDelta(heal.strength, Mathf.num(autoTarget ? mount.target != null : canShoot), 0.2f);', 'Lerp target 1 or 0 from the auto/manual leg.'),
        'effect_timer': a('float', '            heal.effectTimer = 0f;', 'Effect timer after increment and possible hard reset to 0.'),
        'effect_fired': a('bool', '            healEffect.at(b.x, b.y, 0f, healColor, b.block);', 'True only when the heal effect at call completed.'),
        'base_amount': a('Variant', '            float baseAmount = repairSpeed * heal.strength * Time.delta + fractionRepairSpeed * heal.strength * Time.delta * u.maxHealth() / 100f;', 'Heal base amount when the heal leg entered, else null.'),
        'heal_amount': a('Variant', '            u.heal((u instanceof Building b && b.wasRecentlyDamaged() ? recentDamageMultiplier : 1f) * baseAmount);', 'Amount passed to heal, multiplier applied, else null.'),
        'thrown_error': a('Variant', '        super.update(unit, mount);', 'Thrown error token or null.'),
        'thrown_stage': a('Variant', '        super.update(unit, mount);', 'Stage where the throw happened, or null.'),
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
        ('N2925', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2925', {})
    source_symbols.upsert_source_slice(GODOT, 'N2925', dict(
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
