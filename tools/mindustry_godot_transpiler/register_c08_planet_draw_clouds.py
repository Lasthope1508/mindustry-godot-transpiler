"""Planet.drawClouds(PlanetParams,Mat3D,Mat3D) register (N2924, C8-51 SLOT-B2, MIRROR bundle). Presentation-descriptor frame (main-thread confirmed precedent): presentation descriptor, ops descriptors and callee-result inputs. Semantics: if(cloudMesh != null) cloudMesh.render(params, projection, transform) forwarded verbatim in argument order; a null cloud mesh is an absolute no-op even with null params/projection/transform, asymmetric with the unguarded mesh draw at Java 533 (N2921). Null args are forwarded untouched when the mesh is present. FREE-check at HEAD aeb1d4b2: java_method exact/prefix-anchored/shorthand 0-hit for all four B2 methods, declaration and characteristic body literals 0-hit in exact_exprs (owned generic lines deferred, see below), registry stems and GD symbols 0-hit, planned register/test/proof files absent, N2924 free in ledger/GOAL/registry/git log, ledger 2387 / registry 24947 before slice. MIRROR bundle: bundle java_source contains /type/ (all four rows, incl type/weather/), so after all four register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Planet.java'
PROOF = '/root/C08PlanetDrawCloudsProof'
OWNER = 'SourceContentRegistryRuntimeState.source_planet_draw_clouds_state'
PREFIX = 'source_planet_draw_clouds_state'
TESTS = ['test_c08_planet_draw_clouds_registration', 'test_all_c08_planet_draw_clouds_input_evidence_is_exact', 'test_planet_draw_clouds_state', 'test_reference_graph_and_actual_c08_planet_draw_clouds']
SLICE_SOURCES = ['core/src/mindustry/type/Planet.java']
EXACT_EXPRS = ['    public void drawClouds(PlanetParams params, Mat3D projection, Mat3D transform){', '        if(cloudMesh != null){', '            cloudMesh.render(params, projection, transform);']
JAVA_METHOD = 'Planet.drawClouds(PlanetParams,Mat3D,Mat3D)'
JAVA_CLASS = 'mindustry.type.Planet'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Planet.drawClouds(PlanetParams,Mat3D,Mat3D) Windows Godot proof -- debt in GOAL.md section 5: the N2924 proof runs headless on Linux here and waits for a Windows Godot run.', 'Presentation-descriptor frame (main-thread confirmed precedent): presentation descriptor, ops descriptors and callee-result inputs; owned generic lines not re-claimed: closing brace lines.', 'Semantics: if(cloudMesh != null) cloudMesh.render(params, projection, transform) forwarded verbatim in argument order; a null cloud mesh is an absolute no-op even with null params/projection/transform, asymmetric with the unguarded mesh draw at Java 533 (N2921). Null args are forwarded untouched when the mesh is present.', 'Bundled-slice note: the four N2924 methods (Planet.drawClouds(PlanetParams,Mat3D,Mat3D); TeamEntry.displayExtra(Table); RainWeather.drawOver(WeatherState); RainWeather.drawUnder(WeatherState)) have their own register scripts merging into the SAME N2924 ledger entry in one GD home; merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/ (all four rows, incl type/weather/), so after all four register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD aeb1d4b2: java_method exact/prefix-anchored/shorthand 0-hit for all four B2 methods, declaration and characteristic body literals 0-hit in exact_exprs (owned generic lines deferred, see below), registry stems and GD symbols 0-hit, planned register/test/proof files absent, N2924 free in ledger/GOAL/registry/git log, ledger 2387 / registry 24947 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'cloud_mesh': a('Variant', '        if(cloudMesh != null){', 'The cloud mesh field token, or null; null is an absolute no-op.'),
        'params': a('Variant', '            cloudMesh.render(params, projection, transform);', 'PlanetParams forwarded verbatim, null included.'),
        'projection': a('Variant', '            cloudMesh.render(params, projection, transform);', 'Projection Mat3D forwarded verbatim, null included.'),
        'transform': a('Variant', '            cloudMesh.render(params, projection, transform);', 'Transform Mat3D forwarded verbatim, null included.'),
        'render_throws': a('bool', '            cloudMesh.render(params, projection, transform);', 'True when cloudMesh.render itself throws after the forward.'),
    }
    method_outputs = {
        'ops': a('Array', '            cloudMesh.render(params, projection, transform);', 'The cloud_mesh_render op with forwarded args when the cloud mesh is present.'),
        'render_called': a('bool', '        if(cloudMesh != null){', 'True only when the cloud mesh is non-null and render was reached.'),
        'thrown_error': a('Variant', '            cloudMesh.render(params, projection, transform);', 'RenderThrow token when the callee throws, else null; null cloud mesh never throws.'),
        'thrown_stage': a('Variant', '            cloudMesh.render(params, projection, transform);', 'cloud_mesh_render when thrown, else null.'),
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
        ('N2924', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2924', {})
    source_symbols.upsert_source_slice(GODOT, 'N2924', dict(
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
