"""Register World.unitWidth() (N2574).

World.unitWidth() (World.java:98-100) is one
slice (batch C8-16 SLOT-C, the third slot of
the Phase-2 batch after C8-15): a pure delegate
into width() (N2565) -- `return width()*tilesize;`
-- the map width in pixels, not the tile count.
width() returns the tile count (Tiles.width,
Tiles.java:13, `public final int width, height;`,
reached via the World.tiles field at
World.java:33) and tilesize is the Vars constant
(Vars.java:135, `public static final int tilesize
= 8`, via `import static mindustry.Vars.*` in
World.java:28); both are passed in as
precomputed int inputs, not hard-coded, and the
multiplication is int * int, returning an int.

Traps, all pinned by the proof (draft C8-16 §3):
(a) pixel width, not tile count -- the return
is width() * tilesize (100 tiles at tilesize 8
is 800 pixels); the proof pins 100 -> 800, not
100, and 256 -> 2048, not 256; (b) tilesize is
a precomputed input, not hard-coded 8 -- the
proof pins tilesize 16 (100 -> 1600) and
tilesize 4 (100 -> 400), so the function cannot
hard-code 8; (c) no null-check, no clamp --
Java multiplies straight through, so the proof
pins a negative tiles_width passing through
(-1 -> -8, -5 -> -40); (d) int32 range: Java
int is 32-bit while GDScript int is 64-bit --
the function adds NO wrap emulation (nothing
in the Java source says what happens past the
int32 range, and no behavior is invented);
the proof pins only values whose product stays
inside the int32 range, including the boundary
2147483647 at tilesize 1; (e) delegate, not a
re-implementation -- the GD function calls
source_world_width_state (N2565) and multiplies
its "width" by tilesize, so width() stays the
single source of the tile count.

This slice is CLEAN -- no twin-register: the
method body as a whole is 0-hit in the ledger
(java_method exact 0-hit, both body literals
0-hit), and no deferred reserves it. World.conv
(World.java:165-167) is a twin of
N638/N1078/N2284/N2293 and World.toTile
(World.java:174-176) is a twin of N918/N1401-N1404
-- neither is ported here. World.height()
(World.java:94-96) is the pair of width() and
is a separate later slice (C8-18 SLOT-A);
World.unitHeight() (World.java:102-104) is the
pair of this method and delegates into height()
(C8-18 SLOT-B).

One GD function on the existing file
SourceWorldState.gd (created by N2556 for unconv;
unitWidth sits after width() and before unconv
per Java order 90 < 98 < 170, the N2548
SourceVersionState.gd precedent for file growth).
One slice source: World.java (plus the Tiles.java
field line for the tiles_width input and the
Vars.java line for the tilesize input).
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
VARS = 'core/src/mindustry/Vars.java'
PROOF = '/root/C08WorldUnitWidthProof'
UNIT_WIDTH_OWNER = 'SourceWorldState.source_world_unit_width_state'
TESTS = ['test_c08_world_unit_width_registration', 'test_all_c08_world_unit_width_input_evidence_is_exact', 'test_world_unit_width_state', 'test_reference_graph_and_actual_c08_world_unit_width']
# The slice source the N2574 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/World.java',
]
EXACT_EXPRS = [
    '    public int unitWidth(){',
    '        return width()*tilesize;',
    '    }',
]
JAVA_METHOD = 'World.unitWidth()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Pixel width, not tile count (World.java:99): `return width()*tilesize;` -- unitWidth() returns the map width in pixels (tile count times tilesize), NOT the tile count that width() returns; the GD function multiplies the width() result by the precomputed int tilesize input, pinned by the proof (100 tiles at tilesize 8 -> 800, not 100).',
    'tilesize is a precomputed input (World.java:28, Vars.java:135): tilesize resolves via `import static mindustry.Vars.*` to `public static final int tilesize = 8;` -- the GD function takes tilesize as an int input, not a hard-coded 8, pinned by the proof (tilesize 16 -> 1600, tilesize 4 -> 400 for 100 tiles).',
    'No null-check, no clamp (World.java:99): Java multiplies straight through with no null or bounds check, so a negative tiles_width computes straight through; the GD function takes tiles_width as a precomputed int input and multiplies it unchanged, pinned by the proof (-1 -> -8, -5 -> -40).',
    'int32 range (World.java:99): Java int is 32-bit while GDScript int is 64-bit; the pure function adds NO wrap emulation (nothing in the Java source says what happens past the int32 range, and no behavior is invented). The proof pins only values whose product stays inside the int32 range, including the boundary 2147483647 at tilesize 1.',
    'World.unitWidth() Windows Godot proof -- debt in GOAL.md section 5: the N2574 proof runs headless on Linux here and waits for a Windows Godot run.',
]

DECL_LINE = '    public int unitWidth(){'
WIDTH_LINE = '    public final int width, height;'
TILESIZE_LINE = '    public static final int tilesize = 8;'
RETURN_LINE = '        return width()*tilesize;'


def definitions():
    def a(typ, expr, rule, source=WORLD, **extra):
        return backed(typ, source, expr, rule, **extra)

    unit_width_inputs = {
        'tiles_width': a('int', WIDTH_LINE, 'The map width in tiles (Tiles.java:13, `public final int width, height;`, reached via the World.tiles field at World.java:33): a precomputed int input, not hard-coded -- the frame model of the Tiles width, passed through width() (N2565).', source=TILES),
        'tilesize': a('int', TILESIZE_LINE, 'The tile size in world units (Vars.java:135, `public static final int tilesize = 8`, via `import static mindustry.Vars.*` in World.java:28): a precomputed int input, not hard-coded -- the proof pins tilesize 16 and 4 to prove it is not hard-coded.', source=VARS),
    }
    unit_width_outputs = {
        'unit_width': a('int', RETURN_LINE, 'The map width in pixels (World.java:99, the whole method: width() * tilesize, an int -- the pixel width, not the tile count, with no clamp and no wrap emulation, per the int32 precedent).'),
    }
    return unit_width_inputs, unit_width_outputs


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
    unit_width_inputs, unit_width_outputs = definitions()

    entries = [
        ('N2574', UNIT_WIDTH_OWNER, 'source_world_unit_width_state', WORLD, 'mindustry.core.World', JAVA_METHOD, unit_width_inputs, unit_width_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed World.unitWidth() state from World.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed World.unitWidth() state from World.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2574'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2574', dict(status='done', java_source=WORLD, java_class='mindustry.core.World', java_method=JAVA_METHOD, godot_owner=UNIT_WIDTH_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2574'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
