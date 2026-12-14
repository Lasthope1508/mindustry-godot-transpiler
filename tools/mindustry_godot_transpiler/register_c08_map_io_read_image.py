"""MapIO.readImage(Pixmap, Tiles) (N2773, bundled).

MapIO.readImage(Pixmap, Tiles) is one of the two MapIO preview/readImage
methods of N2773 (research C8-37 SLOT-C3, Tier C,
canonical-only -- io/ has no /type/, nothing mirrors
into the type JSONs).

Pixmap-frame confirmed by main thread at numbering
2026-12-14 (B4 N2773 precedent).

Frame: color-to-block descriptor + hasBuilding skip + overlay/floor/multiblock/block branches verbatim + y-flip get + stone-default second pass.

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
the registry has 0 `source_map_io_read_image_state` symbols,
planned files absent, and the GD symbol 0-hit before
this slice. writeImage sibling already ported N2773 is distinct, not re-taken.

Bundled-slice note: this script registers ONLY
MapIO.readImage(Pixmap, Tiles). The other method of the bundle has its own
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
PROOF = '/root/C08MapIOReadImageProof'
OWNER = 'SourceTypeIOState.source_map_io_read_image_state'
TESTS = ['test_c08_map_io_read_image_registration', 'test_all_c08_map_io_read_image_input_evidence_is_exact', 'test_map_io_read_image_state', 'test_reference_graph_and_actual_c08_map_io_read_image']
SLICE_SOURCES = [
    'core/src/mindustry/io/MapIO.java',
]
EXACT_EXPRS = ['    public static void readImage(Pixmap pixmap, Tiles tiles){', '            int color = pixmap.get(tile.x, pixmap.height - 1 - tile.y);', '            Block block = ColorMapper.get(color);', '            if(block.hasBuilding()) continue;', '            if(block.isOverlay()){', '                tile.setOverlay(block.asFloor());', '            }else if(block.isFloor()){', '                tile.setFloor(block.asFloor());', '            }else if(block.isMultiblock()){', '                tile.setBlock(block, Team.derelict, 0);', '                tile.setBlock(block);', '            if(tile.floor() == Blocks.air){', '                tile.setFloor((Floor)Blocks.stone);', 'public class MapIO{']
JAVA_METHOD = 'MapIO.readImage(Pixmap, Tiles)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['MapIO.readImage(Pixmap, Tiles) Windows Godot proof -- debt in GOAL.md section 5: the N2773 proof runs headless on Linux here and waits for a Windows Godot run.', 'MapIO.readImage(Pixmap, Tiles) is CLEAN, verified FREE-check 6 steps at HEAD f42058bf (2026-12-14): java_method 0-hit (whitespace-normalized, `(` terminator), decl+body literals 0-hit in ledger exact_exprs, registry 0 `source_map_io_read_image_state` symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Pixmap-frame confirmation: Pixmap-frame confirmed by main thread at numbering 2026-12-14 (B4 N2773 precedent): stream/version/region descriptor ops + per-tile callback results precomputed as events for generatePreview(Map); pixmap descriptor grid + ColorMapper.get result precomputed per color for readImage; CachedTile/WorldContext anonymous bodies not ported.', 'Frame (research C8-37 SLOT-C3): color-to-block descriptor + hasBuilding skip + overlay/floor/multiblock/block branches verbatim + y-flip get + stone-default second pass.', "Bundled-slice note: this script registers ONLY MapIO.readImage(Pixmap, Tiles). The other MapIO preview/readImage method of the N2773 bundle has its own register script and merges into the SAME N2773 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home deviation: draft said SourceMapState, but stem convention wins -- existing map_io_* stems live in SourceTypeIOState.gd (N2773 precedent), so both N2773 functions go there, in Java order (generatePreview(Map) between loadMap(Map, WorldContext) and generatePreview(Tiles); readImage after writeImage). Canonical-only: io/ has no /type/, no mirror.']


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
        'width': a('int', '            int color = pixmap.get(tile.x, pixmap.height - 1 - tile.y);', 'Pixmap width for flat pixel grid indexing.'),
        'height': a('int', '            int color = pixmap.get(tile.x, pixmap.height - 1 - tile.y);', 'Pixmap height; y-flip get uses height - 1 - y.'),
        'pixels': a('Array', '            int color = pixmap.get(tile.x, pixmap.height - 1 - tile.y);', 'Pixmap descriptor flat int color grid, rows top-first.'),
        'tiles': a('Array', '        for(Tile tile : tiles){', 'Tile descriptors {x,y,floor} in Tiles iteration order; input not mutated.'),
        'block_by_color': a('Dictionary', '            Block block = ColorMapper.get(color);', 'ColorMapper.get result precomputed per color: {name,has_building,is_overlay,is_floor,is_multiblock}.'),
    }
    method_outputs = {
        'ops': a('Array', '                tile.setOverlay(block.asFloor());', 'set_overlay/set_floor/set_block descriptor ops in Java order, multiblock carries team derelict rotation 0, stone defaults appended in second pass.'),
        'tiles': a('Array', '                tile.setFloor((Floor)Blocks.stone);', 'Result tile descriptors with floor after setFloor/stone-default; input not mutated.'),
        'visited': a('Array', '        for(Tile tile : tiles){', 'Visited [x,y,color] triples in Tiles order with y-flip color.'),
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
        ('N2773', OWNER, 'source_map_io_read_image_state', JAVA_FILE, 'mindustry.io.MapIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MapIO.readImage(Pixmap, Tiles) state from MapIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MapIO.readImage(Pixmap, Tiles) state from MapIO.java.'))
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
