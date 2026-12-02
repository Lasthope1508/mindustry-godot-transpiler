"""Register World.width() (N2565).

World.width() (World.java:90-92) is one slice
(batch C8-13 SLOT-C, the third slot of the
Phase-2 batch after C8-12): a single pure
accessor -- `return tiles.width;` -- the map
width in tiles, not pixels. tiles.width is the
Tiles field (Tiles.java:13, `public final int
width, height;`, reached via the World.tiles
field at World.java:33, `public Tiles tiles =
new Tiles(0, 0);`) and is passed in as a
precomputed int input, not hard-coded.

Traps, all pinned by the proof (draft C8-13 §3):
(a) no null-check, no clamp -- Java returns
`tiles.width` straight through, so the proof
pins a negative tiles_width passing through
(-1 -> -1); (b) tile count, not pixels -- the
return is the number of tiles horizontally,
NOT width() * tilesize (that product is
unitWidth(), a separate later slice that
delegates into width()); the proof pins
100 -> 100, not 800; (c) tiles.width is a
precomputed input -- a different width returns
a different value, so the function cannot
hard-code a width; (d) int32 range: Java int
is 32-bit while GDScript int is 64-bit -- the
function adds NO wrap emulation (nothing in
the Java source says what happens past the
int32 range, and no behavior is invented);
the proof pins only values inside the int32
range, including the boundary 2147483647.

This slice is CLEAN -- no twin-register: the
method body as a whole is 0-hit in the ledger
(java_method exact 0-hit, both body literals
0-hit), and no deferred reserves it. World.conv
(World.java:165-167) is a twin of
N638/N1078/N2284/N2293 and World.toTile
(World.java:174-176) is a twin of N918/N1401-N1404
-- neither is ported here. World.height()
(World.java:94-96) is the pair of this method
and is a separate later slice (C8-14 BACKUP-E).

One GD function on the existing file
SourceWorldState.gd (created by N2556 for unconv;
width is the first function of the file, before
unconv per Java order 90 < 170, the N2548
SourceVersionState.gd precedent for file growth).
One slice source: World.java (plus the Tiles.java
field line for the tiles_width input).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
WORLD = 'core/src/mindustry/core/World.java'
TILES = 'core/src/mindustry/world/Tiles.java'
PROOF = '/root/C08WorldWidthProof'
WIDTH_OWNER = 'SourceWorldState.source_world_width_state'
TESTS = ['test_c08_world_width_registration', 'test_all_c08_world_width_input_evidence_is_exact', 'test_world_width_state', 'test_reference_graph_and_actual_c08_world_width']
# The slice source the N2565 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/World.java',
]
EXACT_EXPRS = [
    '    public int width(){',
    '        return tiles.width;',
    '    }',
]
JAVA_METHOD = 'World.width()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'No null-check, no clamp (World.java:91): `return tiles.width;` -- Java does no null check on tiles and no bounds check, so a negative tiles_width computes straight through; the GD function takes tiles_width as a precomputed int input and returns it unchanged, pinned by the proof (-1 -> -1, -5 -> -5).',
    'Tile count, not pixels (World.java:91): width() returns the number of tiles horizontally, NOT width() * tilesize -- that product is unitWidth(), a separate later slice that delegates into width() (draft C8-13 §7). The proof pins 100 -> 100, not 800 (100 tiles at tilesize 8 would be 800 pixels).',
    'tiles.width is a precomputed input (World.java:33, Tiles.java:13): the World.tiles field is `public Tiles tiles = new Tiles(0, 0);` and Tiles.width is `public final int width, height;` -- the GD function takes tiles_width as an int input, not a hard-coded width, pinned by the proof (different widths return different values: 64 -> 64, 128 -> 128, 256 -> 256).',
    'int32 range (World.java:91): Java int is 32-bit while GDScript int is 64-bit; the pure function adds NO wrap emulation (nothing in the Java source says what happens past the int32 range, and no behavior is invented). The proof pins only values inside the int32 range, including the boundary 2147483647.',
    'World.width() Windows Godot proof -- debt in GOAL.md section 5: the N2565 proof runs headless on Linux here and waits for a Windows Godot run.',
]

DECL_LINE = '    public int width(){'
WIDTH_LINE = '    public final int width, height;'
RETURN_LINE = '        return tiles.width;'


def definitions():
    def a(typ, expr, rule, source=WORLD, **extra):
        return backed(typ, source, expr, rule, **extra)

    width_inputs = {
        'tiles_width': a('int', WIDTH_LINE, 'The map width in tiles (Tiles.java:13, `public final int width, height;`, reached via the World.tiles field at World.java:33): a precomputed int input, not hard-coded -- the frame model of the Tiles width.', source=TILES),
    }
    width_outputs = {
        'width': a('int', RETURN_LINE, 'The map width in tiles (World.java:91, the whole method: tiles.width, an int -- the tile count, not pixels, with no clamp and no wrap emulation, per the int32 precedent).'),
    }
    return width_inputs, width_outputs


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
    width_inputs, width_outputs = definitions()

    entries = [
        ('N2565', WIDTH_OWNER, 'source_world_width_state', WORLD, 'mindustry.core.World', JAVA_METHOD, width_inputs, width_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed World.width() state from World.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed World.width() state from World.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2565'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2565', dict(status='done', java_source=WORLD, java_class='mindustry.core.World', java_method=JAVA_METHOD, godot_owner=WIDTH_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2565'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
