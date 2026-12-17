"""Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) (N2827, bundled).

Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) is one of the five methods of N2827 (research C8-40 SLOT-B10, Tier B, MIRROR).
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
PROOF = '/root/C08PlanetRenderSectorsProof'
OWNER = 'SourceContentRegistryRuntimeState.source_planet_render_sectors_state'
PREFIX = 'source_planet_render_sectors_state'
TESTS = ['test_c08_planet_render_sectors_registration', 'test_all_c08_planet_render_sectors_input_evidence_is_exact', 'test_planet_render_sectors_state', 'test_reference_graph_and_actual_c08_planet_render_sectors']
SLICE_SOURCES = ['core/src/mindustry/type/Planet.java']
EXACT_EXPRS = ['    public void renderSectors(VertexBatch3D batch, Camera3D cam, PlanetParams params){', '        batch.proj().mul(getTransform(mat));', '        if(params.renderer != null){', '            params.renderer.renderSectors(this);', '        float scaledOutlineRad = outlineRad * radius;', '        Vec3 tile = intersect(cam.getMouseRay(), scaledOutlineRad);', '        Shaders.planetGrid.mouse.lerp(tile == null ? Vec3.Zero : tile.sub(position).rotate(Vec3.Y, getRotation()), 0.2f);', '        shader.bind();', '        shader.setUniformMatrix4("u_proj", cam.combined.val);', '        shader.setUniformMatrix4("u_trans", getTransform(mat).val);', '        shader.apply();', '        mesh.render(shader, Gl.lines);']
JAVA_METHOD = 'Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams)'
JAVA_CLASS = 'mindustry.type.Planet'
DEFERRED = ['Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) Windows Godot proof -- debt in GOAL.md section 5: the N2827 proof runs headless on Linux here and waits for a Windows Godot run.', 'Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) FREE-check 6 steps at HEAD 17dfed44 (2026-12-17): java_method full-form + prefix + bare shorthand 0-hit, decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2827 free. No twin.', 'Frame (research C8-40 SLOT-B10): entity-descriptor confirmed by main thread at numbering N2827, slot KEPT not withdrawn to C11 (Renderer N2765 precedent: verifiable runtime state); no F1-F6, no twin-register.', 'DEVIATION: sixth SLOT-B10 method Teams.updateActive(Team) STOPPED at FREE-check -- already ported by N2399 (java_method Teams.updateActive()/Teams(), GD SourceTeamsRuntimeState.source_teams_update_active_state exists, decl+body credited); shorthand-credit twin like N2825 place/placeLoadout, not twin-registered without main-thread approval. Slice is 5 methods.', "Bundled-slice note: the five N2827 methods (Planet.fill(VertexBatch3D, Sector, Color, float), Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams), Planet.setPlane(Sector, PlaneBatch3D), UnitType.applyOutlineColor(Unit), UnitType.applyColor(Unit)) have their own register scripts merging into the SAME N2827 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.", "MIRROR bundle: bundle java_source contains /type/ (Planet, UnitType), so after all five register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) live side effects are descriptor ops only; no live planet/unit/batch object is ported. proj mul getTransform first; params.renderer.renderSectors only when renderer non-null; mouse lerps 0.2 toward Vec3.Zero on null intersect tile else (tile - position) rotated Y by getRotation degrees; getTransform evaluated twice (proj + u_trans); bind, u_proj, u_trans, apply, mesh.render Gl.lines in that order.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'renderer_present': a('bool', '        if(params.renderer != null){', 'Source-backed Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) input renderer_present.'),
        'outline_rad': a('float', '        float scaledOutlineRad = outlineRad * radius;', 'Source-backed Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) input outline_rad.'),
        'radius': a('float', '        float scaledOutlineRad = outlineRad * radius;', 'Source-backed Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) input radius.'),
        'tile': a('Variant', '        Vec3 tile = intersect(cam.getMouseRay(), scaledOutlineRad);', 'Source-backed Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) input tile.'),
        'position': a('Vector3', '        Shaders.planetGrid.mouse.lerp(tile == null ? Vec3.Zero : tile.sub(position).rotate(Vec3.Y, getRotation()), 0.2f);', 'Source-backed Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) input position.'),
        'rotation': a('float', '        Shaders.planetGrid.mouse.lerp(tile == null ? Vec3.Zero : tile.sub(position).rotate(Vec3.Y, getRotation()), 0.2f);', 'Source-backed Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) input rotation.'),
        'mouse': a('Vector3', '        Shaders.planetGrid.mouse.lerp(tile == null ? Vec3.Zero : tile.sub(position).rotate(Vec3.Y, getRotation()), 0.2f);', 'Source-backed Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) input mouse.'),
        'cam_combined': a('Array', '        shader.setUniformMatrix4("u_proj", cam.combined.val);', 'Source-backed Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) input cam_combined.'),
        'transform_val': a('Array', '        shader.setUniformMatrix4("u_trans", getTransform(mat).val);', 'Source-backed Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) input transform_val.'),
    }
    method_outputs = {
        'ops': a('Array', '        mesh.render(shader, Gl.lines);', 'Source-backed Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) output ops.'),
        'scaled_outline_rad': a('float', '        float scaledOutlineRad = outlineRad * radius;', 'Source-backed Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) output scaled_outline_rad.'),
        'mouse': a('Vector3', '        Shaders.planetGrid.mouse.lerp(tile == null ? Vec3.Zero : tile.sub(position).rotate(Vec3.Y, getRotation()), 0.2f);', 'Source-backed Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) output mouse.'),
        'mouse_target': a('Vector3', '        Shaders.planetGrid.mouse.lerp(tile == null ? Vec3.Zero : tile.sub(position).rotate(Vec3.Y, getRotation()), 0.2f);', 'Source-backed Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) output mouse_target.'),
        'get_transform_calls': a('int', '        shader.setUniformMatrix4("u_trans", getTransform(mat).val);', 'Source-backed Planet.renderSectors(VertexBatch3D, Camera3D, PlanetParams) output get_transform_calls.'),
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
