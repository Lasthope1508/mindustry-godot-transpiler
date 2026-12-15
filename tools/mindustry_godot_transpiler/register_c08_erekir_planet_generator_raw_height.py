"""ErekirPlanetGenerator.rawHeight(Vec3) register (N2787, bundled).

ErekirPlanetGenerator.rawHeight(Vec3) is one of the six bundled planet-generator methods of N2787 (batch C8-62, C8-38 SLOT-B10, Tier B, canonical-only).
Main thread CONFIRMED the noise-value precomputed frame at N2787 numbering (2026-12-15, precedent B8 N2785 / B9 N2786): noise results arrive precomputed, the bit-exact Simplex/Rand callee bodies are NOT ported or quoted, and GD computes every arithmetic/branch in exact Java order. postGenerate delegates to the already-ported BaseGenerator sibling by descriptor, its body is not re-quoted.
rawHeight is a noise-value descriptor: GD computes 1/heightScl and the +10 offsets, returns the precomputed Simplex result.

NOT a twin-register: java_method `ErekirPlanetGenerator.rawHeight(Vec3)` is 0-hit in the ledger (exact and shorthand forms) and the decl+body pair is 0-hit in ledger exact_exprs (FREE-check at HEAD 817b92b6). One slice source for the method itself: core/src/mindustry/maps/planet/ErekirPlanetGenerator.java.

Bundled-slice note: this script registers ONLY ErekirPlanetGenerator.rawHeight(Vec3). The other five methods of N2787 (ErekirPlanetGenerator.getHeight(Vec3); ErekirPlanetGenerator.getColor(Vec3, Color); ErekirPlanetGenerator.rawHeight(Vec3); ErekirPlanetGenerator.rawTemp(Vec3); SerpuloPlanetGenerator.onSectorLost(Sector); SerpuloPlanetGenerator.postGenerate(Tiles)) have their own register scripts and merge into the SAME N2787 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2786 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. Canonical-only: bundle java_source contains no /type/, no merged type contract.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/planet/ErekirPlanetGenerator.java'
JAVA_CLASS = 'mindustry.maps.planet.ErekirPlanetGenerator'
PROOF = '/root/C08ErekirPlanetGeneratorRawHeightProof'
OWNER = 'SourcePlanetGeneratorState.source_erekir_planet_generator_raw_height_state'
PREFIX = 'source_erekir_planet_generator_raw_height'
TESTS = ['test_c08_erekir_planet_generator_raw_height_registration', 'test_all_c08_erekir_planet_generator_raw_height_input_evidence_is_exact', 'test_erekir_planet_generator_raw_height_state', 'test_reference_graph_and_actual_c08_erekir_planet_generator_raw_height']
SLICE_SOURCES = ['core/src/mindustry/maps/planet/ErekirPlanetGenerator.java']
EXACT_EXPRS = ['    float rawHeight(Vec3 position){', '        return Simplex.noise3d(seed, octaves, persistence, 1f/heightScl, 10f + position.x, 10f + position.y, 10f + position.z);']
JAVA_METHOD = 'ErekirPlanetGenerator.rawHeight(Vec3)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ErekirPlanetGenerator.rawHeight(Vec3) Windows Godot proof -- debt in GOAL.md section 5: the N2787 proof runs headless on Linux here and waits for a Windows Godot run.', 'ErekirPlanetGenerator.rawHeight(Vec3) is CLEAN, verified at HEAD 817b92b6: java_method `ErekirPlanetGenerator.rawHeight(Vec3)` is 0-hit in the ledger (exact and shorthand forms; shorthand hits belong to other classes/overloads), the decl+body pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_erekir_planet_generator_raw_height` symbols before this slice. No twin-register needed.', 'Main thread CONFIRMED the noise-value precomputed frame at N2787 numbering (2026-12-15, precedent B8 N2785 / B9 N2786): noise results arrive precomputed, the bit-exact Simplex/Rand callee bodies are NOT ported or quoted, and GD computes every arithmetic/branch in exact Java order. postGenerate delegates to the already-ported BaseGenerator sibling by descriptor, its body is not re-quoted.', 'rawHeight is a noise-value descriptor: GD computes 1/heightScl and the +10 offsets, returns the precomputed Simplex result.', 'The other five methods of the N2787 bundle (ErekirPlanetGenerator.getHeight(Vec3); ErekirPlanetGenerator.getColor(Vec3, Color); ErekirPlanetGenerator.rawHeight(Vec3); ErekirPlanetGenerator.rawTemp(Vec3); SerpuloPlanetGenerator.onSectorLost(Sector); SerpuloPlanetGenerator.postGenerate(Tiles)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY ErekirPlanetGenerator.rawHeight(Vec3).', 'Canonical-only: bundle java_source (maps/planet) contains no /type/, so no merged contract is hand-added to the type JSONs.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'seed': a('int', '        return Simplex.noise3d(seed, octaves, persistence, 1f/heightScl, 10f + position.x, 10f + position.y, 10f + position.z);', 'Generator seed field.'),
        'octaves': a('float', '    public float heightScl = 0.9f, octaves = 8, persistence = 0.7f, heightPow = 3f, heightMult = 1.6f;', 'octaves field value (Java default 8).'),
        'persistence': a('float', '    public float heightScl = 0.9f, octaves = 8, persistence = 0.7f, heightPow = 3f, heightMult = 1.6f;', 'persistence field value (Java default 0.7f).'),
        'height_scl': a('float', '    public float heightScl = 0.9f, octaves = 8, persistence = 0.7f, heightPow = 3f, heightMult = 1.6f;', 'heightScl field value (Java default 0.9f); GD computes 1/height_scl.'),
        'position': a('Vector3', '        return Simplex.noise3d(seed, octaves, persistence, 1f/heightScl, 10f + position.x, 10f + position.y, 10f + position.z);', 'Sphere position; GD adds the 10f offset per component.'),
        'noise_result': a('float', '        return Simplex.noise3d(seed, octaves, persistence, 1f/heightScl, 10f + position.x, 10f + position.y, 10f + position.z);', 'Precomputed Simplex.noise3d result; bit-exact body not ported.'),
    }
    method_outputs = {
        'height': a('float', '        return Simplex.noise3d(seed, octaves, persistence, 1f/heightScl, 10f + position.x, 10f + position.y, 10f + position.z);', 'The precomputed noise value returned unchanged.'),
        'ops': a('Array', '        return Simplex.noise3d(seed, octaves, persistence, 1f/heightScl, 10f + position.x, 10f + position.y, 10f + position.z);', 'One simplex_noise3d descriptor op with GD-computed scale and offsets.'),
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
        ('N2787', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2787', {})
    source_symbols.upsert_source_slice(GODOT, 'N2787', dict(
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
