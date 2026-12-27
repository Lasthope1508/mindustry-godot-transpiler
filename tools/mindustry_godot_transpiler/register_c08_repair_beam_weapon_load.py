"""RepairBeamWeapon.load() register (N2919, C8-50 SLOT-B3, MIRROR bundle). Descriptor frame. Semantics: super_load op first, super throw skips every find and keeps all four regions; fixed atlas names laser-white, laser-white-end, laser-top, laser-top-end assigned sequentially, a throwing find keeps prior regions and later fields keep old values; null find results assign verbatim. FREE-check at HEAD 0e7f232e: java_method exact/prefix/bare 0-hit for all six B3 methods, characteristic body literals 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2919 free in ledger/GOAL/registry, ledger 2382 / registry 24668 before slice. MIRROR bundle: after all six register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/weapons/RepairBeamWeapon.java'
PROOF = '/root/C08RepairBeamWeaponLoadProof'
OWNER = 'SourceWeaponsCoreState.source_repair_beam_weapon_load_state'
PREFIX = 'source_repair_beam_weapon_load_state'
TESTS = ['test_c08_repair_beam_weapon_load_registration', 'test_all_c08_repair_beam_weapon_load_input_evidence_is_exact', 'test_repair_beam_weapon_load_state', 'test_reference_graph_and_actual_c08_repair_beam_weapon_load']
SLICE_SOURCES = ['core/src/mindustry/type/weapons/RepairBeamWeapon.java']
EXACT_EXPRS = ['        laser = Core.atlas.find("laser-white");', '        laserEnd = Core.atlas.find("laser-white-end");', '        laserTop = Core.atlas.find("laser-top");', '        laserTopEnd = Core.atlas.find("laser-top-end");']
JAVA_METHOD = 'RepairBeamWeapon.load()'
JAVA_CLASS = 'mindustry.type.weapons.RepairBeamWeapon'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['RepairBeamWeapon.load() Windows Godot proof -- debt in GOAL.md section 5: the N2919 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame (main-thread confirmed precedent): callee-result inputs and ops descriptors; owned generic lines not re-claimed: declaration line shared verbatim with the Weapon sibling (owned N2916/N2917/N2544), super.load(); and super.init(); generic lines, closing brace line.', 'Semantics: super_load op first, super throw skips every find and keeps all four regions; fixed atlas names laser-white, laser-white-end, laser-top, laser-top-end assigned sequentially, a throwing find keeps prior regions and later fields keep old values; null find results assign verbatim.', 'Bundled-slice note: the six N2919 methods (RepairBeamWeapon.addStats(UnitType,Table); RepairBeamWeapon.load(); RepairBeamWeapon.findTarget(Unit,float,float,float,boolean,boolean); RepairBeamWeapon.checkTarget(Unit,Teamc,float,float,float); RepairBeamWeapon.shoot(Unit,WeaponMount,float,float,float); RepairBeamWeapon.init()) have their own register scripts merging into the SAME N2919 ledger entry; merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 0e7f232e: java_method exact/prefix/bare 0-hit for all six B3 methods, characteristic body literals 0-hit in exact_exprs (declaration lines shared with Weapon are decl-share generic, not re-claimed; super.load(); owned by 4 slices and super.init(); by 40, both deferred), registry stems and GD symbols 0-hit, planned files absent, N2919 free in ledger/GOAL/registry, ledger 2382 / registry 24668 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'super_throws': a('bool', '        super.load();', 'True when super.load throws; no atlas find runs.'),
        'atlas_find_results': a('Array', '        laser = Core.atlas.find("laser-white");', 'Atlas find callee results in laser, laserEnd, laserTop, laserTopEnd order.'),
        'atlas_find_throw_index': a('int', '        laser = Core.atlas.find("laser-white");', 'Index of the throwing find, -1 for none.'),
        'current_laser': a('Variant', '        laser = Core.atlas.find("laser-white");', 'Laser region before the call, kept when its find never returns.'),
        'current_laser_end': a('Variant', '        laserEnd = Core.atlas.find("laser-white-end");', 'Laser end region before the call.'),
        'current_laser_top': a('Variant', '        laserTop = Core.atlas.find("laser-top");', 'Laser top region before the call.'),
        'current_laser_top_end': a('Variant', '        laserTopEnd = Core.atlas.find("laser-top-end");', 'Laser top end region before the call.'),
    }
    method_outputs = {
        'ops': a('Array', '        super.load();', 'Ordered ops: super_load then the four fixed-name atlas finds.'),
        'laser': a('Variant', '        laser = Core.atlas.find("laser-white");', 'Laser region after the call.'),
        'laser_end': a('Variant', '        laserEnd = Core.atlas.find("laser-white-end");', 'Laser end region after the call.'),
        'laser_top': a('Variant', '        laserTop = Core.atlas.find("laser-top");', 'Laser top region after the call.'),
        'laser_top_end': a('Variant', '        laserTopEnd = Core.atlas.find("laser-top-end");', 'Laser top end region after the call.'),
        'thrown_error': a('Variant', '        super.load();', 'Throw token for super or a find, else null.'),
        'thrown_stage': a('Variant', '        super.load();', 'super_load or atlas_find, else null.'),
        'thrown_index': a('Variant', '        laser = Core.atlas.find("laser-white");', 'Throwing find index, else null.'),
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
        ('N2919', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2919', {})
    source_symbols.upsert_source_slice(GODOT, 'N2919', dict(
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
