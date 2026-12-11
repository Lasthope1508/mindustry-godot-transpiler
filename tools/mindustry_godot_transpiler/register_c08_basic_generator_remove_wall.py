"""Register BasicGenerator.removeWall(int, int, int, Boolf<Block>) (N2689, bundled).

BasicGenerator.removeWall(int, int, int, Boolf<Block>) (core/src/mindustry/maps/generators/BasicGenerator.java) is one of the six bundled
methods of N2689 (batch C8-42, C8-33 SLOT-B7, Tier B, CANONICAL-ONLY).
Frame (draft C8-33 SLOT-B7): Frame tiles dict "x,y" -> block token, width/height, predicate as block-token set, air token; returns a new dict.
Strict radius: axis tile at distance exactly rad survives; non-predicate blocks survive inside; rad 0 and empty predicate remove nothing; input dict unmutated; no keys added out of bounds.

NOT a twin-register: java_method `BasicGenerator.removeWall(int, int, int, Boolf<Block>)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_basic_generator_remove_wall_state` symbols before this slice. No twin-register needed.
The class line is decl-share, not a body twin. One slice source
for the method itself: core/src/mindustry/maps/generators/BasicGenerator.java.

Bundled-slice note: this script registers ONLY BasicGenerator.removeWall(int, int, int, Boolf<Block>). The other
five methods of N2689 (BasicGenerator.nearWall(int, int); BasicGenerator.nearAir(int, int); BasicGenerator.near(int, int, int, Block); BasicGenerator.erase(int, int, int); BasicGenerator.brush(Seq<Tile>, int)) have their own register scripts
and merge into the SAME N2689 ledger entry (combined java_method /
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
PROOF = '/root/C08BasicGeneratorRemoveWallProof'
OWNER = 'SourcePlanetGeneratorState.source_basic_generator_remove_wall_state'
TESTS = ['test_c08_basic_generator_remove_wall_registration', 'test_all_c08_basic_generator_remove_wall_input_evidence_is_exact', 'test_basic_generator_remove_wall_state', 'test_reference_graph_and_actual_c08_basic_generator_remove_wall']
SLICE_SOURCES = ['core/src/mindustry/maps/generators/BasicGenerator.java']
EXACT_EXPRS = ['    public void removeWall(int cx, int cy, int rad, Boolf<Block> pred){', '        for(int x = -rad; x <= rad; x++){', '            for(int y = -rad; y <= rad; y++){', '                int wx = cx + x, wy = cy + y;', '                if(Structs.inBounds(wx, wy, width, height) && Mathf.within(x, y, rad)){', '                    Tile other = tiles.getn(wx, wy);', '                    if(pred.get(other.block())){', '                        other.setBlock(Blocks.air);', 'public abstract class BasicGenerator implements WorldGenerator{']
JAVA_METHOD = 'BasicGenerator.removeWall(int, int, int, Boolf<Block>)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['BasicGenerator.removeWall(int, int, int, Boolf<Block>) Windows Godot proof -- debt in GOAL.md section 5: the N2689 proof runs headless on Linux here and waits for a Windows Godot run.', 'BasicGenerator.removeWall(int, int, int, Boolf<Block>) is CLEAN, verified at HEAD e1d3e100: java_method `BasicGenerator.removeWall(int, int, int, Boolf<Block>)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs (generic loop/setBlock lines shared with other methods are decl-share, not twins), so the decl+body pair is clean. The registry has 0 `source_basic_generator_remove_wall_state` symbols before this slice. No twin-register needed.', 'Frame (C8-33 SLOT-B7): Frame tiles dict "x,y" -> block token, width/height, predicate as block-token set, air token; returns a new dict.', 'Strict radius: axis tile at distance exactly rad survives; non-predicate blocks survive inside; rad 0 and empty predicate remove nothing; input dict unmutated; no keys added out of bounds.', 'The other five methods of the N2689 bundle (BasicGenerator.nearWall(int, int); BasicGenerator.nearAir(int, int); BasicGenerator.near(int, int, int, Block); BasicGenerator.erase(int, int, int); BasicGenerator.brush(Seq<Tile>, int)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY BasicGenerator.removeWall(int, int, int, Boolf<Block>).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2689.', 'Draft correction: draft frame said Mathf.within is dist2 <= rad2; pinned arc Mathf.within(float,float,float) is STRICT (x*x+y*y) < dst*dst. GD models strict < and proofs pin the boundary.']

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
        'tiles': a('Dictionary', '                    Tile other = tiles.getn(wx, wy);', 'Frame tiles dict "x,y" -> block token for the in-bounds grid (BasicGenerator.java tiles field).'),
        'width': a('int', '                if(Structs.inBounds(wx, wy, width, height) && Mathf.within(x, y, rad)){', 'Grid width for Structs.inBounds (BasicGenerator.java width field).'),
        'height': a('int', '                if(Structs.inBounds(wx, wy, width, height) && Mathf.within(x, y, rad)){', 'Grid height for Structs.inBounds (BasicGenerator.java height field).'),
        'cx': a('int', '    public void removeWall(int cx, int cy, int rad, Boolf<Block> pred){', 'Center x (BasicGenerator.java:363).'),
        'cy': a('int', '    public void removeWall(int cx, int cy, int rad, Boolf<Block> pred){', 'Center y (BasicGenerator.java:363).'),
        'rad': a('int', '    public void removeWall(int cx, int cy, int rad, Boolf<Block> pred){', 'Radius; Mathf.within is STRICT dist2 < rad*rad, so rad 0 removes nothing.'),
        'pred_blocks': a('Array', '                    if(pred.get(other.block())){', 'Block-token set standing for the Boolf<Block> predicate (BasicGenerator.java:367): a tile is cleared iff its token is in this set.'),
        'air_block': a('String', '                        other.setBlock(Blocks.air);', 'Token standing for Blocks.air written by setBlock (BasicGenerator.java:368).'),
    }
    method_outputs = {
        'tiles': a('Dictionary', '                        other.setBlock(Blocks.air);', 'New tiles dict with predicate-matching in-bounds tiles inside strict radius set to the air token (BasicGenerator.java:364-370); input dict is not mutated.'),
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
        ('N2689', OWNER, 'source_basic_generator_remove_wall', JAVA_FILE, 'mindustry.maps.generators.BasicGenerator', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed BasicGenerator.removeWall(int, int, int, Boolf<Block>) state from BasicGenerator.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed BasicGenerator.removeWall(int, int, int, Boolf<Block>) state from BasicGenerator.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2689', {})
    source_symbols.upsert_source_slice(GODOT, 'N2689', dict(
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
