"""BasicGenerator.median(int, double, Block) (N2725, bundled).

BasicGenerator.median(int, double, Block) (core/src/mindustry/maps/generators/BasicGenerator.java) is one of the five bundled
methods of N2725 (batch C8-49, C8-35 SLOT-B11, Tier B, CANONICAL-ONLY).
Frame (draft C8-35 SLOT-B11): Row-major id grid arrays plus radius, percentile and target-floor descriptor; Geometry.circle neighbour collection modelled in GD.
Both phases skip non-target tiles (first by tile floor, then by the pass floor field, same original floor), so zero-initialised array entries never leak; a target absent everywhere never throws even at radius 0.

NOT a twin-register: java_method `BasicGenerator.median(int, double, Block)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_basic_generator_median_full` symbols before this slice. No twin-register needed.
The class line is decl-share, not a body twin. One slice source
for the method itself: core/src/mindustry/maps/generators/BasicGenerator.java.

Bundled-slice note: this script registers ONLY BasicGenerator.median(int, double, Block). The other
four methods of N2725 (BasicGenerator.median(int); BasicGenerator.median(int, double); BasicGenerator.each(Intc2); BasicGenerator.pass(Intc2)) have their own register scripts
and merge into the SAME N2725 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/generators/BasicGenerator.java'
PROOF = '/root/C08BasicGeneratorMedianFullProof'
OWNER = 'SourcePlanetGeneratorState.source_basic_generator_median_full_state'
TESTS = ['test_c08_basic_generator_median_full_registration', 'test_all_c08_basic_generator_median_full_input_evidence_is_exact', 'test_basic_generator_median_full_state', 'test_reference_graph_and_actual_c08_basic_generator_median_full']
SLICE_SOURCES = ['core/src/mindustry/maps/generators/BasicGenerator.java']
EXACT_EXPRS = ['    public void median(int radius, double percentile, @Nullable Block targetFloor){', '        short[] blocks = new short[tiles.width * tiles.height];', '            Geometry.circle(x, y, width, height, radius, (cx, cy) -> {', '            ints1.sort();', '            floors[x + y*width] = ints1.get(Mathf.clamp((int)(ints1.size * percentile), 0, ints1.size - 1));', '            if(targetFloor != null && floor != targetFloor) return;', 'public abstract class BasicGenerator implements WorldGenerator{']
JAVA_METHOD = 'BasicGenerator.median(int, double, Block)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['BasicGenerator.median(int, double, Block) Windows Godot proof -- debt in GOAL.md section 5: the N2725 proof runs headless on Linux here and waits for a Windows Godot run.', 'BasicGenerator.median(int, double, Block) is CLEAN, verified at HEAD 7d451cc3: java_method `BasicGenerator.median(int, double, Block)` is 0-hit in the ledger (exact, shorthand and raw-type forms, median overloads distinguished) and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_basic_generator_median_full` symbols before this slice. No twin-register needed.', 'Frame (C8-35 SLOT-B11): Row-major id grid arrays plus radius, percentile and target-floor descriptor; Geometry.circle neighbour collection modelled in GD.', 'Both phases skip non-target tiles (first by tile floor, then by the pass floor field, same original floor), so zero-initialised array entries never leak; a target absent everywhere never throws even at radius 0.', 'The other four methods of the N2725 bundle (BasicGenerator.median(int); BasicGenerator.median(int, double); BasicGenerator.each(Intc2); BasicGenerator.pass(Intc2)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY BasicGenerator.median(int, double, Block).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2725.']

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


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'width': a('int', '    public void median(int radius, double percentile, @Nullable Block targetFloor){', 'Grid width; row-major index y*width+x.'),
        'height': a('int', '    public void median(int radius, double percentile, @Nullable Block targetFloor){', 'Grid height.'),
        'floor_id': a('Array', '    public void median(int radius, double percentile, @Nullable Block targetFloor){', 'Row-major floorID shorts; neighbour floors are sorted per tile.'),
        'block_id': a('Array', '    public void median(int radius, double percentile, @Nullable Block targetFloor){', 'Row-major blockID shorts; neighbour blocks are sorted per tile.'),
        'radius': a('int', '    public void median(int radius, double percentile, @Nullable Block targetFloor){', 'Geometry.circle radius, clamped to grid bounds, strict within.'),
        'percentile': a('float', '    public void median(int radius, double percentile, @Nullable Block targetFloor){', 'Percentile double for the clamped sorted index.'),
        'has_target_floor': a('bool', '    public void median(int radius, double percentile, @Nullable Block targetFloor){', 'False models targetFloor == null.'),
        'target_floor_id': a('int', '    public void median(int radius, double percentile, @Nullable Block targetFloor){', 'Target floor id; only matching tiles are rewritten.'),
    }
    method_outputs = {
        'floor_id': a('Array', '        short[] blocks = new short[tiles.width * tiles.height];', 'New floor id array; non-target tiles keep their floor.'),
        'block_id': a('Array', '        short[] blocks = new short[tiles.width * tiles.height];', 'New block id array; non-target tiles keep their block.'),
        'throws': a('bool', '        short[] blocks = new short[tiles.width * tiles.height];', 'True when a processed tile has an empty neighbour list (radius <= 0); grid returned unmodified.'),
    }
    return method_inputs, method_outputs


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
        ('N2725', OWNER, 'source_basic_generator_median_full', JAVA_FILE, 'mindustry.maps.generators.BasicGenerator', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed BasicGenerator.median(int, double, Block) state from BasicGenerator.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed BasicGenerator.median(int, double, Block) state from BasicGenerator.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2725', {})
    source_symbols.upsert_source_slice(GODOT, 'N2725', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.generators.BasicGenerator'),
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
