"""GenerateFilter.rnoise(float, float, int, float, float, float) (N2830, bundled).

GenerateFilter.rnoise(float, float, int, float, float, float) is one of the six methods of N2830 (research C8-40 SLOT-B13, Tier B, canonical-only -- no /type/ source in this bundle, nothing mirrors into the type JSONs).

Frame (research C8-40 SLOT-B13): noise/chance-value descriptor confirmed by main thread at numbering N2830 -- noise/random/delegate values precomputed (N2829 + C8-39 B9-B11 precedent), arc Simplex/Ridged noise and Rand NOT ported bit-exact; no F1-F6 (F5 Rand excluded), no twin-register.

FREE-check 6 steps at HEAD 315856cf (2026-12-17): java_method full-form + prefix + bare shorthand (noise/chance/rnoise/generateSector/postGenerate) 0-hit, decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2830 free. No twin.

Bundled-slice note: the six N2830 methods (GenerateFilter.rnoise(float, float, int, float, float, float), GenerateFilter.chance(int, int), BasicGenerator.noise(float, float, double, double), BasicGenerator.noise(float, float, double, double, double), PlanetGenerator.generateSector(Sector), WorldGenerator.postGenerate(Tiles)) have their own register scripts merging into the SAME N2830 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.

GD homes per draft stem: SourceGenerateFilterState.gd (rnoise octaves 128, chance 132 appended after rnoise 124 in Java order), SourcePlanetGeneratorState.gd (generateSector 30 before onSectorCaptured 34; BasicGenerator noise 321/325 before pass 331; WorldGenerator.postGenerate appended at end). Canonical-only: no /type/ source, no mirror.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/filters/GenerateFilter.java'
PROOF = '/root/C08GenerateFilterRnoiseOctavesProof'
OWNER = 'SourceGenerateFilterState.source_generate_filter_rnoise_octaves_state'
PREFIX = 'source_generate_filter_rnoise_octaves_state'
TESTS = ['test_c08_generate_filter_rnoise_octaves_registration', 'test_all_c08_generate_filter_rnoise_octaves_input_evidence_is_exact', 'test_generate_filter_rnoise_octaves_state', 'test_reference_graph_and_actual_c08_generate_filter_rnoise_octaves']
SLICE_SOURCES = ['core/src/mindustry/maps/filters/GenerateFilter.java']
EXACT_EXPRS = ['    protected float rnoise(float x, float y, int octaves, float scl, float falloff, float mag){', '        return Ridged.noise2d(seed + 1, (int)(x), (int)(y), octaves, falloff, 1f / scl) * mag;', '    }']
JAVA_METHOD = 'GenerateFilter.rnoise(float, float, int, float, float, float)'
JAVA_CLASS = 'mindustry.maps.filters.GenerateFilter'
DEFERRED = ['GenerateFilter.rnoise(float, float, int, float, float, float) Windows Godot proof -- debt in GOAL.md section 5: the N2830 proof runs headless on Linux here and waits for a Windows Godot run.', 'GenerateFilter.rnoise(float, float, int, float, float, float) FREE-check 6 steps at HEAD 315856cf (2026-12-17): java_method full-form + prefix + bare shorthand (noise/chance/rnoise/generateSector/postGenerate) 0-hit, decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2830 free. No twin.', 'Frame (research C8-40 SLOT-B13): noise/chance-value descriptor confirmed by main thread at numbering N2830 -- noise/random/delegate values precomputed (N2829 + C8-39 B9-B11 precedent), arc Simplex/Ridged noise and Rand NOT ported bit-exact; no F1-F6 (F5 Rand excluded), no twin-register.', "Bundled-slice note: the six N2830 methods (GenerateFilter.rnoise(float, float, int, float, float, float), GenerateFilter.chance(int, int), BasicGenerator.noise(float, float, double, double), BasicGenerator.noise(float, float, double, double, double), PlanetGenerator.generateSector(Sector), WorldGenerator.postGenerate(Tiles)) have their own register scripts merging into the SAME N2830 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.", 'GD homes per draft stem: SourceGenerateFilterState.gd (rnoise octaves 128, chance 132 appended after rnoise 124 in Java order), SourcePlanetGeneratorState.gd (generateSector 30 before onSectorCaptured 34; BasicGenerator noise 321/325 before pass 331; WorldGenerator.postGenerate appended at end). Canonical-only: no /type/ source, no mirror.', 'GenerateFilter.rnoise(float, float, int, float, float, float) live side effects are descriptor values only; no live Simplex/Ridged/Rand object is ported, noise/random/delegate value precomputed.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'seed': a('int', '        return Ridged.noise2d(seed + 1, (int)(x), (int)(y), octaves, falloff, 1f / scl) * mag;', 'Source-backed GenerateFilter.rnoise(float, float, int, float, float, float) input seed.'),
        'x': a('float', '    protected float rnoise(float x, float y, int octaves, float scl, float falloff, float mag){', 'Source-backed GenerateFilter.rnoise(float, float, int, float, float, float) input x.'),
        'y': a('float', '    protected float rnoise(float x, float y, int octaves, float scl, float falloff, float mag){', 'Source-backed GenerateFilter.rnoise(float, float, int, float, float, float) input y.'),
        'octaves': a('int', '    protected float rnoise(float x, float y, int octaves, float scl, float falloff, float mag){', 'Source-backed GenerateFilter.rnoise(float, float, int, float, float, float) input octaves.'),
        'scl': a('float', '    protected float rnoise(float x, float y, int octaves, float scl, float falloff, float mag){', 'Source-backed GenerateFilter.rnoise(float, float, int, float, float, float) input scl.'),
        'falloff': a('float', '    protected float rnoise(float x, float y, int octaves, float scl, float falloff, float mag){', 'Source-backed GenerateFilter.rnoise(float, float, int, float, float, float) input falloff.'),
        'mag': a('float', '    protected float rnoise(float x, float y, int octaves, float scl, float falloff, float mag){', 'Source-backed GenerateFilter.rnoise(float, float, int, float, float, float) input mag.'),
        'noise_value': a('float', '        return Ridged.noise2d(seed + 1, (int)(x), (int)(y), octaves, falloff, 1f / scl) * mag;', 'Source-backed GenerateFilter.rnoise(float, float, int, float, float, float) input noise_value.'),
    }
    method_outputs = {
        'value': a('float', '        return Ridged.noise2d(seed + 1, (int)(x), (int)(y), octaves, falloff, 1f / scl) * mag;', 'Source-backed GenerateFilter.rnoise(float, float, int, float, float, float) output value.'),
        'effective_seed': a('int', '        return Ridged.noise2d(seed + 1, (int)(x), (int)(y), octaves, falloff, 1f / scl) * mag;', 'Source-backed GenerateFilter.rnoise(float, float, int, float, float, float) output effective_seed.'),
        'octaves': a('int', '        return Ridged.noise2d(seed + 1, (int)(x), (int)(y), octaves, falloff, 1f / scl) * mag;', 'Source-backed GenerateFilter.rnoise(float, float, int, float, float, float) output octaves.'),
        'falloff': a('float', '        return Ridged.noise2d(seed + 1, (int)(x), (int)(y), octaves, falloff, 1f / scl) * mag;', 'Source-backed GenerateFilter.rnoise(float, float, int, float, float, float) output falloff.'),
        'frequency': a('float', '        return Ridged.noise2d(seed + 1, (int)(x), (int)(y), octaves, falloff, 1f / scl) * mag;', 'Source-backed GenerateFilter.rnoise(float, float, int, float, float, float) output frequency.'),
        'sample_x': a('int', '        return Ridged.noise2d(seed + 1, (int)(x), (int)(y), octaves, falloff, 1f / scl) * mag;', 'Source-backed GenerateFilter.rnoise(float, float, int, float, float, float) output sample_x.'),
        'sample_y': a('int', '        return Ridged.noise2d(seed + 1, (int)(x), (int)(y), octaves, falloff, 1f / scl) * mag;', 'Source-backed GenerateFilter.rnoise(float, float, int, float, float, float) output sample_y.'),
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
    entries = [('N2830', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2830', {})
    source_symbols.upsert_source_slice(GODOT, 'N2830', dict(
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
