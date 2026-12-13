"""World.endMapLoad() register (N2752, bundled).

World.endMapLoad() (core/src/mindustry/core/World.java:217-238) is one of the two bundled
methods of N2752 (batch C8-55, C8-36 SLOT-C1, Tier C, CANONICAL-ONLY).
Frame (draft C8-36 SLOT-C1): tile descriptor list {is_legacy, has_build} in tiles order; legacy tiles emit remove_legacy and are skipped (Java continue, no proximity even with a build); non-legacy build tiles emit update_proximity; addDarkness delegates the N2715 sibling GD function on the same grid descriptor (its exact_exprs are not re-quoted); groups resize bounds computed in GD from tiles dims, tilesize and final_world_bounds; generating=false; WorldLoadEndEvent first, WorldLoadEvent last, ops in Java order.

NOT a twin-register: java_method is 0-hit in the ledger (exact, shorthand and
raw-type forms) and every distinctive decl/body line is 0-hit in ledger
exact_exprs; the class line is decl-share only, so the decl+body pair is
clean. No twin-register needed.
One slice source for the method itself: core/src/mindustry/core/World.java.

Bundled-slice note: this script registers ONLY World.endMapLoad(). The other
method of N2752 (Control.playNewSector(Sector, Sector, WorldReloader, WorldParams, Runnable)) has its own register script
and merges into the SAME N2752 ledger entry (combined java_method /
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
PROOF = '/root/C08WorldEndMapLoadProof'
OWNER = 'SourceWorldState.source_world_end_map_load_state'
TESTS = ['test_c08_world_end_map_load_registration', 'test_all_c08_world_end_map_load_input_evidence_is_exact', 'test_world_end_map_load_state', 'test_reference_graph_and_actual_c08_world_end_map_load']
SLICE_SOURCES = ['core/src/mindustry/core/World.java']
EXACT_EXPRS = ['public class World{', '    public void endMapLoad(){', '        Events.fire(new WorldLoadEndEvent());', '        for(Tile tile : tiles){', '            if(tile.block() instanceof LegacyBlock l){', '                l.removeSelf(tile);', '                continue;', '            if(tile.build != null){', '                tile.build.updateProximity();', '        addDarkness(tiles);', '        Groups.resize(-finalWorldBounds, -finalWorldBounds, tiles.width * tilesize + finalWorldBounds * 2, tiles.height * tilesize + finalWorldBounds * 2);', '        generating = false;', '        Events.fire(new WorldLoadEvent());']
JAVA_METHOD = 'World.endMapLoad()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['World.endMapLoad() Windows Godot proof -- debt in GOAL.md section 5: the N2752 proof runs headless on Linux here and waits for a Windows Godot run.', 'World.endMapLoad() is CLEAN, verified at HEAD fbee181a: java_method is 0-hit in the ledger (exact, shorthand and raw-type forms) and every distinctive decl/body line is 0-hit in ledger exact_exprs; the class line is decl-share only, so the decl+body pair is clean. No twin-register needed.', 'Frame (C8-36 SLOT-C1): tile descriptor list {is_legacy, has_build} in tiles order; legacy tiles emit remove_legacy and are skipped (Java continue); non-legacy build tiles emit update_proximity; addDarkness delegates the N2715 sibling GD function (exact_exprs not re-quoted); groups resize bounds computed in GD; generating=false; events in Java order.', 'The other method of the N2752 bundle is a separate GD function in the same slice, with its own register script -- this script ports ONLY World.endMapLoad().', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2752.']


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
        'tiles': a('Array', '        for(Tile tile : tiles){', 'Tile descriptors {is_legacy, has_build} in tiles iteration order.'),
        'tiles_width': a('int', '        Groups.resize(-finalWorldBounds, -finalWorldBounds, tiles.width * tilesize + finalWorldBounds * 2, tiles.height * tilesize + finalWorldBounds * 2);', 'tiles.width for the resize bounds and darkness grid.'),
        'tiles_height': a('int', '        Groups.resize(-finalWorldBounds, -finalWorldBounds, tiles.width * tilesize + finalWorldBounds * 2, tiles.height * tilesize + finalWorldBounds * 2);', 'tiles.height for the resize bounds and darkness grid.'),
        'tilesize': a('int', '        Groups.resize(-finalWorldBounds, -finalWorldBounds, tiles.width * tilesize + finalWorldBounds * 2, tiles.height * tilesize + finalWorldBounds * 2);', 'Vars tilesize constant as frame input, not hard-coded.'),
        'final_world_bounds': a('float', '        Groups.resize(-finalWorldBounds, -finalWorldBounds, tiles.width * tilesize + finalWorldBounds * 2, tiles.height * tilesize + finalWorldBounds * 2);', 'finalWorldBounds margin for the groups resize rect.'),
        'darkened': a('Array', '        addDarkness(tiles);', 'Darkened flags for the addDarkness sibling grid descriptor.'),
        'data': a('Array', '        addDarkness(tiles);', 'Darkness data array for the addDarkness sibling grid descriptor.'),
    }
    method_outputs = {
        'ops': a('Array', '        Events.fire(new WorldLoadEndEvent());', 'Descriptor ops in Java order: world_load_end_event, remove_legacy/update_proximity per tile, add_darkness, groups_resize, world_load_event.'),
        'generating': a('bool', '        generating = false;', 'Generating flag cleared at the end of map load.'),
        'darkness_data': a('Array', '        addDarkness(tiles);', 'Darkness data returned by the N2715 addDarkness sibling delegate.'),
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
        ('N2752', OWNER, 'source_world_end_map_load_state', JAVA_FILE, 'mindustry.core.World', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed World.endMapLoad() state from World.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed World.endMapLoad() state from World.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2752', {})
    source_symbols.upsert_source_slice(GODOT, 'N2752', dict(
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
