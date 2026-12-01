"""Register World.packArray(int, int) (N2557).

World.packArray(int, int) (World.java:178-180) is one
slice (batch C8-11 SLOT-A, the first slot of the
Phase-2 batch after C8-10): a single pure row-major
index -- `return x + y * tiles.width;` -- the flat
index of tile (x, y) in a map whose width is
tiles.width. tiles.width is the Tiles field
(Tiles.java:13, `public final int width, height;`,
reached via the World.tiles field at World.java:33,
`public Tiles tiles = new Tiles(0, 0);`) and is
passed in as a precomputed int input, not
hard-coded.

Traps, all pinned by the proof (draft C8-11 §1):
(a) Java evaluates `y * tiles.width` before adding
`x` -- the expression order is kept verbatim, so
the proof pins a case that separates `x + y *
width` from `(x + y) * width` and from `x * y +
width`; (b) int32 overflow: Java int arithmetic
wraps on overflow while GDScript int is 64-bit --
the function adds NO wrap emulation (nothing in
the Java source says what happens past the int32
range, and no behavior is invented); the proof
pins only values inside the int32 range, including
the boundary (0, 214748364, 10) -> 2147483640 and
(2147483647, 0, 10) -> 2147483647; (c) no clamp:
a negative x or y computes straight through --
Java does no bounds or null check, so the proof
pins (-1, -1, 10) -> -11 and (-5, 2, 10) -> 15;
(d) this is a flat index, the row-major partner
of Tiles.geti -- not a coordinate, and the
docstring says so; (e) tiles.width is a
precomputed input -- a different width indexes
differently, so the function cannot hard-code a
width.

This slice is CLEAN -- no twin-register: the
method body as a whole is 0-hit in the ledger
(java_method exact 0-hit, both body literals
0-hit), and no deferred reserves it. World.conv
(World.java:165-167) is a twin of
N638/N1078/N2284/N2293 and World.toTile
(World.java:174-176) is a twin of N918/N1401-N1404
-- neither is ported here.

One GD function on the existing file
SourceWorldState.gd (created by N2556 for unconv;
packArray is the second function of the file,
after unconv per Java order 170 < 178, the N2548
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
PROOF = '/root/C08WorldPackArrayProof'
PACK_ARRAY_OWNER = 'SourceWorldState.source_world_pack_array_state'
TESTS = ['test_c08_world_pack_array_registration', 'test_all_c08_world_pack_array_input_evidence_is_exact', 'test_world_pack_array_state', 'test_reference_graph_and_actual_c08_world_pack_array']
# The slice source the N2557 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/World.java',
]
EXACT_EXPRS = [
    '    public int packArray(int x, int y){',
    '        return x + y * tiles.width;',
    '    }',
]
JAVA_METHOD = 'World.packArray(int, int)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Expression order (World.java:179): `return x + y * tiles.width;` -- Java evaluates `y * tiles.width` before adding `x`; the GD function keeps the plain expression verbatim, pinned by the proof (a case that separates `x + y * width` from `(x + y) * width` and from `x * y + width`).',
    'int32 overflow (World.java:179): Java int arithmetic wraps on overflow while GDScript int is 64-bit; the pure function adds NO wrap emulation (nothing in the Java source says what happens past the int32 range, and no behavior is invented). The proof pins only values inside the int32 range, including the boundary (0, 214748364, 10) -> 2147483640 and (2147483647, 0, 10) -> 2147483647.',
    'No clamp (World.java:179): a negative x or y computes straight through -- Java does no bounds or null check, so the proof pins (-1, -1, 10) -> -11 and (-5, 2, 10) -> 15.',
    'tiles.width is a precomputed input (World.java:33, Tiles.java:13): the World.tiles field is `public Tiles tiles = new Tiles(0, 0);` and Tiles.width is `public final int width, height;` -- the GD function takes tiles_width as an int input, not a hard-coded width, pinned by the proof (the same (x, y) indexes differently at width 5 and width 10).',
    'World.packArray(int, int) Windows Godot proof -- debt in GOAL.md section 5: the N2557 proof runs headless on Linux here and waits for a Windows Godot run.',
]

DECL_LINE = '    public int packArray(int x, int y){'
WIDTH_LINE = '    public final int width, height;'
RETURN_LINE = '        return x + y * tiles.width;'


def definitions():
    def a(typ, expr, rule, source=WORLD, **extra):
        return backed(typ, source, expr, rule, **extra)

    pack_array_inputs = {
        'x': a('int', DECL_LINE, 'The tile x coordinate to index (World.java:178, the `x` parameter; an int, the column of the tile).'),
        'y': a('int', DECL_LINE, 'The tile y coordinate to index (World.java:178, the `y` parameter; an int, the row of the tile).'),
        'tiles_width': a('int', WIDTH_LINE, 'The map width in tiles (Tiles.java:13, `public final int width, height;`, reached via the World.tiles field at World.java:33): a precomputed int input, not hard-coded -- the frame model of the Tiles width.', source=TILES),
    }
    pack_array_outputs = {
        'index': a('int', RETURN_LINE, 'The flat row-major index (World.java:179, the whole method: x + y * tiles.width, an int -- the plain expression, with no clamp and no wrap emulation, per the int32 precedent).'),
    }
    return pack_array_inputs, pack_array_outputs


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
    pack_array_inputs, pack_array_outputs = definitions()

    entries = [
        ('N2557', PACK_ARRAY_OWNER, 'source_world_pack_array_state', WORLD, 'mindustry.core.World', JAVA_METHOD, pack_array_inputs, pack_array_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed World.packArray(int, int) state from World.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed World.packArray(int, int) state from World.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2557'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2557', dict(status='done', java_source=WORLD, java_class='mindustry.core.World', java_method=JAVA_METHOD, godot_owner=PACK_ARRAY_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2557'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
