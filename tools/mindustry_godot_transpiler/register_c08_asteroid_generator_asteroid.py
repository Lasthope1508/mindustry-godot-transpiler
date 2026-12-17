"""AsteroidGenerator.asteroid(int, int, int) (N2831, bundled).

AsteroidGenerator.asteroid(int, int, int) is one of the six methods of N2831 (research C8-40 SLOT-B14, Tier B, canonical-only -- no /type/ source in this bundle, nothing mirrors into the type JSONs).

Frame (research C8-40 SLOT-B14): descriptor file/entity/noise-value confirmed by main thread at numbering N2831; Maps.readFilters only JsonIO callee-result, F2 body NOT ported; no F1-F6, no twin-register.

FREE-check 6 steps at HEAD 6be7e903 (2026-12-17): java_method full-form + prefix + bare shorthand (readFilters/setupLoaders/asteroid/registerSectors/generate/apply) 0-hit, decl+body distinctive lines 0-hit in ledger exact_exprs (generic generate decl already owned by N2804, not re-claimed), registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2831 free. No twin.

Bundled-slice note: the six N2831 methods (Maps.readFilters(String), MapPreviewLoader.setupLoaders(), AsteroidGenerator.asteroid(int, int, int), SectorSubmissions.registerSectors(), FileMapGenerator.generate(Tiles, WorldParams), SectorDamage.apply(float)) have their own register scripts merging into the SAME N2831 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.

GD homes per draft stem: SourceMapsState.gd (readFilters before addDefaultOres, setupLoaders before checkPreviews, registerSectors before registerSerpuloSector, SectorDamage.apply before cost), SourcePlanetGeneratorState.gd (asteroid before getSectorSize, FileMapGenerator.generate appended at end). Canonical-only: no /type/ source, no mirror.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/planet/AsteroidGenerator.java'
PROOF = '/root/C08AsteroidGeneratorAsteroidProof'
OWNER = 'SourcePlanetGeneratorState.source_asteroid_generator_asteroid_state'
PREFIX = 'source_asteroid_generator_asteroid_state'
TESTS = ['test_c08_asteroid_generator_asteroid_registration', 'test_all_c08_asteroid_generator_asteroid_input_evidence_is_exact', 'test_asteroid_generator_asteroid_state', 'test_reference_graph_and_actual_c08_asteroid_generator_asteroid']
SLICE_SOURCES = ['core/src/mindustry/maps/planet/AsteroidGenerator.java']
EXACT_EXPRS = ['    void asteroid(int ax, int ay, int radius){', '            rand.chance(iceChance) ? Blocks.ice :', '            rand.chance(ferricChance) ? Blocks.ferricStone :', '        for(int x = ax - radius; x <= ax + radius; x++){', '                if(tiles.in(x, y) &&  Mathf.dst(x, y, ax, ay) / radius + Simplex.noise2d(seed, octaves, persistence, 1f / scale, x, y) * mag < thresh){', '                    tiles.getn(x, y).setFloor(floor);']
JAVA_METHOD = 'AsteroidGenerator.asteroid(int, int, int)'
JAVA_CLASS = 'mindustry.maps.planet.AsteroidGenerator'
DEFERRED = ['AsteroidGenerator.asteroid(int, int, int) Windows Godot proof -- debt in GOAL.md section 5: the N2831 proof runs headless on Linux here and waits for a Windows Godot run.', 'AsteroidGenerator.asteroid(int, int, int) FREE-check: FREE-check 6 steps at HEAD 6be7e903 (2026-12-17): java_method full-form + prefix + bare shorthand (readFilters/setupLoaders/asteroid/registerSectors/generate/apply) 0-hit, decl+body distinctive lines 0-hit in ledger exact_exprs (generic generate decl already owned by N2804, not re-claimed), registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2831 free. No twin.', 'Frame (research C8-40 SLOT-B14): descriptor file/entity/noise-value confirmed by main thread at numbering N2831; Maps.readFilters only JsonIO callee-result, F2 body NOT ported; no F1-F6, no twin-register.', "Bundled-slice note: the six N2831 methods (Maps.readFilters(String), MapPreviewLoader.setupLoaders(), AsteroidGenerator.asteroid(int, int, int), SectorSubmissions.registerSectors(), FileMapGenerator.generate(Tiles, WorldParams), SectorDamage.apply(float)) have their own register scripts merging into the SAME N2831 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.", 'GD homes per draft stem: SourceMapsState.gd (readFilters before addDefaultOres, setupLoaders before checkPreviews, registerSectors before registerSerpuloSector, SectorDamage.apply before cost), SourcePlanetGeneratorState.gd (asteroid before getSectorSize, FileMapGenerator.generate appended at end). Canonical-only: no /type/ source, no mirror.', 'AsteroidGenerator.asteroid(int, int, int) live side effects are descriptor values only; no live entity/file/noise object is ported, callee results precomputed.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'ax': a('int', '    void asteroid(int ax, int ay, int radius){', 'Source-backed AsteroidGenerator.asteroid(int, int, int) field ax.'),
        'ay': a('int', '    void asteroid(int ax, int ay, int radius){', 'Source-backed AsteroidGenerator.asteroid(int, int, int) field ay.'),
        'radius': a('int', '    void asteroid(int ax, int ay, int radius){', 'Source-backed AsteroidGenerator.asteroid(int, int, int) field radius.'),
        'chance_results': a('Array', '            rand.chance(iceChance) ? Blocks.ice :', 'Source-backed AsteroidGenerator.asteroid(int, int, int) field chance_results.'),
        'cells': a('Array', '                if(tiles.in(x, y) &&  Mathf.dst(x, y, ax, ay) / radius + Simplex.noise2d(seed, octaves, persistence, 1f / scale, x, y) * mag < thresh){', 'Source-backed AsteroidGenerator.asteroid(int, int, int) field cells.'),
        'mag': a('float', '                if(tiles.in(x, y) &&  Mathf.dst(x, y, ax, ay) / radius + Simplex.noise2d(seed, octaves, persistence, 1f / scale, x, y) * mag < thresh){', 'Source-backed AsteroidGenerator.asteroid(int, int, int) field mag.'),
        'thresh': a('float', '                if(tiles.in(x, y) &&  Mathf.dst(x, y, ax, ay) / radius + Simplex.noise2d(seed, octaves, persistence, 1f / scale, x, y) * mag < thresh){', 'Source-backed AsteroidGenerator.asteroid(int, int, int) field thresh.'),
    }
    method_outputs = {
        'floor': a('String', '            Blocks.stone', 'Source-backed AsteroidGenerator.asteroid(int, int, int) field floor.'),
        'chance_evaluated': a('int', '            rand.chance(carbonChance) ? Blocks.carbonStone :', 'Source-backed AsteroidGenerator.asteroid(int, int, int) field chance_evaluated.'),
        'ops': a('Array', '                    tiles.getn(x, y).setFloor(floor);', 'Source-backed AsteroidGenerator.asteroid(int, int, int) field ops.'),
        'set_count': a('int', '                    tiles.getn(x, y).setFloor(floor);', 'Source-backed AsteroidGenerator.asteroid(int, int, int) field set_count.'),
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
    entries = [('N2831', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2831', {})
    source_symbols.upsert_source_slice(GODOT, 'N2831', dict(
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
