"""RiverNoiseFilter register (N2785, bundled).

RiverNoiseFilter.apply(GenerateInput) is one of the four bundled spawn/river filter + blank generator methods of N2785 (batch C8-61, C8-38 SLOT-B8, Tier B, canonical-only).
Main thread CONFIRMED the noise/Rand-value precomputed frame at N2785 numbering (2026-12-15, precedent B13 C8-36 noise-value N2748): shuffle/noise results arrive precomputed, the bit-exact callee bodies are NOT ported or quoted, and GD decides eligibility/threshold/placement branches in exact Java order. ScatterFilter.apply/MirrorFilter/DistortFilter twin-risk via N2670/N2748 NOT in this slot.

NOT a twin-register: java_method `RiverNoiseFilter.apply(GenerateInput)` is 0-hit in
the ledger (exact and shorthand forms) and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (FREE-check at HEAD ad222c86). One slice source
for the method itself: core/src/mindustry/maps/filters/RiverNoiseFilter.java.

Bundled-slice note: this script registers ONLY
RiverNoiseFilter.apply(GenerateInput). The other three methods of N2785 (CoreSpawnFilter.apply(Tiles, GenerateInput); EnemySpawnFilter.apply(Tiles, GenerateInput); RiverNoiseFilter.apply(GenerateInput); BlankPlanetGenerator.generate(Tiles, Sector, WorldParams))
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
JAVA_FILE = 'core/src/mindustry/maps/filters/RiverNoiseFilter.java'
JAVA_CLASS = 'mindustry.maps.filters.RiverNoiseFilter'
PROOF = '/root/C08RiverNoiseFilterApplyProof'
OWNER = 'SourceGenerateFilterState.source_river_noise_filter_apply_state'
PREFIX = 'source_river_noise_filter_apply'
TESTS = ['test_c08_river_noise_filter_apply_registration', 'test_all_c08_river_noise_filter_apply_input_evidence_is_exact', 'test_river_noise_filter_apply_state', 'test_reference_graph_and_actual_c08_river_noise_filter_apply']
SLICE_SOURCES = ['core/src/mindustry/maps/filters/RiverNoiseFilter.java']
EXACT_EXPRS = ['    public void apply(GenerateInput in){', '        float noise = rnoise(in.x, in.y, (int)octaves, scl, falloff, 1f);', '        if(noise >= threshold && (target == Blocks.air || in.floor == target || in.block == target)){', '            if(floor != Blocks.air) in.floor = floor;', '            if(in.block.solid && block != Blocks.air && in.block != Blocks.air){', '                in.block = block;', '            if(noise >= threshold2 && floor2 != Blocks.air){', '                in.floor = floor2;']
JAVA_METHOD = 'RiverNoiseFilter.apply(GenerateInput)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['RiverNoiseFilter.apply(GenerateInput) Windows Godot proof -- debt in GOAL.md section 5: the N2785 proof runs headless on Linux here and waits for a Windows Godot run.', 'RiverNoiseFilter.apply(GenerateInput) is CLEAN, verified at HEAD ad222c86: java_method `RiverNoiseFilter.apply(GenerateInput)` is 0-hit in the ledger (exact and shorthand forms), the distinctive decl/body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_river_noise_filter_apply` symbols before this slice. No twin-register needed.', 'Main thread CONFIRMED the noise/Rand-value precomputed frame at N2785 numbering (2026-12-15, precedent B13 C8-36 noise-value N2748): shuffle/noise results arrive precomputed, the bit-exact callee bodies are NOT ported or quoted, and GD decides eligibility/threshold/placement branches in exact Java order. ScatterFilter.apply/MirrorFilter/DistortFilter twin-risk via N2670/N2748 NOT in this slot.', 'TRAP (>= both): unlike NoiseFilter strict >, both RiverNoise thresholds are >=; equality applies and equality on threshold2 overwrites with floor2.', 'Write order is floor, then wall block, then floor2 overwrite -- an air floor still allows the floor2 write.', 'The other three methods of the N2785 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY RiverNoiseFilter.apply(GenerateInput).', 'Canonical-only: bundle java_source (maps/filters, maps/generators) contains no /type/, so no merged contract is hand-added to the type JSONs.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'in_block': a('String', '        if(noise >= threshold && (target == Blocks.air || in.floor == target || in.block == target)){', 'GenerateInput block name; matched against target and guarded for the wall write.'),
        'in_floor': a('String', '        if(noise >= threshold && (target == Blocks.air || in.floor == target || in.block == target)){', 'GenerateInput floor name; matched against target.'),
        'in_overlay': a('String', '    public void apply(GenerateInput in){', 'GenerateInput overlay name; carried through untouched.'),
        'in_block_solid': a('bool', '            if(in.block.solid && block != Blocks.air && in.block != Blocks.air){', 'Precomputed in.block.solid live type test.'),
        'noise': a('float', '        float noise = rnoise(in.x, in.y, (int)octaves, scl, falloff, 1f);', 'Precomputed rnoise value; the bit-exact noise callee is not ported or quoted (confirmed frame).'),
        'threshold': a('float', '        if(noise >= threshold && (target == Blocks.air || in.floor == target || in.block == target)){', 'Filter threshold field; compared >=.'),
        'threshold2': a('float', '            if(noise >= threshold2 && floor2 != Blocks.air){', 'Filter threshold2 field; compared >= for the floor2 overwrite.'),
        'target': a('String', '        if(noise >= threshold && (target == Blocks.air || in.floor == target || in.block == target)){', 'Filter target block name; air matches everything.'),
        'floor': a('String', '            if(floor != Blocks.air) in.floor = floor;', 'Filter floor block name; air means keep the input floor.'),
        'floor2': a('String', '                in.floor = floor2;', 'Filter floor2 block name; overwrites floor on the second threshold.'),
        'block': a('String', '                in.block = block;', 'Filter wall block name; air means keep the input block.'),
    }
    method_outputs = {
        'block': a('String', '                in.block = block;', 'Result block name after the guarded wall write.'),
        'floor': a('String', '                in.floor = floor2;', 'Result floor name after floor/floor2 writes in Java order.'),
        'overlay': a('String', '    public void apply(GenerateInput in){', 'Result overlay name, always the input overlay.'),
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
