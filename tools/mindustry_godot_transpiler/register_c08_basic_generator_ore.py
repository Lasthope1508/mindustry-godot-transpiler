"""BasicGenerator.ore(Block, Block, float, float) register (N2786, bundled).

BasicGenerator.ore(Block, Block, float, float) is one of the six bundled BasicGenerator methods of N2786 (batch C8-62, C8-38 SLOT-B9, Tier B, canonical-only).
Main thread CONFIRMED the noise-value precomputed frame at N2786 numbering (2026-12-15, precedent B8 N2785 / B13 C8-36 noise-value N2748): noise/chance results arrive precomputed per tile in eligible order, the bit-exact noise/Rand callee bodies are NOT ported or quoted (F5 untouched), and GD decides every threshold/branch in exact Java order. trimDark already ported N2717, not retaken.
Floor identity gate first; both thresholds scaled by thresh, strict >; second noise short-circuited.

NOT a twin-register: java_method `BasicGenerator.ore(Block, Block, float, float)` is 0-hit in the ledger (exact and shorthand forms) and the distinctive decl/body lines are 0-hit in ledger exact_exprs (FREE-check at HEAD d1c95a30). One slice source for the method itself: core/src/mindustry/maps/generators/BasicGenerator.java.

Bundled-slice note: this script registers ONLY BasicGenerator.ore(Block, Block, float, float). The other five methods of N2786 (BasicGenerator.ores(Seq<Block>); BasicGenerator.ore(Block, Block, float, float); BasicGenerator.terrain(Block, float, float, float); BasicGenerator.overlay(Block, Block, float, int, float, float, float); BasicGenerator.scatter(Block, Block, float); BasicGenerator.decoration(float)) have their own register scripts and merge into the SAME N2786 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. Canonical-only: bundle java_source contains no /type/, no merged type contract.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/generators/BasicGenerator.java'
JAVA_CLASS = 'mindustry.maps.generators.BasicGenerator'
PROOF = '/root/C08BasicGeneratorOreProof'
OWNER = 'SourcePlanetGeneratorState.source_basic_generator_ore_state'
PREFIX = 'source_basic_generator_ore'
TESTS = ['test_c08_basic_generator_ore_registration', 'test_all_c08_basic_generator_ore_input_evidence_is_exact', 'test_basic_generator_ore_state', 'test_reference_graph_and_actual_c08_basic_generator_ore']
SLICE_SOURCES = ['core/src/mindustry/maps/generators/BasicGenerator.java']
EXACT_EXPRS = ['    public void ore(Block dest, Block src, float i, float thresh){', '            if(floor != src) return;', '            if(Math.abs(0.5f - noise(x, y + i*999, 2, 0.7, (40 + i * 2))) > 0.26f * thresh &&', '            Math.abs(0.5f - noise(x, y - i*999, 1, 1, (30 + i * 4))) > 0.37f * thresh){', '                ore = dest;']
JAVA_METHOD = 'BasicGenerator.ore(Block, Block, float, float)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['BasicGenerator.ore(Block, Block, float, float) Windows Godot proof -- debt in GOAL.md section 5: the N2786 proof runs headless on Linux here and waits for a Windows Godot run.', 'BasicGenerator.ore(Block, Block, float, float) is CLEAN, verified at HEAD d1c95a30: java_method `BasicGenerator.ore(Block, Block, float, float)` is 0-hit in the ledger (exact and shorthand forms), the distinctive decl/body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_basic_generator_ore` symbols before this slice. No twin-register needed.', 'Main thread CONFIRMED the noise-value precomputed frame at N2786 numbering (2026-12-15, precedent B8 N2786 / B13 C8-36 noise-value N2748): noise/chance results arrive precomputed per tile in eligible order, the bit-exact noise/Rand callee bodies are NOT ported or quoted (F5 untouched), and GD decides every threshold/branch in exact Java order. trimDark already ported N2717, not retaken.', 'Floor identity gate first; both thresholds scaled by thresh, strict >; second noise short-circuited.', 'The other five methods of the N2786 bundle (BasicGenerator.ores(Seq<Block>); BasicGenerator.ore(Block, Block, float, float); BasicGenerator.terrain(Block, float, float, float); BasicGenerator.overlay(Block, Block, float, int, float, float, float); BasicGenerator.scatter(Block, Block, float); BasicGenerator.decoration(float)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY BasicGenerator.ore(Block, Block, float, float).', 'Canonical-only: bundle java_source (maps/generators) contains no /type/, so no merged contract is hand-added to the type JSONs.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'width': a('int', '            if(Math.abs(0.5f - noise(x, y + i*999, 2, 0.7, (40 + i * 2))) > 0.26f * thresh &&', 'Grid width; row-major index y*width+x, pass visits x-major.'),
        'height': a('int', '            if(Math.abs(0.5f - noise(x, y + i*999, 2, 0.7, (40 + i * 2))) > 0.26f * thresh &&', 'Grid height.'),
        'ore': a('Array', '                ore = dest;', 'Row-major current ore tokens.'),
        'floor': a('Array', '            if(floor != src) return;', 'Row-major floor tokens compared by identity token to src.'),
        'dest': a('String', '    public void ore(Block dest, Block src, float i, float thresh){', 'Destination ore token written on match.'),
        'src': a('String', '            if(floor != src) return;', 'Source floor token; non-matching tiles return before noise.'),
        'i': a('float', '            if(Math.abs(0.5f - noise(x, y + i*999, 2, 0.7, (40 + i * 2))) > 0.26f * thresh &&', 'Noise offset/scale parameter; only feeds the precomputed noise values.'),
        'thresh': a('float', '            Math.abs(0.5f - noise(x, y - i*999, 1, 1, (30 + i * 4))) > 0.37f * thresh){', 'Threshold multiplier applied to both 0.26 and 0.37 in GD.'),
        'noise_first': a('Array', '            if(Math.abs(0.5f - noise(x, y + i*999, 2, 0.7, (40 + i * 2))) > 0.26f * thresh &&', 'Precomputed first noise per tile; bit-exact noise body not ported.'),
        'noise_second': a('Array', '            Math.abs(0.5f - noise(x, y - i*999, 1, 1, (30 + i * 4))) > 0.37f * thresh){', 'Precomputed second noise per tile; evaluated only when the first condition passes.'),    }
    method_outputs = {
        'ore': a('Array', '                ore = dest;', 'New ore array; dest written where floor is src and both strict thresholds pass.'),
        'visited': a('Array', '        pass((x, y) -> {', 'Pass visited coordinates in x-major order.'),
        'noise_second_evaluated': a('int', '            Math.abs(0.5f - noise(x, y - i*999, 1, 1, (30 + i * 4))) > 0.37f * thresh){', 'Count of second-noise evaluations; proves floor skip and && short-circuit.'),    }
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
        ('N2786', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2786', {})
    source_symbols.upsert_source_slice(GODOT, 'N2786', dict(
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
