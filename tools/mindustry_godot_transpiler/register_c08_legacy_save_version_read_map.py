"""LegacySaveVersion.readMap(DataInput,WorldContext) register (N2859).

LegacySaveVersion.readMap (core/src/mindustry/io/versions/LegacySaveVersion.java:19-105) is C8-41 SLOT-C1 part 1 (Tier C, split one method per slice, CANONICAL-ONLY).
TWIN-REGISTER approved by Lasthope 2026-12-21: the declaration + shared lines (width/height/generating/begin/floor+block loop heads/floorid/oreid/consecutives/block/tile/block-null/enabled/end) are already exact_exprs of the original owner N2821 (SaveVersion.readMap bundle); they are NOT re-claimed here. This slice claims only the distinctive LegacySaveVersion body lines. Register docstring and deferred_exprs record twin-register + N2821 as original owner.
Frame: stream/entity-descriptor (draft C8-41 SLOT-C1, precedent N2821 stream/entity-descriptor): stream reads, context and tile/build legs arrive as descriptors and are emitted as ops in Java order; callee bodies (readLegacyShortChunk, Team.get, items/power/liquids read, build.read) are callee results, not ported here. Stem legacy_save_version_read_map.
FREE-check at HEAD 53bdbd22: java_method LegacySaveVersion.readMap( 0-hit (SaveVersion.readMap N2821 and shorthand N2018 are different methods), distinctive body literals free, shared decl/body lines owned by N2821 (twin approved, not re-claimed), registry stem and GD symbol 0-hit, planned files absent, N2859 free. No shorthand-ported GD function exists.
One slice source for the method itself: core/src/mindustry/io/versions/LegacySaveVersion.java.
CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/versions/LegacySaveVersion.java'
PROOF = '/root/C08LegacySaveVersionReadMapProof'
OWNER = 'SourceSaveIOState.source_legacy_save_version_read_map_state'
TESTS = ['test_c08_legacy_save_version_read_map_registration', 'test_all_c08_legacy_save_version_read_map_input_evidence_is_exact', 'test_legacy_save_version_read_map_state', 'test_reference_graph_and_actual_c08_legacy_save_version_read_map']
SLICE_SOURCES = ['core/src/mindustry/io/versions/LegacySaveVersion.java']
EXACT_EXPRS = ['            context.resize(width, height);', '            //read floor and create tiles first', '                int x = i % width, y = i / width;', '                if(content.block(floorid) == Blocks.air) floorid = Blocks.stone.id;', '                context.create(x, y, floorid, oreid, (short)0);', '                for(int j = i + 1; j < i + 1 + consecutives; j++){', '                    int newx = j % width, newy = j / width;', '                    context.create(newx, newy, floorid, oreid, (short)0);', '                i += consecutives;', '            //read blocks', '                //occupied by multiblock part', '                boolean occupied = tile.build != null && !tile.isCenter() && (tile.build.block == block || block == Blocks.air);', '                //do not override occupied cells', '                if(!occupied){', '                    tile.setBlock(block);', '                if(block.hasBuilding()){', '                        readLegacyShortChunk(stream, (in, len) -> {', '                            byte version = in.b();', '                            //legacy impl of Building#read()', '                            tile.build.health = stream.readUnsignedShort();', '                            byte packedrot = stream.readByte();', '                            byte team = Pack.leftByte(packedrot) == 8 ? stream.readByte() : Pack.leftByte(packedrot);', '                            byte rotation = Pack.rightByte(packedrot);', '                            tile.setTeam(Team.get(team));', '                            tile.build.rotation = rotation;', '                            if(tile.build.items != null) tile.build.items.read(in, true);', '                            if(tile.build.power != null) tile.build.power.read(in, true);', '                            if(tile.build.liquids != null) tile.build.liquids.read(in, true);', "                            //skip cons.valid boolean, it's not very important here", '                            stream.readByte();', '                            //read only from subclasses!', '                            tile.build.read(in, version);', '                        throw new IOException("Failed to read tile entity of block: " + block, e);', '                    context.onReadBuilding();', '                    int consecutives = stream.readUnsignedByte();', '                    //air is a waste of time and may mess up multiblocks', '                    if(block != Blocks.air){', '                        for(int j = i + 1; j < i + 1 + consecutives; j++){', '                            context.tile(j).setBlock(block);', '                    i += consecutives;']
JAVA_METHOD = 'LegacySaveVersion.readMap(DataInput,WorldContext)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['LegacySaveVersion.readMap(DataInput,WorldContext) Windows Godot proof -- debt in GOAL.md section 5: the N2859 proof runs headless on Linux here and waits for a Windows Godot run.', 'twin-register approved by Lasthope 2026-12-21: decl + shared width/height/generating/begin/loop-head/floorid/oreid/consecutives/block/tile/block-null/enabled/end lines are exact_exprs of original owner N2821 and are NOT re-claimed in N2859; only distinctive LegacySaveVersion body lines are claimed. FREE-check at HEAD 53bdbd22: java_method LegacySaveVersion.readMap( 0-hit, registry stem and GD symbol 0-hit, planned files absent, N2859 free, no shorthand-ported GD function.', 'Frame: stream/entity-descriptor (draft C8-41 SLOT-C1, precedent N2821): unsigned short dims, begin/end gated on not generating (begin throw skips end), floor runs air-to-stone, occupied multiblock short-circuit, legacy short chunk with version from in but health/packedrot/team/skip byte from outer stream, team extra byte only when Pack.leftByte == 8, items/power/liquids/build read from in, chunk throw wrapped in IOException, consecutives run only without building and skipped for air. Callee bodies are callee results, not ported here.', 'CANONICAL-ONLY slice (io/ has no /type/ segment): no mirror contract is created in the type JSONs for N2859.']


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
        'width': a('int', '            context.resize(width, height);', 'stream.readUnsignedShort() width, narrowed to unsigned short; resize and tile index math use it.'),
        'height': a('int', '            context.resize(width, height);', 'stream.readUnsignedShort() height, narrowed to unsigned short.'),
        'generating': a('bool', '            context.resize(width, height);', 'context.isGenerating(); begin/end only run when false, begin throw skips the finally end.'),
        'air_id': a('int', '                if(content.block(floorid) == Blocks.air) floorid = Blocks.stone.id;', 'Blocks.air id; air floor becomes stone, null block becomes air, air consecutives do not setBlock.'),
        'stone_id': a('int', '                if(content.block(floorid) == Blocks.air) floorid = Blocks.stone.id;', 'Blocks.stone.id substituted for an air floor id.'),
        'floor_runs': a('Array', '                context.create(x, y, floorid, oreid, (short)0);', 'Per floor-loop iteration {floor_id, ore_id, consecutives}: short floor/ore reads plus unsigned byte consecutives, create run in index order.'),
        'block_entries': a('Array', '                boolean occupied = tile.build != null && !tile.isCenter() && (tile.build.block == block || block == Blocks.air);', 'Per block-loop iteration {block_id, block_is_null, block_name, build_present, is_center, build_block_id, build_present_after_set, has_building, version, health, packed_rot, team_byte, items_present, power_present, liquids_present, consecutives}.'),
        'throws_at': a('String', '                        throw new IOException("Failed to read tile entity of block: " + block, e);', 'Descriptor throw point: begin, resize, or build_read_<i> (chunk throw wrapped in IOException).'),
        'error': a('String', '                        throw new IOException("Failed to read tile entity of block: " + block, e);', 'Error text for begin/resize throws; chunk throws build the Failed to read tile entity message.'),
    }
    method_outputs = {
        'ops': a('Array', '                    context.onReadBuilding();', 'Stream reads, context, tile and build legs in Java evaluation order, occupied short-circuit flags included.'),
        'creates': a('Array', '                    context.create(newx, newy, floorid, oreid, (short)0);', 'Created tiles [x, y, floor_id, ore_id, 0] including consecutive run tiles.'),
        'set_blocks': a('Array', '                            context.tile(j).setBlock(block);', 'setBlock legs [index, block_id] for unoccupied tiles and non-air consecutive runs.'),
        'begun': a('bool', '            context.resize(width, height);', 'True when context.begin() ran without throwing (not generating).'),
        'ended': a('bool', '            context.resize(width, height);', 'True when the finally context.end() ran (not generating and begin did not throw).'),
        'error': a('String', '                        throw new IOException("Failed to read tile entity of block: " + block, e);', 'Empty on completion; wrapped chunk message or descriptor error otherwise.'),
        'completed': a('bool', '                    context.onReadBuilding();', 'True only when both loops and the finally end complete.'),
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
        ('N2859', OWNER, 'source_legacy_save_version_read_map_state', JAVA_FILE, 'mindustry.io.versions.LegacySaveVersion', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed LegacySaveVersion.readMap(DataInput,WorldContext) state from LegacySaveVersion.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed LegacySaveVersion.readMap(DataInput,WorldContext) state from LegacySaveVersion.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2859', {})
    source_symbols.upsert_source_slice(GODOT, 'N2859', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.versions.LegacySaveVersion'),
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
