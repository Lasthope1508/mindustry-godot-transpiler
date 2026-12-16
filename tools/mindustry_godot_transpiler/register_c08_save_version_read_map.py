"""SaveVersion.readMap(DataInput,WorldContext) (N2821, bundled).

One of the three methods of N2821 (research C8-40
SLOT-B4, canonical-only -- io/ has no /type/,
nothing mirrors into the type JSONs).

MAIN THREAD XÁC NHẬN conditional stream/entity-descriptor frame khi cấp số N2821 (tiền lệ N2818/N2819/N2820 stream-descriptor) -- recorded here and in deferred. No F1-F6 opened, no twin-register.

Frame: unsigned short width/height, begin only
when not generating (a begin throw never reaches
the finally end), resize, floor runs (short
floor/ore + unsigned byte consecutives, air floor
swapped to stone), per tile short block (null
becomes air), packed byte bit0 entity / bit2
data, data bytes + extra int, center boolean,
setBlock + build enabled, tile data assign +
onReadTileData, center entity readAll (throw
wrapped in IOException) or skipChunk,
onReadBuilding; no entity and no data reads
unsigned byte consecutives. Finally end only
when not generating.

N2018 shorthand note: N2018 ledger java_method is
the shorthand readMap(DataInput stream,
WorldContext context) with only 3 exact lines
(resize, air-to-stone, create) quoted as
dependency evidence for campaign world tiles;
its GD function consumes precomputed floor runs
and never reads a stream, so readMap itself was
not ported there. Those 3 lines are not
re-claimed here. No twin-register: the decl and
the stream body were never owned.

GD home: stem convention -- SourceSaveIOState.gd,
Java order (writeMap 199, readMap 278,
writeTeamBlocks 380).

FREE-check 6 steps at HEAD 5f7611b3 (2026-12-17):
full java_method 0-hit, decl+body pair 0-hit,
registry 0 source_save_version_read_map_state
symbols, planned files absent, GD symbol 0-hit.

Bundled-slice note: this script registers ONLY
its own method; the bundle merges into the SAME
N2821 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/SaveVersion.java'
PROOF = '/root/C08SaveVersionReadMapProof'
OWNER = 'SourceSaveIOState.source_save_version_read_map_state'
TESTS = ['test_c08_save_version_read_map_registration', 'test_all_c08_save_version_read_map_input_evidence_is_exact', 'test_save_version_read_map_state', 'test_reference_graph_and_actual_c08_save_version_read_map']
SLICE_SOURCES = [
    'core/src/mindustry/io/SaveVersion.java',
]
EXACT_EXPRS = ['    public void readMap(DataInput stream, WorldContext context) throws IOException{', '        int width = stream.readUnsignedShort();', '        int height = stream.readUnsignedShort();', '        boolean generating = context.isGenerating();', '        if(!generating) context.begin();', '            for(int i = 0; i < width * height; i++){', '                short floorid = stream.readShort();', '                short oreid = stream.readShort();', '                int consecutives = stream.readUnsignedByte();', '                Block block = content.block(stream.readShort());', '                Tile tile = context.tile(i);', '                if(block == null) block = Blocks.air;', '                byte packedCheck = stream.readByte();', '                boolean hadEntity = (packedCheck & 1) != 0;', '                boolean hadData = (packedCheck & 4) != 0;', '                    isCenter = stream.readBoolean();', '                    if(tile.build != null) tile.build.enabled = true;', '                    tile.data = data;', '                    tile.extraData = extraData;', '                    context.onReadTileData();', '                                    byte revision = in.b();', '                                    tile.build.readAll(in, revision);', '                        context.onReadBuilding();', "                }else if(!hadData){ //never read consecutive blocks if there's data", '                        context.tile(j).setBlock(block);', '            if(!generating) context.end();']
JAVA_METHOD = 'SaveVersion.readMap(DataInput,WorldContext)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['SaveVersion.readMap(DataInput,WorldContext) Windows Godot proof -- debt in GOAL.md section 5: the N2821 proof runs headless on Linux here and waits for a Windows Godot run.', 'SaveVersion.readMap(DataInput,WorldContext) verified FREE-check 6 steps at HEAD 5f7611b3 (2026-12-17): full java_method 0-hit (whitespace-normalized, `(` terminator, prefix SaveVersion.readMap( 0-hit; N2018 shorthand readMap(DataInput stream, WorldContext context) is evidence-only with 3 exact lines and a GD function over precomputed floor runs, no stream read), decl+body pair 0-hit in exact_exprs (N2018 resize/air-stone/create lines and N2773/N2778/N2797 shared lines not re-claimed), registry 0 source_save_version_read_map_state symbols, planned files absent, GD symbol 0-hit, N2821 free. No twin-register needed.', 'Frame: unsigned short dims, begin/end gated on not generating (begin throw skips end), floor runs with air-to-stone, packed entity/data bits, center-only entity chunk, readAll throw wrapped in IOException, consecutives only when no entity and no data. MAIN THREAD XÁC NHẬN conditional stream/entity-descriptor frame khi cấp số N2821 (tiền lệ N2818/N2819/N2820 stream-descriptor) -- recorded here and in deferred. No F1-F6 opened, no twin-register. (research C8-40 SLOT-B4.)', 'Canonical-only slice: io/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2778 precedent).', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2821 bundle (SaveVersion.readMap(DataInput,WorldContext), LegacySaveVersion.readLegacyEntities(DataInput), LegacySaveVersion2.readWorldEntities(DataInput,Prov[])) have their own register scripts and merge into the SAME N2821 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- SourceSaveIOState.gd in Java order within its file. Canonical-only: io/ has no /type/, no mirror.', 'Callee bodies (readLegacyShortChunk/skipLegacyShortChunk/readChunkReads/skipChunk/entity read/context create/tile/setBlock legs) are callee results, not ported here.']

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
        'width': a('int', '        int width = stream.readUnsignedShort();', 'Unsigned short map width.'),
        'height': a('int', '        int height = stream.readUnsignedShort();', 'Unsigned short map height.'),
        'generating': a('bool', '        boolean generating = context.isGenerating();', 'Generating flag gating begin/end.'),
        'air_id': a('int', '                if(block == null) block = Blocks.air;', 'Air block id descriptor.'),
        'stone_id': a('int', '                short floorid = stream.readShort();', 'Stone block id descriptor for air floors.'),
        'floor_runs': a('Array', '                int consecutives = stream.readUnsignedByte();', 'Floor run descriptors in stream order.'),
        'block_entries': a('Array', '                byte packedCheck = stream.readByte();', 'Per-tile block descriptors in stream order.'),
        'throws_at': a('String', '                                    tile.build.readAll(in, revision);', 'Throw site or empty.'),
        'error': a('String', '                                    tile.build.readAll(in, revision);', 'Throw message token.'),
    }
    method_outputs = {
        'ops': a('Array', '            for(int i = 0; i < width * height; i++){', 'Descriptor ops in Java order.'),
        'creates': a('Array', '                short oreid = stream.readShort();', 'Created tiles x/y/floor/ore/overlay.'),
        'set_blocks': a('Array', '                        context.tile(j).setBlock(block);', 'Set-block tile/block pairs.'),
        'begun': a('bool', '        if(!generating) context.begin();', 'True when context.begin ran.'),
        'ended': a('bool', '            if(!generating) context.end();', 'True when finally context.end ran.'),
        'error': a('String', '                                    tile.build.readAll(in, revision);', 'Throw message, empty when completed.'),
        'completed': a('bool', '            if(!generating) context.end();', 'True when the whole map read.'),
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
        ('N2821', OWNER, 'source_save_version_read_map_state', JAVA_FILE, 'mindustry.io.SaveVersion', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SaveVersion.readMap(DataInput,WorldContext) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SaveVersion.readMap(DataInput,WorldContext) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2821', {})
    source_symbols.upsert_source_slice(GODOT, 'N2821', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.SaveVersion'),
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
