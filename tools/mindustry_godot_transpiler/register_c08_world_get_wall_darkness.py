"""World.getWallDarkness(Tile) register (N2715, bundled).

World.getWallDarkness(Tile) (core/src/mindustry/core/World.java) is one of the five bundled
methods of N2715 (batch C8-47, C8-35 SLOT-B1, Tier B, CANONICAL-ONLY).
Frame (draft C8-35 SLOT-B1): grid descriptor {width,height,darkened[]} plus tile x/y and its own is_darkened flag; rawTile is only read after the in-bounds guard.
Non-darkened tile returns 0; darkened tile returns nearest non-darkened Manhattan distance inside the darkRadius square minus one, floored at 0, capped at 4.

NOT a twin-register: java_method `World.getWallDarkness(Tile)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_world_get_wall_darkness_state` symbols before this slice. No twin-register needed.
Twin boundary: callee World.toTile(float) body is a twin via N918 and is NOT ported here.
The class line is decl-share, not a body twin. One slice source
for the method itself: core/src/mindustry/core/World.java.

Bundled-slice note: this script registers ONLY World.getWallDarkness(Tile). The other
four methods of N2715 (World.addDarkness(Tiles); World.raycastEachWorld(float, float, float, float, Raycaster); World.raycastEach(int, int, int, int, Raycaster); World.raycast(int, int, int, int, Raycaster)) have their own register scripts
and merge into the SAME N2715 ledger entry (combined java_method /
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
JAVA_FILE = 'core/src/mindustry/core/World.java'
PROOF = '/root/C08WorldGetWallDarknessProof'
OWNER = 'SourceWorldState.source_world_get_wall_darkness_state'
TESTS = ['test_c08_world_get_wall_darkness_registration', 'test_all_c08_world_get_wall_darkness_input_evidence_is_exact', 'test_world_get_wall_darkness_state', 'test_reference_graph_and_actual_c08_world_get_wall_darkness']
SLICE_SOURCES = ['core/src/mindustry/core/World.java']
EXACT_EXPRS = ['    public byte getWallDarkness(Tile tile){', '        if(tile.isDarkened()){', '            int minDst = darkRadius + 1;', '                    if(tiles.in(cx, cy) && !rawTile(cx, cy).isDarkened()){', '                        minDst = Math.min(minDst, Math.abs(cx - tile.x) + Math.abs(cy - tile.y));', '            return (byte)Math.max((minDst - 1), 0);', '        return 0;', 'public class World{']
JAVA_METHOD = 'World.getWallDarkness(Tile)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['World.getWallDarkness(Tile) Windows Godot proof -- debt in GOAL.md section 5: the N2715 proof runs headless on Linux here and waits for a Windows Godot run.', 'World.getWallDarkness(Tile) is CLEAN, verified at HEAD a3552ec0: java_method `World.getWallDarkness(Tile)` is 0-hit in the ledger (exact, shorthand and raw-type forms) and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_world_get_wall_darkness_state` symbols before this slice. No twin-register needed.', 'Frame (C8-35 SLOT-B1): grid descriptor {width,height,darkened[]} plus tile x/y and its own is_darkened flag; rawTile is only read after the in-bounds guard.', 'Non-darkened tile returns 0; darkened tile returns nearest non-darkened Manhattan distance inside the darkRadius square minus one, floored at 0, capped at 4.', 'Twin boundary: callee World.toTile(float) body is a twin via N918 and is NOT ported in this slice; raycastEachWorld receives precomputed tile coords.', 'The other four methods of the N2715 bundle (World.addDarkness(Tiles); World.raycastEachWorld(float, float, float, float, Raycaster); World.raycastEach(int, int, int, int, Raycaster); World.raycast(int, int, int, int, Raycaster)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY World.getWallDarkness(Tile).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2715.']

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
        'width': a('int', '                    if(tiles.in(cx, cy) && !rawTile(cx, cy).isDarkened()){', 'Map width in tiles for the in-bounds guard.'),
        'height': a('int', '                    if(tiles.in(cx, cy) && !rawTile(cx, cy).isDarkened()){', 'Map height in tiles for the in-bounds guard.'),
        'darkened': a('Array', '                    if(tiles.in(cx, cy) && !rawTile(cx, cy).isDarkened()){', 'Row-major isDarkened flags for rawTile lookups.'),
        'x': a('int', '            for(int cx = tile.x - darkRadius; cx <= tile.x + darkRadius; cx++){', 'Tile x.'),
        'y': a('int', '                for(int cy = tile.y - darkRadius; cy <= tile.y + darkRadius; cy++){', 'Tile y.'),
        'is_darkened': a('bool', '        if(tile.isDarkened()){', 'The tile own isDarkened flag.'),
    }
    method_outputs = {
        'wall_darkness': a('int', '            return (byte)Math.max((minDst - 1), 0);', 'Wall darkness byte value 0..4.'),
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
        ('N2715', OWNER, 'source_world_get_wall_darkness', JAVA_FILE, 'mindustry.core.World', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed World.getWallDarkness(Tile) state from World.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed World.getWallDarkness(Tile) state from World.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2715', {})
    source_symbols.upsert_source_slice(GODOT, 'N2715', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.World'),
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
