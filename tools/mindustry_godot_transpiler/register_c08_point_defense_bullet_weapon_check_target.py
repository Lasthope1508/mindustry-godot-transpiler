"""PointDefenseBulletWeapon.checkTarget(Unit,Teamc,float,float,float) register (N2918, C8-50 SLOT-B2, MIRROR bundle). Descriptor frame: the result is the negation of within && enemy team && instanceof Bullet && type != null && hittable, so true means invalid, matching the Weapon.checkTarget contract; x/y are unused and the range is verbatim. within is read first, so a null target throws immediately and a within failure short-circuits every later read; a non-bullet target never reads type; a null type is invalid (true) without throwing. FREE-check at HEAD 2d31746e: java_method exact/prefix/bare 0-hit for all six B2 methods, characteristic body literals 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2918 free in ledger/GOAL/registry, ledger 2381 / registry 24578 before slice. MIRROR bundle: after all six register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/weapons/PointDefenseBulletWeapon.java'
PROOF = '/root/C08PointDefenseBulletWeaponCheckTargetProof'
OWNER = 'SourceWeaponsCoreState.source_point_defense_bullet_weapon_check_target_state'
PREFIX = 'source_point_defense_bullet_weapon_check_target_state'
TESTS = ['test_c08_point_defense_bullet_weapon_check_target_registration', 'test_all_c08_point_defense_bullet_weapon_check_target_input_evidence_is_exact', 'test_point_defense_bullet_weapon_check_target_state', 'test_reference_graph_and_actual_c08_point_defense_bullet_weapon_check_target']
SLICE_SOURCES = ['core/src/mindustry/type/weapons/PointDefenseBulletWeapon.java']
EXACT_EXPRS = ['        return !(target.within(unit, range) && target.team() != unit.team && target instanceof Bullet b && b.type != null && b.type.hittable);']
JAVA_METHOD = 'PointDefenseBulletWeapon.checkTarget(Unit,Teamc,float,float,float)'
JAVA_CLASS = 'mindustry.type.weapons.PointDefenseBulletWeapon'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['PointDefenseBulletWeapon.checkTarget(Unit,Teamc,float,float,float) Windows Godot proof -- debt in GOAL.md section 5: the N2918 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame (main-thread confirmed precedent): callee-result inputs and ops descriptors; owned generic lines not re-claimed: declaration line shared verbatim with the Weapon sibling (owned N2916/N2917), closing brace line.', 'Semantics: result = !(within && team differs && is Bullet && type non-null && hittable); read order within, team, instanceof, type, hittable pinned by read flags; null target throws at target_within with empty ops, null unit throws inside within at within_unit after the op.', 'Bundled-slice note: the six N2918 methods (PointDefenseBulletWeapon.findTarget(Unit,float,float,float,boolean,boolean); PointDefenseBulletWeapon.checkTarget(Unit,Teamc,float,float,float); PointDefenseBulletWeapon.handleBullet(Unit,WeaponMount,Bullet); PointDefenseWeapon.addStats(UnitType,Table); PointDefenseWeapon.findTarget(Unit,float,float,float,boolean,boolean); PointDefenseWeapon.checkTarget(Unit,Teamc,float,float,float)) have their own register scripts merging into the SAME N2918 ledger entry; merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 2d31746e: java_method exact/prefix/bare 0-hit for all six B2 methods, characteristic body literals 0-hit in exact_exprs (declaration lines shared with Weapon are decl-share generic, owned N2916/N2917, not re-claimed), registry stems and GD symbols 0-hit, planned files absent, N2918 free in ledger/GOAL/registry, ledger 2381 / registry 24578 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'unit_null': a('bool', '        return !(target.within(unit, range) && target.team() != unit.team && target instanceof Bullet b && b.type != null && b.type.hittable);', 'True for a null unit; within reads the unit position and throws.'),
        'unit_team': a('Variant', '        return !(target.within(unit, range) && target.team() != unit.team && target instanceof Bullet b && b.type != null && b.type.hittable);', 'Unit team token compared against target.team().'),
        'target': a('Variant', '        return !(target.within(unit, range) && target.team() != unit.team && target instanceof Bullet b && b.type != null && b.type.hittable);', 'Target descriptor or null; null throws at target.within before anything else.'),
        'x': a('float', '    protected boolean checkTarget(Unit unit, Teamc target, float x, float y, float range){', 'X parameter, unused by this override.'),
        'y': a('float', '    protected boolean checkTarget(Unit unit, Teamc target, float x, float y, float range){', 'Y parameter, unused by this override.'),
        'target_range': a('float', '    protected boolean checkTarget(Unit unit, Teamc target, float x, float y, float range){', 'Range used verbatim in within, no shootY widening.'),
    }
    method_outputs = {
        'ops': a('Array', '        return !(target.within(unit, range) && target.team() != unit.team && target instanceof Bullet b && b.type != null && b.type.hittable);', 'Ordered descriptor ops: the within call when the target is non-null.'),
        'within_result': a('Variant', '        return !(target.within(unit, range) && target.team() != unit.team && target instanceof Bullet b && b.type != null && b.type.hittable);', 'target.within(unit, range) callee result, null on throw.'),
        'team_read': a('bool', '        return !(target.within(unit, range) && target.team() != unit.team && target instanceof Bullet b && b.type != null && b.type.hittable);', 'True when target.team() was read; false when within already failed.'),
        'type_read': a('bool', '        return !(target.within(unit, range) && target.team() != unit.team && target instanceof Bullet b && b.type != null && b.type.hittable);', 'True when the bullet type was read; false for non-bullet targets.'),
        'hittable_read': a('bool', '        return !(target.within(unit, range) && target.team() != unit.team && target instanceof Bullet b && b.type != null && b.type.hittable);', 'True when type.hittable was read; false when type is null.'),
        'valid': a('Variant', '        return !(target.within(unit, range) && target.team() != unit.team && target instanceof Bullet b && b.type != null && b.type.hittable);', 'The un-negated validity conjunction, null on throw.'),
        'result': a('Variant', '        return !(target.within(unit, range) && target.team() != unit.team && target instanceof Bullet b && b.type != null && b.type.hittable);', 'Negated validity: true means the target is invalid.'),
        'thrown_error': a('Variant', '        return !(target.within(unit, range) && target.team() != unit.team && target instanceof Bullet b && b.type != null && b.type.hittable);', 'NullPointerException for a null target or null unit, else null.'),
        'thrown_stage': a('Variant', '        return !(target.within(unit, range) && target.team() != unit.team && target instanceof Bullet b && b.type != null && b.type.hittable);', 'target_within or within_unit, else null.'),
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
        ('N2918', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2918', {})
    source_symbols.upsert_source_slice(GODOT, 'N2918', dict(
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
