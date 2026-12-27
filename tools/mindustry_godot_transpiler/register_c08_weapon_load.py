"""Weapon.load() register (N2917, C8-50 SLOT-B1, MIRROR bundle). Descriptor frame: atlas finds are callee-results assigned field by field in region, heat, cell, outline order, a null name stringifies into the find names but forwards raw to each part load, and every part has turretShading cleared before it loads. FREE-check at HEAD b3629b5a: java_method exact/prefix/bare 0-hit for all five B1 methods (prefix anchored at entry start), characteristic body literals and declarations 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2917 free in ledger/GOAL/registry, ledger 2380 / registry 24507 before slice. MIRROR bundle: bundle java_source contains /type/, so after all five register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Weapon.java'
PROOF = '/root/C08WeaponLoadProof'
OWNER = 'SourceWeaponsCoreState.source_weapon_load_state'
PREFIX = 'source_weapon_load_state'
TESTS = ['test_c08_weapon_load_registration', 'test_all_c08_weapon_load_input_evidence_is_exact', 'test_weapon_load_state', 'test_reference_graph_and_actual_c08_weapon_load']
SLICE_SOURCES = ['core/src/mindustry/type/Weapon.java']
EXACT_EXPRS = ['    public void load(){', '        region = Core.atlas.find(name);', '        heatRegion = Core.atlas.find(name + "-heat");', '        cellRegion = Core.atlas.find(name + "-cell");', '        outlineRegion = Core.atlas.find(name + "-outline");', '        for(var part : parts){', '            part.turretShading = false;', '            part.load(name);']
JAVA_METHOD = 'Weapon.load()'
JAVA_CLASS = 'mindustry.type.Weapon'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Weapon.load() Windows Godot proof -- debt in GOAL.md section 5: the N2917 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame (main-thread confirmed precedent): atlas find callee-results, part load ops; owned generic lines not re-claimed: closing brace lines.', 'Semantics: finds run region, heat, cell, outline with name, name-heat, name-cell, name-outline; null name finds null, null-heat, null-cell, null-outline but parts receive raw null; a throwing find keeps earlier regions and later fields keep prior values; part shading clears before its load; a null or throwing part leaves later parts untouched.', 'Bundled-slice note: the five N2917 methods (Weapon.addStats(UnitType,Table); Weapon.flip(); Weapon.copy(); Weapon.load(); Weapon.toString()) have their own register scripts merging into the SAME N2917 ledger entry; merge idempotent and order preserving, registered in bundle order.', "MIRROR bundle: bundle java_source contains /type/, so after all five register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD b3629b5a: java_method exact/prefix/bare 0-hit for all five B1 methods (prefix anchored at entry start), characteristic body literals and declarations 0-hit in exact_exprs, registry stems and GD symbols 0-hit, planned files absent, N2917 free in ledger/GOAL/registry, ledger 2380 / registry 24507 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'name': a('Variant', '        region = Core.atlas.find(name);', 'Weapon name or null; stringified for atlas finds, forwarded raw to parts.'),
        'atlas_find_results': a('Array', '        region = Core.atlas.find(name);', 'The four atlas find callee results in region, heat, cell, outline order.'),
        'atlas_find_throw_index': a('int', '        region = Core.atlas.find(name);', 'Index of the find that throws, or -1; earlier regions stay assigned.'),
        'current_region': a('Variant', '        region = Core.atlas.find(name);', 'Region value kept when its find throws or never runs.'),
        'current_heat_region': a('Variant', '        heatRegion = Core.atlas.find(name + "-heat");', 'Heat region value kept when its find throws or never runs.'),
        'current_cell_region': a('Variant', '        cellRegion = Core.atlas.find(name + "-cell");', 'Cell region value kept when its find throws or never runs.'),
        'current_outline_region': a('Variant', '        outlineRegion = Core.atlas.find(name + "-outline");', 'Outline region value kept when its find throws.'),
        'parts': a('Array', '        for(var part : parts){', 'Draw part tokens in order, null entries throw at the shading assignment.'),
        'part_load_throw_index': a('int', '            part.load(name);', 'Index of the part whose load throws, or -1; its shading is already cleared.'),
    }
    method_outputs = {
        'ops': a('Array', '            part.load(name);', 'Ordered descriptor ops: four atlas finds, then one part_load per part reached.'),
        'region': a('Variant', '        region = Core.atlas.find(name);', 'Region after the first find, or the kept value on throw.'),
        'heat_region': a('Variant', '        heatRegion = Core.atlas.find(name + "-heat");', 'Heat region after the second find, or the kept value.'),
        'cell_region': a('Variant', '        cellRegion = Core.atlas.find(name + "-cell");', 'Cell region after the third find, or the kept value.'),
        'outline_region': a('Variant', '        outlineRegion = Core.atlas.find(name + "-outline");', 'Outline region after the fourth find, or the kept value.'),
        'parts_state': a('Array', '            part.turretShading = false;', 'Per-part shading and status: untouched, shading_cleared or loaded.'),
        'thrown_error': a('Variant', '    public void load(){', 'NullPointerException for a null part, RuntimeException for a callee throw, else null.'),
        'thrown_stage': a('Variant', '    public void load(){', 'atlas_find, part_turret_shading or part_load, else null.'),
        'thrown_index': a('Variant', '    public void load(){', 'Index of the throwing find or part, else null.'),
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
