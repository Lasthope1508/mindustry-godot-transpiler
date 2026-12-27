"""PointDefenseBulletWeapon.findTarget(Unit,float,float,float,boolean,boolean) register (N2918, C8-50 SLOT-B2, MIRROR bundle). Descriptor frame (main-thread confirmed precedent): Groups.bullet.intersect is a callee-result list and the arc Seq.min filter/score lambdas are evaluated for real in GD on bullet descriptors, with arc semantics pinned from Seq.java: sequential scan, min starts at Float.MAX_VALUE, val <= min so the later bullet wins ties, filter rejects before scoring, no candidate returns null. air/ground/shootY are ignored and the range is used verbatim, unlike Weapon.findTarget; the filter excludes same-team, non-hittable and air-only (collidesAir && !collidesTiles) bullets; the score dst2 - damage * damageTargetWeight can go negative. unit.team is read inside the filter, so a null unit with an empty intersect list returns null without throwing. FREE-check at HEAD 2d31746e: java_method exact/prefix/bare 0-hit for all six B2 methods, characteristic body literals 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2918 free in ledger/GOAL/registry, ledger 2381 / registry 24578 before slice. MIRROR bundle: after all six register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/weapons/PointDefenseBulletWeapon.java'
PROOF = '/root/C08PointDefenseBulletWeaponFindTargetProof'
OWNER = 'SourceWeaponsCoreState.source_point_defense_bullet_weapon_find_target_state'
PREFIX = 'source_point_defense_bullet_weapon_find_target_state'
TESTS = ['test_c08_point_defense_bullet_weapon_find_target_registration', 'test_all_c08_point_defense_bullet_weapon_find_target_input_evidence_is_exact', 'test_point_defense_bullet_weapon_find_target_state', 'test_reference_graph_and_actual_c08_point_defense_bullet_weapon_find_target']
SLICE_SOURCES = ['core/src/mindustry/type/weapons/PointDefenseBulletWeapon.java']
EXACT_EXPRS = ['        return Groups.bullet.intersect(x - range, y - range, range*2, range*2).min(b -> b.team != unit.team && b.type().hittable && !(b.type.collidesAir && !b.type.collidesTiles), b -> b.dst2(x, y) - b.damage * damageTargetWeight);']
JAVA_METHOD = 'PointDefenseBulletWeapon.findTarget(Unit,float,float,float,boolean,boolean)'
JAVA_CLASS = 'mindustry.type.weapons.PointDefenseBulletWeapon'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['PointDefenseBulletWeapon.findTarget(Unit,float,float,float,boolean,boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2918 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame (main-thread confirmed precedent): callee-result inputs and ops descriptors; owned generic lines not re-claimed: declaration line shared verbatim with the Weapon sibling (owned N2916/N2917), closing brace line.', 'Semantics: intersect box [x-range, y-range, range*2, range*2] float32; filter b.team != unit.team && b.type().hittable && !(collidesAir && !collidesTiles) with short-circuits pinned (same-team never reads type, non-hittable never reads collides); score dst2 - damage*weight float32; Seq.min <= later wins ties, NaN score never selected; null bullet throws at filter_bullet_team, null unit at filter_unit_team only when a bullet is evaluated, null type at filter_hittable.', 'Bundled-slice note: the six N2918 methods (PointDefenseBulletWeapon.findTarget(Unit,float,float,float,boolean,boolean); PointDefenseBulletWeapon.checkTarget(Unit,Teamc,float,float,float); PointDefenseBulletWeapon.handleBullet(Unit,WeaponMount,Bullet); PointDefenseWeapon.addStats(UnitType,Table); PointDefenseWeapon.findTarget(Unit,float,float,float,boolean,boolean); PointDefenseWeapon.checkTarget(Unit,Teamc,float,float,float)) have their own register scripts merging into the SAME N2918 ledger entry; merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 2d31746e: java_method exact/prefix/bare 0-hit for all six B2 methods, characteristic body literals 0-hit in exact_exprs (declaration lines shared with Weapon are decl-share generic, owned N2916/N2917, not re-claimed), registry stems and GD symbols 0-hit, planned files absent, N2918 free in ledger/GOAL/registry, ledger 2381 / registry 24578 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'unit_null': a('bool', '        return Groups.bullet.intersect(x - range, y - range, range*2, range*2).min(b -> b.team != unit.team && b.type().hittable && !(b.type.collidesAir && !b.type.collidesTiles), b -> b.dst2(x, y) - b.damage * damageTargetWeight);', 'True for a null unit; unit.team is read inside the filter, so an empty intersect list never throws.'),
        'unit_team': a('Variant', '        return Groups.bullet.intersect(x - range, y - range, range*2, range*2).min(b -> b.team != unit.team && b.type().hittable && !(b.type.collidesAir && !b.type.collidesTiles), b -> b.dst2(x, y) - b.damage * damageTargetWeight);', 'Unit team token compared against each bullet team.'),
        'x': a('float', '    protected Teamc findTarget(Unit unit, float x, float y, float range, boolean air, boolean ground){', 'Search center x; the intersect box starts at x - range.'),
        'y': a('float', '    protected Teamc findTarget(Unit unit, float x, float y, float range, boolean air, boolean ground){', 'Search center y; the intersect box starts at y - range.'),
        'target_range': a('float', '    protected Teamc findTarget(Unit unit, float x, float y, float range, boolean air, boolean ground){', 'Range used verbatim, no shootY widening; box size is range*2.'),
        'air': a('bool', '    protected Teamc findTarget(Unit unit, float x, float y, float range, boolean air, boolean ground){', 'Air flag, ignored by this override.'),
        'ground': a('bool', '    protected Teamc findTarget(Unit unit, float x, float y, float range, boolean air, boolean ground){', 'Ground flag, ignored by this override.'),
        'damage_target_weight': a('float', '        return Groups.bullet.intersect(x - range, y - range, range*2, range*2).min(b -> b.team != unit.team && b.type().hittable && !(b.type.collidesAir && !b.type.collidesTiles), b -> b.dst2(x, y) - b.damage * damageTargetWeight);', 'damageTargetWeight field subtracted as damage * weight from dst2.'),
        'bullets': a('Array', '        return Groups.bullet.intersect(x - range, y - range, range*2, range*2).min(b -> b.team != unit.team && b.type().hittable && !(b.type.collidesAir && !b.type.collidesTiles), b -> b.dst2(x, y) - b.damage * damageTargetWeight);', 'Groups.bullet.intersect callee-result bullet descriptors in Seq order.'),
    }
    method_outputs = {
        'ops': a('Array', '        return Groups.bullet.intersect(x - range, y - range, range*2, range*2).min(b -> b.team != unit.team && b.type().hittable && !(b.type.collidesAir && !b.type.collidesTiles), b -> b.dst2(x, y) - b.damage * damageTargetWeight);', 'Ordered descriptor ops: the intersect call with the float32 box.'),
        'intersect_box': a('Array', '        return Groups.bullet.intersect(x - range, y - range, range*2, range*2).min(b -> b.team != unit.team && b.type().hittable && !(b.type.collidesAir && !b.type.collidesTiles), b -> b.dst2(x, y) - b.damage * damageTargetWeight);', 'Intersect box [x-range, y-range, range*2, range*2] in float32.'),
        'evaluated': a('int', '        return Groups.bullet.intersect(x - range, y - range, range*2, range*2).min(b -> b.team != unit.team && b.type().hittable && !(b.type.collidesAir && !b.type.collidesTiles), b -> b.dst2(x, y) - b.damage * damageTargetWeight);', 'How many bullets the Seq.min filter evaluated before finishing or throwing.'),
        'passed_tokens': a('Array', '        return Groups.bullet.intersect(x - range, y - range, range*2, range*2).min(b -> b.team != unit.team && b.type().hittable && !(b.type.collidesAir && !b.type.collidesTiles), b -> b.dst2(x, y) - b.damage * damageTargetWeight);', 'Tokens of bullets passing the filter, in Seq order.'),
        'scores': a('Array', '        return Groups.bullet.intersect(x - range, y - range, range*2, range*2).min(b -> b.team != unit.team && b.type().hittable && !(b.type.collidesAir && !b.type.collidesTiles), b -> b.dst2(x, y) - b.damage * damageTargetWeight);', 'Scores of passing bullets: dst2(x, y) - damage * damageTargetWeight in float32.'),
        'result': a('Variant', '        return Groups.bullet.intersect(x - range, y - range, range*2, range*2).min(b -> b.team != unit.team && b.type().hittable && !(b.type.collidesAir && !b.type.collidesTiles), b -> b.dst2(x, y) - b.damage * damageTargetWeight);', 'Winning bullet token or null when no candidate passes.'),
        'result_score': a('Variant', '        return Groups.bullet.intersect(x - range, y - range, range*2, range*2).min(b -> b.team != unit.team && b.type().hittable && !(b.type.collidesAir && !b.type.collidesTiles), b -> b.dst2(x, y) - b.damage * damageTargetWeight);', 'Winning score, null when there is no winner or on throw.'),
        'thrown_error': a('Variant', '        return Groups.bullet.intersect(x - range, y - range, range*2, range*2).min(b -> b.team != unit.team && b.type().hittable && !(b.type.collidesAir && !b.type.collidesTiles), b -> b.dst2(x, y) - b.damage * damageTargetWeight);', 'NullPointerException for a null bullet, null unit read in the filter or null bullet type, else null.'),
        'thrown_stage': a('Variant', '        return Groups.bullet.intersect(x - range, y - range, range*2, range*2).min(b -> b.team != unit.team && b.type().hittable && !(b.type.collidesAir && !b.type.collidesTiles), b -> b.dst2(x, y) - b.damage * damageTargetWeight);', 'filter_bullet_team, filter_unit_team or filter_hittable, else null.'),
        'thrown_index': a('Variant', '        return Groups.bullet.intersect(x - range, y - range, range*2, range*2).min(b -> b.team != unit.team && b.type().hittable && !(b.type.collidesAir && !b.type.collidesTiles), b -> b.dst2(x, y) - b.damage * damageTargetWeight);', 'Index of the bullet whose filter evaluation threw, else null.'),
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
