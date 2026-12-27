"""MineWeapon.update(Unit,WeaponMount) register (N2920, C8-50 SLOT-B4, MIRROR bundle). Descriptor frame. Semantics: mount shoot=false and rotate=true assigned before the unit is read, so mount null throws mount_shoot with nothing assigned and unit null throws unit_mining after both assigns; mining aim is mineTile drawx then drawy from two separate mineTile calls, so a null second call keeps the assigned aimX; front aim is unit pos plus trns(rotation-90, x, y) plus trns(weaponRotation, shootX, shootY) with weaponRotation = unit.rotation - 90 + baseRotation unnormalized, float32; super update last on both legs, its throw keeps the assigned aim. FREE-check at HEAD 9ee49ff6: java_method exact/prefix/bare 0-hit for all three B4 methods, characteristic body literals 0-hit in exact_exprs (owned generic lines deferred, see below), registry stems and GD symbols 0-hit, planned files absent, N2920 free in ledger/GOAL/registry, ledger 2383 / registry 24753 before slice. MIRROR bundle: bundle java_source contains /type/, so after all three register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/weapons/MineWeapon.java'
PROOF = '/root/C08MineWeaponUpdateProof'
OWNER = 'SourceWeaponsCoreState.source_mine_weapon_update_state'
PREFIX = 'source_mine_weapon_update_state'
TESTS = ['test_c08_mine_weapon_update_registration', 'test_all_c08_mine_weapon_update_input_evidence_is_exact', 'test_mine_weapon_update_state', 'test_reference_graph_and_actual_c08_mine_weapon_update']
SLICE_SOURCES = ['core/src/mindustry/type/weapons/MineWeapon.java']
EXACT_EXPRS = ['        if(unit.mining()){', '            mount.aimX = unit.mineTile().drawx();', '            mount.aimY = unit.mineTile().drawy();']
JAVA_METHOD = 'MineWeapon.update(Unit,WeaponMount)'
JAVA_CLASS = 'mindustry.type.weapons.MineWeapon'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['MineWeapon.update(Unit,WeaponMount) Windows Godot proof -- debt in GOAL.md section 5: the N2920 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame (main-thread confirmed precedent): callee-result inputs and ops descriptors; owned generic lines not re-claimed: declaration line and the shared mount assign, weaponRotation, front trns aim and super update lines are verbatim identical to the BuildWeapon sibling claimed in this same N2920 bundle, closing brace lines.', 'Semantics: mount shoot=false and rotate=true assigned before the unit is read, so mount null throws mount_shoot with nothing assigned and unit null throws unit_mining after both assigns; mining aim is mineTile drawx then drawy from two separate mineTile calls, so a null second call keeps the assigned aimX; front aim is unit pos plus trns(rotation-90, x, y) plus trns(weaponRotation, shootX, shootY) with weaponRotation = unit.rotation - 90 + baseRotation unnormalized, float32; super update last on both legs, its throw keeps the assigned aim.', 'Bundled-slice note: the three N2920 methods (BuildWeapon.update(Unit,WeaponMount); MineWeapon.update(Unit,WeaponMount); PointDefenseWeapon.shoot(Unit,WeaponMount,float,float,float)) have their own register scripts merging into the SAME N2920 ledger entry; merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/, so after all three register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 9ee49ff6: java_method exact/prefix/bare 0-hit for all three B4 methods, characteristic body literals 0-hit in exact_exprs (owned generic lines deferred, see below), registry stems and GD symbols 0-hit, planned files absent, N2920 free in ledger/GOAL/registry, ledger 2383 / registry 24753 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'unit_null': a('bool', '        if(unit.mining()){', 'True for a null unit; mining throws after the mount assigns.'),
        'mount_null': a('bool', '        if(unit.mining()){', 'True for a null mount; the shoot assign throws first.'),
        'mount_shoot': a('bool', '        if(unit.mining()){', 'Mount shoot flag before the update, forced false.'),
        'mount_rotate': a('bool', '        if(unit.mining()){', 'Mount rotate flag before the update, forced true.'),
        'mining': a('bool', '        if(unit.mining()){', 'unit.mining result selecting the tile aim leg.'),
        'mine_tile_first': a('Variant', '            mount.aimX = unit.mineTile().drawx();', 'First mineTile call result with drawx, or null.'),
        'mine_tile_second': a('Variant', '            mount.aimY = unit.mineTile().drawy();', 'Second mineTile call result with drawy, or null.'),
        'unit_x': a('float', '            mount.aimX = unit.mineTile().drawx();', 'Unit x for the front aim leg.'),
        'unit_y': a('float', '            mount.aimY = unit.mineTile().drawy();', 'Unit y for the front aim leg.'),
        'unit_rotation': a('float', '        if(unit.mining()){', 'Unit rotation, minus 90 in both trns legs, unnormalized.'),
        'weapon_x': a('float', '            mount.aimX = unit.mineTile().drawx();', 'Weapon x offset in the first trns leg.'),
        'weapon_y': a('float', '            mount.aimY = unit.mineTile().drawy();', 'Weapon y offset in the first trns leg.'),
        'shoot_x': a('float', '            mount.aimX = unit.mineTile().drawx();', 'Shoot x offset in the second trns leg.'),
        'shoot_y': a('float', '            mount.aimY = unit.mineTile().drawy();', 'Shoot y offset in the second trns leg.'),
        'base_rotation': a('float', '        if(unit.mining()){', 'Base rotation added after rotation minus 90.'),
        'mount_aim_x': a('float', '            mount.aimX = unit.mineTile().drawx();', 'Mount aim x before the update.'),
        'mount_aim_y': a('float', '            mount.aimY = unit.mineTile().drawy();', 'Mount aim y before the update.'),
        'super_throws': a('bool', '        if(unit.mining()){', 'True when super update throws after the aim assigns.'),
    }
    method_outputs = {
        'ops': a('Array', '        if(unit.mining()){', 'The super update op when reached.'),
        'mount_shoot': a('bool', '        if(unit.mining()){', 'Mount shoot after the update, false unless the mount was null.'),
        'mount_rotate': a('bool', '        if(unit.mining()){', 'Mount rotate after the update, true unless the mount was null.'),
        'aim_x': a('float', '            mount.aimX = unit.mineTile().drawx();', 'Mount aim x after the leg that ran.'),
        'aim_y': a('float', '            mount.aimY = unit.mineTile().drawy();', 'Mount aim y after the leg that ran.'),
        'weapon_rotation': a('Variant', '        if(unit.mining()){', 'unit.rotation - 90 + baseRotation float32 on the front leg, else null.'),
        'super_called': a('bool', '        if(unit.mining()){', 'True when super update was reached.'),
        'thrown_error': a('Variant', '        if(unit.mining()){', 'NullPointerException or SuperThrow token, else null.'),
        'thrown_stage': a('Variant', '        if(unit.mining()){', 'mount_shoot, unit_mining, mine_tile_drawx, mine_tile_drawy or super_update.'),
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
