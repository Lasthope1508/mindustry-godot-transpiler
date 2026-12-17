"""Planet.setPlane(Sector, PlaneBatch3D) (N2827, bundled).

Planet.setPlane(Sector, PlaneBatch3D) is one of the five methods of N2827 (research C8-40 SLOT-B10, Tier B, MIRROR).
Frame: entity-descriptor confirmed by main thread at numbering N2827, slot KEPT not withdrawn to C11 (Renderer N2765 precedent: verifiable runtime state); no F1-F6, no twin-register.
DEVIATION: sixth SLOT-B10 method Teams.updateActive(Team) STOPPED at FREE-check -- already ported by N2399 (java_method Teams.updateActive()/Teams(), GD SourceTeamsRuntimeState.source_teams_update_active_state exists, decl+body credited); shorthand-credit twin like N2825 place/placeLoadout, not twin-registered without main-thread approval. Slice is 5 methods.
FREE-check 6 steps at HEAD 17dfed44 (2026-12-17): java_method full-form + prefix + bare shorthand 0-hit, decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2827 free. No twin.
Bundled-slice note: the five N2827 methods (Planet.fill(VertexBatch3D, Sector, Color, float), Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams), Planet.setPlane(Sector, PlaneBatch3D), UnitType.applyOutlineColor(Unit), UnitType.applyColor(Unit)) have their own register scripts merging into the SAME N2827 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.
MIRROR bundle: bundle java_source contains /type/ (Planet, UnitType), so after all five register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.
GD home: SourceContentRegistryRuntimeState.gd (Java order around siblings).
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Planet.java'
PROOF = '/root/C08PlanetSetPlaneProof'
OWNER = 'SourceContentRegistryRuntimeState.source_planet_set_plane_state'
PREFIX = 'source_planet_set_plane_state'
TESTS = ['test_c08_planet_set_plane_registration', 'test_all_c08_planet_set_plane_input_evidence_is_exact', 'test_planet_set_plane_state', 'test_reference_graph_and_actual_c08_planet_set_plane']
SLICE_SOURCES = ['core/src/mindustry/type/Planet.java']
EXACT_EXPRS = ['    public void setPlane(Sector sector, PlaneBatch3D projector){', '        float rotation = -getRotation();', '        float length = 0.01f;', '        projector.setPlane(', '            Tmp.v33.set(sector.tile.v).setLength((outlineRad + length) * radius).rotate(Vec3.Y, rotation).add(position),', '            sector.plane.project(Tmp.v32.set(sector.tile.v).add(Vec3.Y)).sub(sector.tile.v, radius).rotate(Vec3.Y, rotation).nor(),', '            Tmp.v31.set(Tmp.v32).rotate(Vec3.Y, -rotation).add(sector.tile.v).rotate(sector.tile.v, 90).sub(sector.tile.v).rotate(Vec3.Y, rotation).nor()']
JAVA_METHOD = 'Planet.setPlane(Sector, PlaneBatch3D)'
JAVA_CLASS = 'mindustry.type.Planet'
DEFERRED = ['Planet.setPlane(Sector, PlaneBatch3D) Windows Godot proof -- debt in GOAL.md section 5: the N2827 proof runs headless on Linux here and waits for a Windows Godot run.', 'Planet.setPlane(Sector, PlaneBatch3D) FREE-check 6 steps at HEAD 17dfed44 (2026-12-17): java_method full-form + prefix + bare shorthand 0-hit, decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2827 free. No twin.', 'Frame (research C8-40 SLOT-B10): entity-descriptor confirmed by main thread at numbering N2827, slot KEPT not withdrawn to C11 (Renderer N2765 precedent: verifiable runtime state); no F1-F6, no twin-register.', 'DEVIATION: sixth SLOT-B10 method Teams.updateActive(Team) STOPPED at FREE-check -- already ported by N2399 (java_method Teams.updateActive()/Teams(), GD SourceTeamsRuntimeState.source_teams_update_active_state exists, decl+body credited); shorthand-credit twin like N2825 place/placeLoadout, not twin-registered without main-thread approval. Slice is 5 methods.', "Bundled-slice note: the five N2827 methods (Planet.fill(VertexBatch3D, Sector, Color, float), Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams), Planet.setPlane(Sector, PlaneBatch3D), UnitType.applyOutlineColor(Unit), UnitType.applyColor(Unit)) have their own register scripts merging into the SAME N2827 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.", "MIRROR bundle: bundle java_source contains /type/ (Planet, UnitType), so after all five register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'Planet.setPlane(Sector, PlaneBatch3D) live side effects are descriptor ops only; no live planet/unit/batch object is ported. rotation = -getRotation(); origin = tile.v setLength((outlineRad + 0.01) * radius) rotated Y by rotation plus position; face = (plane.project(tile.v + up) - tile.v * radius) rotated Y then nor; right reuses the face vector: rotate Y by -rotation, add tile.v, rotate about tile.v 90 degrees, sub tile.v, rotate Y by rotation, nor. plane.project is a callee-result descriptor input.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'tile_v': a('Vector3', '            Tmp.v33.set(sector.tile.v).setLength((outlineRad + length) * radius).rotate(Vec3.Y, rotation).add(position),', 'Source-backed Planet.setPlane(Sector, PlaneBatch3D) input tile_v.'),
        'outline_rad': a('float', '            Tmp.v33.set(sector.tile.v).setLength((outlineRad + length) * radius).rotate(Vec3.Y, rotation).add(position),', 'Source-backed Planet.setPlane(Sector, PlaneBatch3D) input outline_rad.'),
        'radius': a('float', '            Tmp.v33.set(sector.tile.v).setLength((outlineRad + length) * radius).rotate(Vec3.Y, rotation).add(position),', 'Source-backed Planet.setPlane(Sector, PlaneBatch3D) input radius.'),
        'position': a('Vector3', '            Tmp.v33.set(sector.tile.v).setLength((outlineRad + length) * radius).rotate(Vec3.Y, rotation).add(position),', 'Source-backed Planet.setPlane(Sector, PlaneBatch3D) input position.'),
        'rotation': a('float', '        float rotation = -getRotation();', 'Source-backed Planet.setPlane(Sector, PlaneBatch3D) input rotation.'),
        'plane_projected': a('Vector3', '            sector.plane.project(Tmp.v32.set(sector.tile.v).add(Vec3.Y)).sub(sector.tile.v, radius).rotate(Vec3.Y, rotation).nor(),', 'Source-backed Planet.setPlane(Sector, PlaneBatch3D) input plane_projected.'),
    }
    method_outputs = {
        'origin': a('Vector3', '            Tmp.v33.set(sector.tile.v).setLength((outlineRad + length) * radius).rotate(Vec3.Y, rotation).add(position),', 'Source-backed Planet.setPlane(Sector, PlaneBatch3D) output origin.'),
        'face': a('Vector3', '            sector.plane.project(Tmp.v32.set(sector.tile.v).add(Vec3.Y)).sub(sector.tile.v, radius).rotate(Vec3.Y, rotation).nor(),', 'Source-backed Planet.setPlane(Sector, PlaneBatch3D) output face.'),
        'right': a('Vector3', '            Tmp.v31.set(Tmp.v32).rotate(Vec3.Y, -rotation).add(sector.tile.v).rotate(sector.tile.v, 90).sub(sector.tile.v).rotate(Vec3.Y, rotation).nor()', 'Source-backed Planet.setPlane(Sector, PlaneBatch3D) output right.'),
        'ops': a('Array', '        projector.setPlane(', 'Source-backed Planet.setPlane(Sector, PlaneBatch3D) output ops.'),
        'rotation': a('float', '        float rotation = -getRotation();', 'Source-backed Planet.setPlane(Sector, PlaneBatch3D) output rotation.'),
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
    entries = [('N2827', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2827', {})
    source_symbols.upsert_source_slice(GODOT, 'N2827', dict(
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
