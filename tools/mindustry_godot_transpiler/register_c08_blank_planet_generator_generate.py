"""BlankPlanetGenerator register (N2785, bundled).

BlankPlanetGenerator.generate(Tiles, Sector, WorldParams) is one of the four bundled spawn/river filter + blank generator methods of N2785 (batch C8-61, C8-38 SLOT-B8, Tier B, canonical-only).
Main thread CONFIRMED the noise/Rand-value precomputed frame at N2785 numbering (2026-12-15, precedent B13 C8-36 noise-value N2748): shuffle/noise results arrive precomputed, the bit-exact callee bodies are NOT ported or quoted, and GD decides eligibility/threshold/placement branches in exact Java order. ScatterFilter.apply/MirrorFilter/DistortFilter twin-risk via N2670/N2748 NOT in this slot.

NOT a twin-register: java_method `BlankPlanetGenerator.generate(Tiles, Sector, WorldParams)` is 0-hit in
the ledger (exact and shorthand forms) and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (FREE-check at HEAD ad222c86). One slice source
for the method itself: core/src/mindustry/maps/generators/BlankPlanetGenerator.java.

Bundled-slice note: this script registers ONLY
BlankPlanetGenerator.generate(Tiles, Sector, WorldParams). The other three methods of N2785 (CoreSpawnFilter.apply(Tiles, GenerateInput); EnemySpawnFilter.apply(Tiles, GenerateInput); RiverNoiseFilter.apply(GenerateInput); BlankPlanetGenerator.generate(Tiles, Sector, WorldParams))
have their own register scripts and merge into the SAME
N2785 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in draft order. Canonical-only:
bundle java_source contains no /type/, no merged type contract.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/generators/BlankPlanetGenerator.java'
JAVA_CLASS = 'mindustry.maps.generators.BlankPlanetGenerator'
PROOF = '/root/C08BlankPlanetGeneratorGenerateProof'
OWNER = 'SourcePlanetGeneratorState.source_blank_planet_generator_generate_state'
PREFIX = 'source_blank_planet_generator_generate'
TESTS = ['test_c08_blank_planet_generator_generate_registration', 'test_all_c08_blank_planet_generator_generate_input_evidence_is_exact', 'test_blank_planet_generator_generate_state', 'test_reference_graph_and_actual_c08_blank_planet_generator_generate']
SLICE_SOURCES = ['core/src/mindustry/maps/generators/BlankPlanetGenerator.java']
EXACT_EXPRS = ['    public void generate(Tiles tiles, Sector sec, WorldParams params){', '        this.tiles = tiles;', '        this.sector = sec;', '        this.rand.setSeed(sec.id + params.seedOffset + baseSeed);', '        tiles.fill();', '        generate(tiles, params);']
JAVA_METHOD = 'BlankPlanetGenerator.generate(Tiles, Sector, WorldParams)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['BlankPlanetGenerator.generate(Tiles, Sector, WorldParams) Windows Godot proof -- debt in GOAL.md section 5: the N2785 proof runs headless on Linux here and waits for a Windows Godot run.', 'BlankPlanetGenerator.generate(Tiles, Sector, WorldParams) is CLEAN, verified at HEAD ad222c86: java_method `BlankPlanetGenerator.generate(Tiles, Sector, WorldParams)` is 0-hit in the ledger (exact and shorthand forms), the distinctive decl/body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_blank_planet_generator_generate` symbols before this slice. No twin-register needed.', 'Main thread CONFIRMED the noise/Rand-value precomputed frame at N2785 numbering (2026-12-15, precedent B13 C8-36 noise-value N2748): shuffle/noise results arrive precomputed, the bit-exact callee bodies are NOT ported or quoted, and GD decides eligibility/threshold/placement branches in exact Java order. ScatterFilter.apply/MirrorFilter/DistortFilter twin-risk via N2670/N2748 NOT in this slot.', 'Tiles descriptor frame: tiles.fill() and generate(tiles, params) are ops; neither callee body is ported or quoted.', 'The setSeed line also appears in PlanetGenerator.generate; the decl+body pair here is 0-hit in ledger exact_exprs; not a twin.', 'The other three methods of the N2785 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY BlankPlanetGenerator.generate(Tiles, Sector, WorldParams).', 'Canonical-only: bundle java_source (maps/filters, maps/generators) contains no /type/, so no merged contract is hand-added to the type JSONs.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'tiles': a('Variant', '        this.tiles = tiles;', 'Tiles descriptor stored by identity and filled via op.'),
        'sector': a('Variant', '        this.sector = sec;', 'Sector stored by identity.'),
        'params': a('Variant', '        generate(tiles, params);', 'WorldParams carried by identity into the generate delegate op.'),
        'sector_id': a('int', '        this.rand.setSeed(sec.id + params.seedOffset + baseSeed);', 'sec.id term of the rand seed sum.'),
        'seed_offset': a('int', '        this.rand.setSeed(sec.id + params.seedOffset + baseSeed);', 'params.seedOffset term of the rand seed sum.'),
        'base_seed': a('int', '        this.rand.setSeed(sec.id + params.seedOffset + baseSeed);', 'baseSeed field term of the rand seed sum (default 0, mutable).'),
    }
    method_outputs = {
        'tiles': a('Variant', '        this.tiles = tiles;', 'Stored tiles, same identity as input.'),
        'sector': a('Variant', '        this.sector = sec;', 'Stored sector, same identity as input.'),
        'seed': a('int', '        this.rand.setSeed(sec.id + params.seedOffset + baseSeed);', 'sec.id + params.seedOffset + baseSeed computed in GD.'),
        'ops': a('Array', '        generate(tiles, params);', 'tiles_fill op then generate delegate op, exact Java order.'),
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
        ('N2785', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2785', {})
    source_symbols.upsert_source_slice(GODOT, 'N2785', dict(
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
