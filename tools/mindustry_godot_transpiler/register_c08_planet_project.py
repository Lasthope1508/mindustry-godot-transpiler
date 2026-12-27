"""Planet.project(Sector,Camera3D,Vec3) register (N2921, C8-51 SLOT-A1, MIRROR bundle). Delegate/accessor descriptor frame. Semantics: One chained mutate: out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position), then cam.project(mutated out) whose callee result is returned verbatim (no identity assumption with out). outlineRad is PlanetRenderer.outlineRad (1.17f) carried by the frame; the product is float32. Arc Vec3.setLength2 keeps a zero vector at zero and skips scaling when already at length. Explosion order: sector null at sector.tile, tile null at tile.v, out null at the set call after sector.tile.v was read (scaled length not yet computed), cam null at cam.project after out was fully mutated. FREE-check at HEAD 85707a25: java_method exact/prefix-anchored/shorthand 0-hit for all five A1 methods, declaration and characteristic body literals 0-hit in exact_exprs (owned generic lines deferred, see below), registry stems and GD symbols 0-hit, planned register/test/proof files absent, N2921 free in ledger/GOAL/registry/git log, ledger 2384 / registry 24839 before slice. MIRROR bundle: bundle java_source contains /type/ (all five rows), so after all five register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners across both GD homes (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Planet.java'
PROOF = '/root/C08PlanetProjectProof'
OWNER = 'SourceContentRegistryRuntimeState.source_planet_project_state'
PREFIX = 'source_planet_project_state'
TESTS = ['test_c08_planet_project_registration', 'test_all_c08_planet_project_input_evidence_is_exact', 'test_planet_project_state', 'test_reference_graph_and_actual_c08_planet_project']
SLICE_SOURCES = ['core/src/mindustry/type/Planet.java']
EXACT_EXPRS = ['    public Vec3 project(Sector sector, Camera3D cam, Vec3 out){', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));']
JAVA_METHOD = 'Planet.project(Sector,Camera3D,Vec3)'
JAVA_CLASS = 'mindustry.type.Planet'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Planet.project(Sector,Camera3D,Vec3) Windows Godot proof -- debt in GOAL.md section 5: the N2921 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame (main-thread confirmed precedent): delegate/accessor descriptor, callee-result inputs and ops descriptors; owned generic lines not re-claimed: closing brace lines.', 'Semantics: One chained mutate: out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position), then cam.project(mutated out) whose callee result is returned verbatim (no identity assumption with out). outlineRad is PlanetRenderer.outlineRad (1.17f) carried by the frame; the product is float32. Arc Vec3.setLength2 keeps a zero vector at zero and skips scaling when already at length. Explosion order: sector null at sector.tile, tile null at tile.v, out null at the set call after sector.tile.v was read (scaled length not yet computed), cam null at cam.project after out was fully mutated.', 'Bundled-slice note: the five N2921 methods (Planet.draw(PlanetParams,Mat3D,Mat3D); Planet.project(Sector,Camera3D,Vec3); StatusEffect.draw(Unit,float); UnitType.drawSoftShadow(Unit); UnitType.drawSoftShadow(Unit,float)) have their own register scripts merging into the SAME N2921 ledger entry across two GD homes; merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/ (all five rows), so after all five register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners across both GD homes (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 85707a25: java_method exact/prefix-anchored/shorthand 0-hit for all five A1 methods, declaration and characteristic body literals 0-hit in exact_exprs (owned generic lines deferred, see below), registry stems and GD symbols 0-hit, planned register/test/proof files absent, N2921 free in ledger/GOAL/registry/git log, ledger 2384 / registry 24839 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'sector_null': a('bool', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));', 'True for a null sector; sector.tile throws first, out untouched.'),
        'tile_null': a('bool', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));', 'True for a null sector.tile; reading tile.v throws, out untouched.'),
        'tile_v': a('Vector3', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));', 'sector.tile.v direction copied into out by set.'),
        'out_null': a('bool', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));', 'True for a null out; the set call throws after tile.v was read.'),
        'out_before': a('Vector3', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));', 'Out value before the call, kept when sector/tile throws.'),
        'outline_rad': a('float', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));', 'PlanetRenderer.outlineRad static, carried by the frame.'),
        'radius': a('float', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));', 'Planet radius field; outline_rad * radius is float32.'),
        'rotation': a('float', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));', 'getRotation() result in degrees, negated for the Y rotate.'),
        'position': a('Vector3', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));', 'Planet position added last.'),
        'cam_null': a('bool', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));', 'True for a null cam; cam.project throws after out mutated.'),
        'cam_project_result': a('Variant', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));', 'cam.project callee result returned verbatim.'),
        'cam_project_throws': a('bool', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));', 'True when cam.project throws after out mutated.'),
    }
    method_outputs = {
        'out_after': a('Variant', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));', 'Mutated out vector, out_before on early throw, null when out was null.'),
        'scaled_length': a('Variant', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));', 'outline_rad * radius float32, null before setLength is reached.'),
        'result': a('Variant', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));', 'cam.project callee result, else null.'),
        'thrown_error': a('Variant', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));', 'NullPointerException or CamProjectThrow token, else null.'),
        'thrown_stage': a('Variant', '        return cam.project(out.set(sector.tile.v).setLength(outlineRad * radius).rotate(Vec3.Y, -getRotation()).add(position));', 'sector_tile, sector_tile_v, out_set or cam_project.'),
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
        ('N2921', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2921', {})
    source_symbols.upsert_source_slice(GODOT, 'N2921', dict(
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
