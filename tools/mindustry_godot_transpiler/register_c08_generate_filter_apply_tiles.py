"""GenerateFilter.apply(Tiles, GenerateInput) register (N2728, bundled).

GenerateFilter.apply(Tiles, GenerateInput) (core/src/mindustry/maps/filters/GenerateFilter.java) is one of the two bundled
methods of N2728 (batch C8-50, C8-35 SLOT-C1, Tier C, CANONICAL-ONLY).
Frame (draft C8-35 SLOT-C1): grid descriptor + per-tile apply-result precomputed (abstract apply(GenerateInput) subclass behavior out of scope, not ported or quoted); buffered branch packs ids into the PackTile long buffer (short block/floor/overlay at bit offsets 0/16/32 per StructProcess) and decodes through the content table keyed by sign-extended short id, packedData untouched; unbuffered branch applies in place and always writes packedData.

NOT a twin-register: java_method `GenerateFilter.apply(Tiles, GenerateInput)` is 0-hit in the ledger (exact, shorthand, raw-type and inner-class forms, overload apply(GenerateInput) distinguished) and every distinctive body line is 0-hit as a full exact_expr line, so the decl+body pair is clean. The registry has 0 `source_generate_filter_apply_tiles` symbols before this slice. No twin-register needed. MirrorFilter/DistortFilter twin family via N2670 is not touched.
One slice source for the method itself: core/src/mindustry/maps/filters/GenerateFilter.java.

Bundled-slice note: this script registers ONLY GenerateFilter.apply(Tiles, GenerateInput). The other
method of N2728 (GenerateFilter.GenerateInput.begin(int, int, TileProvider)) has its own register script
and merges into the SAME N2728 ledger entry (combined java_method /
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
JAVA_FILE = 'core/src/mindustry/maps/filters/GenerateFilter.java'
PROOF = '/root/C08GenerateFilterApplyTilesProof'
OWNER = 'SourceGenerateFilterState.source_generate_filter_apply_tiles_state'
TESTS = ['test_c08_generate_filter_apply_tiles_registration', 'test_all_c08_generate_filter_apply_tiles_input_evidence_is_exact', 'test_generate_filter_apply_tiles_state', 'test_reference_graph_and_actual_c08_generate_filter_apply_tiles']
SLICE_SOURCES = ['core/src/mindustry/maps/filters/GenerateFilter.java']
EXACT_EXPRS = ['    public void apply(Tiles tiles, GenerateInput in){', '            long[] buffer = new long[tiles.width * tiles.height];', '                buffer[i] = PackTile.get(in.block.id, in.floor.id, in.overlay.id);', '                Block block = Vars.content.block(PackTile.block(b)), floorb = Vars.content.block(PackTile.floor(b)), overlay = Vars.content.block(PackTile.overlay(b));', '                if(floorb instanceof Floor floor){', '                    tile.setOverlay(!floor.hasSurface() && overlay.asFloor().needsSurface && overlay instanceof OreBlock ? Blocks.air : overlay);', '                if(!tile.block().synthetic() && !block.synthetic()){', '                if(in.floor instanceof Floor floor){', '                    tile.setOverlay(!floor.hasSurface() && in.overlay.asFloor().needsSurface && in.overlay instanceof OreBlock ? Blocks.air : in.overlay);', '                if(!tile.block().synthetic() && !in.block.synthetic()){', '                tile.setPackedData(in.packedData);']
JAVA_METHOD = 'GenerateFilter.apply(Tiles, GenerateInput)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['GenerateFilter.apply(Tiles, GenerateInput) Windows Godot proof -- debt in GOAL.md section 5: the N2728 proof runs headless on Linux here and waits for a Windows Godot run.', 'GenerateFilter.apply(Tiles, GenerateInput) is CLEAN, verified at HEAD 4a67fd09: java_method `GenerateFilter.apply(Tiles, GenerateInput)` is 0-hit in the ledger (exact, shorthand, raw-type and inner-class forms) and every distinctive body line is 0-hit as a full exact_expr line, so the decl+body pair is clean. The registry has 0 `source_generate_filter_apply_tiles` symbols before this slice. No twin-register needed.', 'Frame (C8-35 SLOT-C1): grid descriptor + per-tile apply-result precomputed (abstract apply(GenerateInput) subclass behavior out of scope, not ported or quoted); buffered branch packs ids into the PackTile long buffer (short block/floor/overlay at bit offsets 0/16/32 per StructProcess) and decodes through the content table keyed by sign-extended short id, packedData untouched; unbuffered branch applies in place and always writes packedData.', 'The other method of the N2728 bundle (GenerateFilter.GenerateInput.begin(int, int, TileProvider)) is a separate GD function in the same slice, with its own register script -- this script ports ONLY GenerateFilter.apply(Tiles, GenerateInput).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2728.']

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
        'buffered': a('bool', '        if(isBuffered()){', 'Precomputed isBuffered() result selecting the buffered branch.'),
        'width': a('int', '            long[] buffer = new long[tiles.width * tiles.height];', 'Tiles width; buffered loop count is width * height.'),
        'height': a('int', '            long[] buffer = new long[tiles.width * tiles.height];', 'Tiles height; buffered loop count is width * height.'),
        'tiles': a('Array', '            for(Tile tile : tiles){', 'Tile descriptors {block, block_synthetic, floor, overlay, packed_data} in array order.'),
        'apply_results': a('Array', '                apply(in);', 'Precomputed abstract apply(GenerateInput) result per tile: ids, packed_data and block/floor/overlay descriptor flags; subclass behavior not ported.'),
        'content': a('Dictionary', '                Block block = Vars.content.block(PackTile.block(b)), floorb = Vars.content.block(PackTile.floor(b)), overlay = Vars.content.block(PackTile.overlay(b));', 'Content lookup table keyed by decoded short id to {name, is_floor, has_surface, needs_surface, is_ore, synthetic}.'),
        'air_name': a('String', '                    tile.setOverlay(!floor.hasSurface() && overlay.asFloor().needsSurface && overlay instanceof OreBlock ? Blocks.air : overlay);', 'Blocks.air descriptor name used when a needs-surface ore overlay lands on a surfaceless floor.'),
    }
    method_outputs = {
        'tiles': a('Array', '                    tile.setBlock(block);', 'Updated tile descriptors after floor/overlay/block (and packed_data unbuffered) application.'),
        'buffer': a('Array', '                buffer[i] = PackTile.get(in.block.id, in.floor.id, in.overlay.id);', 'Packed PackTile longs in buffered mode; empty in unbuffered mode.'),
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
        ('N2728', OWNER, 'source_generate_filter_apply_tiles', JAVA_FILE, 'mindustry.maps.filters.GenerateFilter', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed GenerateFilter.apply(Tiles, GenerateInput) state from GenerateFilter.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed GenerateFilter.apply(Tiles, GenerateInput) state from GenerateFilter.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2728', {})
    source_symbols.upsert_source_slice(GODOT, 'N2728', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.filters.GenerateFilter'),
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
