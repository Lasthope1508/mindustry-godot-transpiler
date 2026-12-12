"""Register BasicGenerator.blend(Block, Block, float) (N2717, bundled).

BasicGenerator.blend(Block, Block, float) (core/src/mindustry/maps/generators/BasicGenerator.java) is one of the six bundled
methods of N2717 (batch C8-48, C8-35 SLOT-B3, Tier B, CANONICAL-ONLY).
Frame (draft C8-35 SLOT-B3): Frame row-major floor/block arrays plus floor/dest tokens and float radius; no Rand or noise in the pinned body.
Source when floor or block equals floor_block; neighbours with dist2 <= r2 (inclusive, unlike Mathf.within) and floor != floor_block become dest; scan is live so a converted tile can become a source later in the same pass when dest equals floor_block; negative radius scans nothing.

NOT a twin-register: java_method `BasicGenerator.blend(Block, Block, float)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_basic_generator_blend` symbols before this slice. No twin-register needed.
The class line is decl-share, not a body twin. One slice source
for the method itself: core/src/mindustry/maps/generators/BasicGenerator.java.

Bundled-slice note: this script registers ONLY BasicGenerator.blend(Block, Block, float). The other
five methods of N2717 (BasicGenerator.cliffs(); BasicGenerator.cells(int); BasicGenerator.cells(int, int, int, int); BasicGenerator.trimDark(); BasicGenerator.inverseFloodFill(Tile)) have their own register scripts
and merge into the SAME N2717 ledger entry (combined java_method /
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
PROOF = '/root/C08BasicGeneratorBlendProof'
OWNER = 'SourcePlanetGeneratorState.source_basic_generator_blend_state'
TESTS = ['test_c08_basic_generator_blend_registration', 'test_all_c08_basic_generator_blend_input_evidence_is_exact', 'test_basic_generator_blend_state', 'test_reference_graph_and_actual_c08_basic_generator_blend']
SLICE_SOURCES = ['core/src/mindustry/maps/generators/BasicGenerator.java']
EXACT_EXPRS = ['    public void blend(Block floor, Block around, float radius){', '        float r2 = radius*radius;', '        int cap = Mathf.ceil(radius);', '        int max = tiles.width * tiles.height;', '        Floor dest = around.asFloor();', '            if(tile.floor() == floor || tile.block() == floor){', '                        if(cx*cx + cy*cy <= r2){', '                            if(other != null && other.floor() != floor){', '                                other.setFloor(dest);', 'public abstract class BasicGenerator implements WorldGenerator{']
JAVA_METHOD = 'BasicGenerator.blend(Block, Block, float)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['BasicGenerator.blend(Block, Block, float) Windows Godot proof -- debt in GOAL.md section 5: the N2717 proof runs headless on Linux here and waits for a Windows Godot run.', 'BasicGenerator.blend(Block, Block, float) is CLEAN, verified at HEAD 2f3a1c22: java_method `BasicGenerator.blend(Block, Block, float)` is 0-hit in the ledger (exact, shorthand and raw-type forms) and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_basic_generator_blend` symbols before this slice. No twin-register needed.', 'Frame (C8-35 SLOT-B3): Frame row-major floor/block arrays plus floor/dest tokens and float radius; no Rand or noise in the pinned body.', 'Source when floor or block equals floor_block; neighbours with dist2 <= r2 (inclusive, unlike Mathf.within) and floor != floor_block become dest; scan is live so a converted tile can become a source later in the same pass when dest equals floor_block; negative radius scans nothing.', 'The other five methods of the N2717 bundle (BasicGenerator.cliffs(); BasicGenerator.cells(int); BasicGenerator.cells(int, int, int, int); BasicGenerator.trimDark(); BasicGenerator.inverseFloodFill(Tile)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY BasicGenerator.blend(Block, Block, float).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2717.', 'Pinned blend body contains no Rand and no noise call: it is a deterministic radius fill, verified by reading BasicGenerator.java:407-423 at the pinned upstream.']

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
        'width': a('int', '        int max = tiles.width * tiles.height;', 'Grid width; tiles visited in row-major geti order, live.'),
        'height': a('int', '        int max = tiles.width * tiles.height;', 'Grid height.'),
        'floor': a('Array', '            if(tile.floor() == floor || tile.block() == floor){', 'Row-major floor tokens, mutated live during the scan in Java and modelled live in GD.'),
        'block': a('Array', '            if(tile.floor() == floor || tile.block() == floor){', 'Row-major block tokens; a tile is also a source when its block equals the floor block.'),
        'floor_block': a('String', '    public void blend(Block floor, Block around, float radius){', 'Token standing for the floor Block parameter.'),
        'dest_floor': a('String', '        Floor dest = around.asFloor();', 'Token standing for around.asFloor(), written to neighbours whose floor differs.'),
        'radius': a('float', '        float r2 = radius*radius;', 'Blend radius; neighbour included when dist2 <= radius*radius in float32, cap is ceil(radius).'),
    }
    method_outputs = {
        'floor': a('Array', '                                other.setFloor(dest);', 'New floor array after the live row-major scan; input unmutated.'),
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
        ('N2717', OWNER, 'source_basic_generator_blend', JAVA_FILE, 'mindustry.maps.generators.BasicGenerator', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed BasicGenerator.blend(Block, Block, float) state from BasicGenerator.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed BasicGenerator.blend(Block, Block, float) state from BasicGenerator.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2717', {})
    source_symbols.upsert_source_slice(GODOT, 'N2717', dict(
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
