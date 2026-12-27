"""Weapon.findTarget(Unit,float,float,float,boolean,boolean) register (N2916, C8-50 SLOT-A1, MIRROR bundle). Delegate descriptor frame (main-thread confirmed precedent): Units.closestTarget is a callee-result and the two lambdas are predicate descriptors evaluated on one candidate each. The effective range is range + Math.abs(shootY), so a negative shootY still widens the search; the unit predicate forwards both flags to u.checkTarget(air, ground); the tile predicate short-circuits -- ground false reads neither unit.type nor t.block, targetUnderBlocks true never reads t.block. A null unit throws on unit.team before the callee runs. FREE-check at HEAD 92e204ca: java_method exact/prefix/bare 0-hit for all six A1 methods, characteristic body literals and declarations 0-hit in exact_exprs except the bulletRotation twin pair, registry stems and GD symbols 0-hit, planned files absent, N2916 free in ledger/GOAL/registry, ledger 2379 / registry 24429 before slice. MIRROR bundle: bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule, including the two io/ TypeIO owners) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Weapon.java'
PROOF = '/root/C08WeaponFindTargetProof'
OWNER = 'SourceWeaponsCoreState.source_weapon_find_target_state'
PREFIX = 'source_weapon_find_target_state'
TESTS = ['test_c08_weapon_find_target_registration', 'test_all_c08_weapon_find_target_input_evidence_is_exact', 'test_weapon_find_target_state', 'test_reference_graph_and_actual_c08_weapon_find_target']
SLICE_SOURCES = ['core/src/mindustry/type/Weapon.java']
EXACT_EXPRS = ['    protected Teamc findTarget(Unit unit, float x, float y, float range, boolean air, boolean ground){', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));']
JAVA_METHOD = 'Weapon.findTarget(Unit,float,float,float,boolean,boolean)'
JAVA_CLASS = 'mindustry.type.Weapon'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Weapon.findTarget(Unit,float,float,float,boolean,boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2916 proof runs headless on Linux here and waits for a Windows Godot run.', 'Delegate descriptor frame (main-thread confirmed precedent): Units.closestTarget callee-result, lambda predicates evaluated on supplied candidates; owned generic lines not re-claimed: closing brace line.', 'Semantics: effective range range + abs(shootY) in float32, negative shootY widens; unit predicate forwards air/ground verbatim; tile predicate ground && (targetUnderBlocks || !underBullets) with both short-circuits pinned by read flags; null unit throws at unit.team before the callee; null type flag or null block flag inside an evaluated tile predicate throws at that read.', 'Bundled-slice note: the six N2916 methods (TypeIO.writePayload(Writes,Payload); TypeIO.readPayload(Reads); Weapon.hasStats(UnitType); Weapon.findTarget(Unit,float,float,float,boolean,boolean); Weapon.checkTarget(Unit,Teamc,float,float,float); Weapon.bulletRotation(Unit,WeaponMount,float,float)) have their own register scripts merging into the SAME N2916 ledger entry; merge idempotent and order preserving. The exact-empty twin bulletRotation registers last and combined fields are reordered to draft order afterwards.', "MIRROR bundle: bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule, including the two io/ TypeIO owners) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 92e204ca: java_method exact/prefix/bare 0-hit for all six A1 methods, characteristic body literals and declarations 0-hit in exact_exprs except the bulletRotation twin pair, registry stems and GD symbols 0-hit, planned files absent, N2916 free in ledger/GOAL/registry, ledger 2379 / registry 24429 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'unit_null': a('bool', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'True for a null unit, which throws on unit.team before the callee.'),
        'unit_team': a('Variant', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'Unit team token forwarded to closestTarget.'),
        'x': a('float', '    protected Teamc findTarget(Unit unit, float x, float y, float range, boolean air, boolean ground){', 'Search center x forwarded verbatim.'),
        'y': a('float', '    protected Teamc findTarget(Unit unit, float x, float y, float range, boolean air, boolean ground){', 'Search center y forwarded verbatim.'),
        'target_range': a('float', '    protected Teamc findTarget(Unit unit, float x, float y, float range, boolean air, boolean ground){', 'Base range; effective range adds abs(shootY).'),
        'shoot_y': a('float', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'Weapon shootY field; its absolute value widens the range, sign ignored.'),
        'air': a('bool', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'Air flag forwarded to the unit predicate checkTarget.'),
        'ground': a('bool', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'Ground flag forwarded to the unit predicate and gating the tile predicate.'),
        'target_under_blocks': a('Variant', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'unit.type.targetUnderBlocks flag, or null for a missing type, which throws when the tile predicate reads it.'),
        'candidate_block_under_bullets': a('Variant', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'Candidate tile block underBullets flag, or null for a missing block, which throws when read.'),
        'candidate_unit_check_target': a('Variant', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'Candidate unit checkTarget(air, ground) callee result.'),
        'closest_target_result': a('Variant', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'Units.closestTarget callee result token or null, returned verbatim.'),
    }
    method_outputs = {
        'ops': a('Array', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'Ordered descriptor ops: the closest_target call with team, x, y and effective range; empty when the unit is null.'),
        'effective_range': a('float', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'range + abs(shootY) in float32.'),
        'unit_predicate_air': a('bool', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'Air flag forwarded to the unit predicate.'),
        'unit_predicate_ground': a('bool', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'Ground flag forwarded to the unit predicate.'),
        'candidate_unit_predicate_result': a('Variant', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'Candidate unit predicate result verbatim.'),
        'tile_predicate_result': a('Variant', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'Tile predicate result on the candidate, null when it throws.'),
        'tile_type_read': a('bool', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'True when the tile predicate reads unit.type.targetUnderBlocks; false when ground short-circuits.'),
        'tile_block_read': a('bool', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'True when the tile predicate reads t.block.underBullets; false on either short-circuit.'),
        'result': a('Variant', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'Closest target callee result verbatim, null included and on throw.'),
        'thrown_error': a('Variant', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'NullPointerException for a null unit or a null flag read inside the tile predicate, else null.'),
        'thrown_stage': a('Variant', '        return Units.closestTarget(unit.team, x, y, range + Math.abs(shootY), u -> u.checkTarget(air, ground), t -> ground && (unit.type.targetUnderBlocks || !t.block.underBullets));', 'unit_team, tile_predicate_target_under_blocks or tile_predicate_block, else null.'),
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
