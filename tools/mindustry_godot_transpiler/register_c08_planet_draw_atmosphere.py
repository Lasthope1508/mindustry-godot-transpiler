"""Planet.drawAtmosphere(Mesh,Camera3D) register (N2951, C8-57 SLOT-X3, MIRROR single-owner). Ops-descriptor GL state frame, pure-draw precedent MirrorFilter.draw N2923 / Planet.drawClouds N2924, confirmed once at N2948 numbering, no new frame. Semantics: Gl.depthMask(false) then Blending.additive.apply() first, the shared Shaders.atmosphere takes camera = cam and planet = this, bind() then apply(), atmosphere.render(Shaders.atmosphere, Gl.triangles) with the arc triangles value 4, then Blending.normal.apply() and Gl.depthMask(true) restore last with no try-finally: a throw at the shader assignment, bind, apply or render leaves depth mask false and blending additive. A null shader (Shaders.load not run) explodes at the camera assignment after the GL change; a null cam is assigned untouched and only explodes inside AtmosphereShader.apply() reading camera.position; a null atmosphere mesh explodes at render. FREE-check at HEAD 2e67c5fc: java_method exact/prefix/bare 0-hit, declaration and ten characteristic body literals 0-hit in exact_exprs (owned generic closing line deferred, see below), registry stem and GD symbol 0-hit, planned register/test/proof files absent, N2951 free in ledger/GOAL/registry/git log, ledger 2414 / registry 26001 before slice. MIRROR: java_source contains /type/, single-owner bundle; register rebuilds type_slices and type_api_contracts shards (slices before contracts) and the mirror key is verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Planet.java'
PROOF = '/root/C08PlanetDrawAtmosphereProof'
OWNER = 'SourceContentRegistryRuntimeState.source_planet_draw_atmosphere_state'
PREFIX = 'source_planet_draw_atmosphere_state'
TESTS = ['test_c08_planet_draw_atmosphere_registration', 'test_all_c08_planet_draw_atmosphere_input_evidence_is_exact', 'test_planet_draw_atmosphere_state', 'test_reference_graph_and_actual_c08_planet_draw_atmosphere']
SLICE_SOURCES = ['core/src/mindustry/type/Planet.java']
EXACT_EXPRS = ['    public void drawAtmosphere(Mesh atmosphere, Camera3D cam){', '        //atmosphere does not contribute to depth buffer', '        Gl.depthMask(false);', '        Blending.additive.apply();', '        Shaders.atmosphere.camera = cam;', '        Shaders.atmosphere.planet = this;', '        Shaders.atmosphere.bind();', '        Shaders.atmosphere.apply();', '        atmosphere.render(Shaders.atmosphere, Gl.triangles);', '        Blending.normal.apply();', '        Gl.depthMask(true);']
JAVA_METHOD = 'Planet.drawAtmosphere(Mesh,Camera3D)'
JAVA_CLASS = 'mindustry.type.Planet'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Planet.drawAtmosphere(Mesh,Camera3D) Windows Godot proof -- debt in GOAL.md section 5: the N2951 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor GL state frame, pure-draw precedent MirrorFilter.draw N2923 / Planet.drawClouds N2924, confirmed once at N2948 numbering, no new frame; owned generic lines not re-claimed: closing brace lines.', 'Semantics: Gl.depthMask(false) then Blending.additive.apply() first, shared shader camera/planet assignment, bind, apply, atmosphere.render(shader, Gl.triangles=4), then Blending.normal.apply() and Gl.depthMask(true) last with no try-finally: any throw leaves depth mask false and blending additive. Null shader explodes at the camera assignment after the GL change; null cam is assigned untouched and explodes inside apply() reading camera.position; null atmosphere explodes at render.', 'MIRROR: java_source contains /type/, single-owner bundle; register rebuilds type_slices and type_api_contracts shards (slices before contracts) and the mirror key is verified at JSON level.', 'FREE-check at HEAD 2e67c5fc: java_method exact/prefix/bare 0-hit, declaration and ten characteristic body literals 0-hit in exact_exprs, owned generic closing line deferred without re-claim, registry stem and GD symbol 0-hit, planned files absent, N2951 free in ledger/GOAL/registry/git log, ledger 2414 / registry 26001 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'atmosphere': a('Variant', '    public void drawAtmosphere(Mesh atmosphere, Camera3D cam){', 'The atmosphere mesh token, or null; null explodes at render.'),
        'cam': a('Variant', '        Shaders.atmosphere.camera = cam;', 'Camera assigned to the shared shader untouched, null included.'),
        'planet': a('Variant', '        Shaders.atmosphere.planet = this;', 'This planet token assigned to the shared shader.'),
        'shader_present': a('bool', '        Shaders.atmosphere.camera = cam;', 'Whether Shaders.atmosphere was created by Shaders.load.'),
        'prior_shader_camera': a('Variant', '        Shaders.atmosphere.camera = cam;', 'Shared shader camera before the frame.'),
        'prior_shader_planet': a('Variant', '        Shaders.atmosphere.planet = this;', 'Shared shader planet before the frame.'),
        'prior_depth_mask': a('bool', '        Gl.depthMask(false);', 'Depth mask before the frame; overwritten first.'),
        'prior_blending': a('String', '        Blending.additive.apply();', 'Blending mode before the frame; overwritten second.'),
        'bind_throws': a('bool', '        Shaders.atmosphere.bind();', 'True when the shader bind itself throws.'),
        'apply_throws': a('bool', '        Shaders.atmosphere.apply();', 'True when the shader apply itself throws.'),
        'render_throws': a('bool', '        atmosphere.render(Shaders.atmosphere, Gl.triangles);', 'True when the mesh render itself throws.'),
    }
    method_outputs = {
        'ops': a('Array', '        Gl.depthMask(false);', 'Ordered GL and shader ops for the frame.'),
        'depth_mask': a('bool', '        Gl.depthMask(true);', 'Depth mask after the frame; false when thrown.'),
        'blending': a('String', '        Blending.normal.apply();', 'Blending mode after the frame; additive when thrown.'),
        'shader_camera': a('Variant', '        Shaders.atmosphere.camera = cam;', 'Shared shader camera after the frame.'),
        'shader_planet': a('Variant', '        Shaders.atmosphere.planet = this;', 'Shared shader planet after the frame.'),
        'render_called': a('bool', '        atmosphere.render(Shaders.atmosphere, Gl.triangles);', 'True when the mesh render was reached.'),
        'thrown_error': a('Variant', '        Gl.depthMask(false);', 'NullPointerException or callee throw token, else null.'),
        'thrown_stage': a('Variant', '        Gl.depthMask(false);', 'shader_camera_assign, shader_bind, shader_apply or atmosphere_render when thrown, else null.'),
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
        ('N2951', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2951', {})
    source_symbols.upsert_source_slice(GODOT, 'N2951', dict(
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
