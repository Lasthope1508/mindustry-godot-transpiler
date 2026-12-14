"""MapIO.generatePreview(Map) (N2773, bundled).

MapIO.generatePreview(Map) is one of the two MapIO preview/readImage
methods of N2773 (research C8-37 SLOT-C3, Tier C,
canonical-only -- io/ has no /type/, nothing mirrors
into the type JSONs).

Pixmap-frame confirmed by main thread at numbering
2026-12-14 (B4 N2773 precedent).

Frame: spawns/teams reset + stream/version/region descriptor ops + floor/wall grid colors; CachedTile/WorldContext anonymous bodies not ported, per-tile callback results precomputed as events, GD applies branches/spawn/team/y-flip verbatim.

GD home deviation: draft said SourceMapState, but stem
convention wins -- existing map_io_* stems live in
SourceTypeIOState.gd (N2773 precedent), so both N2773
functions go there, in Java order (generatePreview(Map)
between loadMap(Map, WorldContext) and
generatePreview(Tiles); readImage after writeImage).
Canonical-only: io/ has no /type/, no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD f42058bf (2026-12-14) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator), the
decl+body literals 0-hit in every slice's exact_exprs,
the registry has 0 `source_map_io_generate_preview_map_state` symbols,
planned files absent, and the GD symbol 0-hit before
this slice. generatePreview(Tiles) sibling already ported N2773 is a distinct overload, not re-taken.

Bundled-slice note: this script registers ONLY
MapIO.generatePreview(Map). The other method of the bundle has its own
register script and merges into the SAME N2773 ledger
entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N2585
precedent); the merge is idempotent and order
preserving, so the scripts run in bundle order and any
single run leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/MapIO.java'
PROOF = '/root/C08MapIOGeneratePreviewMapProof'
OWNER = 'SourceTypeIOState.source_map_io_generate_preview_map_state'
TESTS = ['test_c08_map_io_generate_preview_map_registration', 'test_all_c08_map_io_generate_preview_map_input_evidence_is_exact', 'test_map_io_generate_preview_map_state', 'test_reference_graph_and_actual_c08_map_io_generate_preview_map']
SLICE_SOURCES = [
    'core/src/mindustry/io/MapIO.java',
]
EXACT_EXPRS = ['    public static Pixmap generatePreview(Map map) throws IOException{', '        map.spawns = 0;', '        map.teams.clear();', '            SaveIO.readHeader(stream);', '            if(ver == null) throw new IOException("Unknown save version: " + version + ". Are you trying to load a save from a newer version?");', '            if(ver.version >= 12) ver.skipChunk(stream);', '            if(ver.version == 11) ver.skipChunk(stream);', '                    if(content.block(overlayID) == Blocks.spawn){', '                        map.spawns ++;', '            floors.draw(walls, true);', '            walls.dispose();', '            content.setTemporaryMapper(null);', 'public class MapIO{']
JAVA_METHOD = 'MapIO.generatePreview(Map)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['MapIO.generatePreview(Map) Windows Godot proof -- debt in GOAL.md section 5: the N2773 proof runs headless on Linux here and waits for a Windows Godot run.', 'MapIO.generatePreview(Map) is CLEAN, verified FREE-check 6 steps at HEAD f42058bf (2026-12-14): java_method 0-hit (whitespace-normalized, `(` terminator), decl+body literals 0-hit in ledger exact_exprs, registry 0 `source_map_io_generate_preview_map_state` symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Pixmap-frame confirmation: Pixmap-frame confirmed by main thread at numbering 2026-12-14 (B4 N2773 precedent): stream/version/region descriptor ops + per-tile callback results precomputed as events for generatePreview(Map); pixmap descriptor grid + ColorMapper.get result precomputed per color for readImage; CachedTile/WorldContext anonymous bodies not ported.', 'Frame (research C8-37 SLOT-C3): spawns/teams reset + stream/version/region descriptor ops + floor/wall grid colors; CachedTile/WorldContext anonymous bodies not ported, per-tile callback results precomputed as events, GD applies branches/spawn/team/y-flip verbatim.', "Bundled-slice note: this script registers ONLY MapIO.generatePreview(Map). The other MapIO preview/readImage method of the N2773 bundle has its own register script and merges into the SAME N2773 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home deviation: draft said SourceMapState, but stem convention wins -- existing map_io_* stems live in SourceTypeIOState.gd (N2773 precedent), so both N2773 functions go there, in Java order (generatePreview(Map) between loadMap(Map, WorldContext) and generatePreview(Tiles); readImage after writeImage). Canonical-only: io/ has no /type/, no mirror.']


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
        'width': a('int', '            Pixmap floors = new Pixmap(map.width, map.height);', 'Map width; floors/walls pixmap descriptor width.'),
        'height': a('int', '            Pixmap floors = new Pixmap(map.width, map.height);', 'Map height; y-flip uses height - 1 - y.'),
        'version': a('int', '            int version = stream.readInt();', 'Save version int read from stream, precomputed; drives skipChunk branches and unknown-version message.'),
        'save_writer_present': a('bool', '            SaveVersion ver = SaveIO.getSaveWriter(version);', 'Whether getSaveWriter(version) returned non-null, precomputed.'),
        'events': a('Array', '            ver.readRegion("preview_map", stream, counter, in -> ver.readMap(in, new WorldContext(){', 'Per-tile callback events in read order (create/set_block/building/tile_data) with colorFor/minimapColor/team-color results precomputed; CachedTile/WorldContext anonymous bodies not ported.'),
    }
    method_outputs = {
        'throws': a('bool', '            if(ver == null) throw new IOException("Unknown save version: " + version + ". Are you trying to load a save from a newer version?");', 'True on unknown save version.'),
        'message': a('String', '            if(ver == null) throw new IOException("Unknown save version: " + version + ". Are you trying to load a save from a newer version?");', 'Unknown-version IOException message built in GD verbatim, empty on success.'),
        'ops': a('Array', '            ver.readRegion("meta", stream, counter, ver::readStringMap);', 'Descriptor ops in Java order: read_header, meta region, version skipChunk, content region, preview_map region, draw/dispose, finally set_temporary_mapper_null.'),
        'spawns': a('int', '                        map.spawns ++;', 'Spawn overlay count after reset to 0.'),
        'teams': a('Array', '                            map.teams.add(tile.build.team.id);', 'Core team ids added after teams.clear(), IntSet dedupe.'),
        'pixmap': a('Dictionary', '            floors.draw(walls, true);', 'Floors pixmap descriptor {width,height,pixels} after walls drawn over, y-flipped rows; empty on throw.'),
    }
    return method_inputs, method_outputs


def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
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
        ('N2773', OWNER, 'source_map_io_generate_preview_map_state', JAVA_FILE, 'mindustry.io.MapIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MapIO.generatePreview(Map) state from MapIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MapIO.generatePreview(Map) state from MapIO.java.'))
        all_names.extend(names)

    # The N2773 ledger entry is shared by the two bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2773', {})
    source_symbols.upsert_source_slice(GODOT, 'N2773', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.MapIO'),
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
