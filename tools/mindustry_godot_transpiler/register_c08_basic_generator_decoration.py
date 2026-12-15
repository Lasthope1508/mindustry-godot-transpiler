"""BasicGenerator.decoration(float) register (N2786, bundled).

BasicGenerator.decoration(float) is one of the six bundled BasicGenerator methods of N2786 (batch C8-62, C8-38 SLOT-B9, Tier B, canonical-only).
Main thread CONFIRMED the noise-value precomputed frame at N2786 numbering (2026-12-15, precedent B8 N2785 / B13 C8-36 noise-value N2748): noise/chance results arrive precomputed per tile in eligible order, the bit-exact noise/Rand callee bodies are NOT ported or quoted (F5 untouched), and GD decides every threshold/branch in exact Java order. trimDark already ported N2717, not retaken.
Any non-null non-air d4 neighbour returns before chance; then chance, surface and air-block all required in that order.

NOT a twin-register: java_method `BasicGenerator.decoration(float)` is 0-hit in the ledger (exact and shorthand forms) and the distinctive decl/body lines are 0-hit in ledger exact_exprs (FREE-check at HEAD d1c95a30). One slice source for the method itself: core/src/mindustry/maps/generators/BasicGenerator.java.

Bundled-slice note: this script registers ONLY BasicGenerator.decoration(float). The other five methods of N2786 (BasicGenerator.ores(Seq<Block>); BasicGenerator.ore(Block, Block, float, float); BasicGenerator.terrain(Block, float, float, float); BasicGenerator.overlay(Block, Block, float, int, float, float, float); BasicGenerator.scatter(Block, Block, float); BasicGenerator.decoration(float)) have their own register scripts and merge into the SAME N2786 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. Canonical-only: bundle java_source contains no /type/, no merged type contract.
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
PROOF = '/root/C08BasicGeneratorDecorationProof'
OWNER = 'SourcePlanetGeneratorState.source_basic_generator_decoration_state'
PREFIX = 'source_basic_generator_decoration'
TESTS = ['test_c08_basic_generator_decoration_registration', 'test_all_c08_basic_generator_decoration_input_evidence_is_exact', 'test_basic_generator_decoration_state', 'test_reference_graph_and_actual_c08_basic_generator_decoration']
SLICE_SOURCES = ['core/src/mindustry/maps/generators/BasicGenerator.java']
EXACT_EXPRS = ['    public void decoration(float chance){', '            for(int i = 0; i < 4; i++){', '                Tile near = world.tile(x + Geometry.d4[i].x, y + Geometry.d4[i].y);', '                if(near != null && near.block() != Blocks.air){', '            if(rand.chance(chance) && floor.asFloor().hasSurface() && block == Blocks.air){', '                block = floor.asFloor().decoration;']
JAVA_METHOD = 'BasicGenerator.decoration(float)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['BasicGenerator.decoration(float) Windows Godot proof -- debt in GOAL.md section 5: the N2786 proof runs headless on Linux here and waits for a Windows Godot run.', 'BasicGenerator.decoration(float) is CLEAN, verified at HEAD d1c95a30: java_method `BasicGenerator.decoration(float)` is 0-hit in the ledger (exact and shorthand forms), the distinctive decl/body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_basic_generator_decoration` symbols before this slice. No twin-register needed.', 'Main thread CONFIRMED the noise-value precomputed frame at N2786 numbering (2026-12-15, precedent B8 N2786 / B13 C8-36 noise-value N2748): noise/chance results arrive precomputed per tile in eligible order, the bit-exact noise/Rand callee bodies are NOT ported or quoted (F5 untouched), and GD decides every threshold/branch in exact Java order. trimDark already ported N2717, not retaken.', 'Any non-null non-air d4 neighbour returns before chance; then chance, surface and air-block all required in that order.', 'The other five methods of the N2786 bundle (BasicGenerator.ores(Seq<Block>); BasicGenerator.ore(Block, Block, float, float); BasicGenerator.terrain(Block, float, float, float); BasicGenerator.overlay(Block, Block, float, int, float, float, float); BasicGenerator.scatter(Block, Block, float); BasicGenerator.decoration(float)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY BasicGenerator.decoration(float).', 'Canonical-only: bundle java_source (maps/generators) contains no /type/, so no merged contract is hand-added to the type JSONs.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'width': a('int', '                Tile near = world.tile(x + Geometry.d4[i].x, y + Geometry.d4[i].y);', 'Grid width; row-major index y*width+x, pass visits x-major.'),
        'height': a('int', '                Tile near = world.tile(x + Geometry.d4[i].x, y + Geometry.d4[i].y);', 'Grid height.'),
        'block': a('Array', '            if(rand.chance(chance) && floor.asFloor().hasSurface() && block == Blocks.air){', 'Row-major current block tokens; must be air to decorate.'),
        'floor_decoration': a('Array', '                block = floor.asFloor().decoration;', 'Per-tile floor.asFloor().decoration tokens written on match.'),
        'has_surface': a('Array', '            if(rand.chance(chance) && floor.asFloor().hasSurface() && block == Blocks.air){', 'Per-tile floor.asFloor().hasSurface() precomputed; read only after chance passes.'),
        'air_block': a('String', '                if(near != null && near.block() != Blocks.air){', 'Token standing for Blocks.air.'),
        'chance': a('float', '    public void decoration(float chance){', 'Rand chance parameter; only feeds the precomputed chance results.'),
        'chance_result': a('Array', '            if(rand.chance(chance) && floor.asFloor().hasSurface() && block == Blocks.air){', 'Precomputed rand.chance(chance) per tile; evaluated only when no d4 neighbour blocks.'),
        'near_block': a('Array', '                if(near != null && near.block() != Blocks.air){', 'Per-tile d4 neighbour block tokens in Geometry.d4 order, null for world.tile returning null.'),    }
    method_outputs = {
        'block': a('Array', '                block = floor.asFloor().decoration;', 'New block array; floor decoration where unblocked, chance, surface and air all hold.'),
        'visited': a('Array', '        pass((x, y) -> {', 'Pass visited coordinates in x-major order.'),
        'chance_evaluated': a('int', '            if(rand.chance(chance) && floor.asFloor().hasSurface() && block == Blocks.air){', 'Count of chance evaluations; proves the d4 neighbour return runs first.'),
        'near_checked': a('int', '            for(int i = 0; i < 4; i++){', 'Count of d4 neighbours inspected; proves early return on the first blocking neighbour.'),    }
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
