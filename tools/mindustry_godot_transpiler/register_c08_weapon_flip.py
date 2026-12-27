"""Weapon.flip() register (N2917, C8-50 SLOT-B1, MIRROR bundle). Descriptor frame: the shoot pattern copy and flip are callee ops. The four field assignments land before shoot.copy, the copy is assigned before shoot.flip so the original pattern is never flipped, a null shoot throws after the assignments, and baseRotation negation keeps signed zero in float32. FREE-check at HEAD b3629b5a: java_method exact/prefix/bare 0-hit for all five B1 methods (prefix anchored at entry start), characteristic body literals and declarations 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2917 free in ledger/GOAL/registry, ledger 2380 / registry 24507 before slice. MIRROR bundle: bundle java_source contains /type/, so after all five register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Weapon.java'
PROOF = '/root/C08WeaponFlipProof'
OWNER = 'SourceWeaponsCoreState.source_weapon_flip_state'
PREFIX = 'source_weapon_flip_state'
TESTS = ['test_c08_weapon_flip_registration', 'test_all_c08_weapon_flip_input_evidence_is_exact', 'test_weapon_flip_state', 'test_reference_graph_and_actual_c08_weapon_flip']
SLICE_SOURCES = ['core/src/mindustry/type/Weapon.java']
EXACT_EXPRS = ['    public void flip(){', '        x *= -1;', '        shootX *= -1;', '        baseRotation *= -1f;', '        flipSprite = !flipSprite;', '        shoot = shoot.copy();', '        shoot.flip();']
JAVA_METHOD = 'Weapon.flip()'
JAVA_CLASS = 'mindustry.type.Weapon'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Weapon.flip() Windows Godot proof -- debt in GOAL.md section 5: the N2917 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame (main-thread confirmed precedent): pattern copy/flip callee ops; owned generic lines not re-claimed: closing brace line.', 'Semantics: x, shootX and baseRotation negate in float32 with negative zero kept; flipSprite toggles; copy assigned before flip so the original pattern is untouched; shoot null throws after four assignments; copy throw keeps the original assigned; flip throw keeps the copy assigned.', 'Bundled-slice note: the five N2917 methods (Weapon.addStats(UnitType,Table); Weapon.flip(); Weapon.copy(); Weapon.load(); Weapon.toString()) have their own register scripts merging into the SAME N2917 ledger entry; merge idempotent and order preserving, registered in bundle order.', "MIRROR bundle: bundle java_source contains /type/, so after all five register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD b3629b5a: java_method exact/prefix/bare 0-hit for all five B1 methods (prefix anchored at entry start), characteristic body literals and declarations 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2917 free in ledger/GOAL/registry, ledger 2380 / registry 24507 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'x': a('float', '        x *= -1;', 'Weapon x field, negated in float32.'),
        'shoot_x': a('float', '        shootX *= -1;', 'Weapon shootX field, negated in float32.'),
        'base_rotation': a('float', '        baseRotation *= -1f;', 'Weapon baseRotation field, negated in float32 with signed zero kept.'),
        'flip_sprite': a('bool', '        flipSprite = !flipSprite;', 'Weapon flipSprite field, toggled.'),
        'shoot': a('Variant', '        shoot = shoot.copy();', 'Shoot pattern token or null; null throws at shoot.copy after the four assignments.'),
        'shoot_copy_result': a('Variant', '        shoot = shoot.copy();', 'shoot.copy callee result assigned before the flip.'),
        'shoot_copy_throws': a('bool', '        shoot = shoot.copy();', 'True when shoot.copy throws, keeping the original pattern assigned.'),
        'shoot_flip_throws': a('bool', '        shoot.flip();', 'True when the copy flip throws, keeping the copy assigned.'),
    }
    method_outputs = {
        'ops': a('Array', '        shoot = shoot.copy();', 'Ordered descriptor ops: shoot_copy on the original, then shoot_flip on the copy.'),
        'x': a('float', '        x *= -1;', 'Negated x in float32.'),
        'shoot_x': a('float', '        shootX *= -1;', 'Negated shootX in float32.'),
        'base_rotation': a('float', '        baseRotation *= -1f;', 'Negated baseRotation in float32, negative zero from positive zero.'),
        'flip_sprite': a('bool', '        flipSprite = !flipSprite;', 'Toggled flipSprite.'),
        'shoot': a('Variant', '        shoot = shoot.copy();', 'The copy after assignment, the original when copy throws, null when shoot was null.'),
        'original_shoot_flipped': a('bool', '        shoot.flip();', 'True only if the copy result is the original pattern itself.'),
        'thrown_error': a('Variant', '    public void flip(){', 'NullPointerException for a null shoot, RuntimeException for a callee throw, else null.'),
        'thrown_stage': a('Variant', '    public void flip(){', 'shoot_copy or shoot_flip, else null.'),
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
        ('N2917', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2917', {})
    source_symbols.upsert_source_slice(GODOT, 'N2917', dict(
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
