"""Register World.unitHeight() (N2579).

World.unitHeight() (World.java:102-104) is one
slice (batch C8-18 SLOT-B, the second slot of
the Phase-2 batch after C8-17): a pure delegate
into height() (N2578) -- `return height()*tilesize;`
-- the map height in pixels, not the tile count.
height() returns the tile count (Tiles.height,
Tiles.java:13, `public final int width, height;`,
reached via the World.tiles field at
World.java:33) and tilesize is the Vars constant
(Vars.java:135, `public static final int tilesize
= 8`, via `import static mindustry.Vars.*` in
World.java:28); both are passed in as
precomputed int inputs, not hard-coded, and the
multiplication is int * int, returning an int.

Traps, all pinned by the proof (draft C8-18 §2):
(a) pixel height, not tile count -- the return
is height() * tilesize (100 tiles at tilesize 8
is 800 pixels); the proof pins 100 -> 800, not
100, and 256 -> 2048, not 256; (b) tilesize is
a precomputed input, not hard-coded 8 -- the
proof pins tilesize 16 (100 -> 1600) and
tilesize 4 (100 -> 400), so the function cannot
hard-code 8; (c) no null-check, no clamp --
Java multiplies straight through, so the proof
pins a negative tiles_height passing through
(-1 -> -8, -5 -> -40); (d) int32 range: Java
int is 32-bit while GDScript int is 64-bit --
the function adds NO wrap emulation (nothing
in the Java source says what happens past the
int32 range, and no behavior is invented);
the proof pins only values whose product stays
inside the int32 range, including the boundary
2147483647 at tilesize 1; (e) delegate, not a
re-implementation -- the GD function calls
source_world_height_state (N2578) and multiplies
its "height" by tilesize, so height() stays the
single source of the tile count.

This slice is CLEAN -- no twin-register: the
method body as a whole is 0-hit in the ledger
(java_method exact 0-hit, both body literals
0-hit), and no deferred reserves it. World.conv
(World.java:165-167) is a twin of
N638/N1078/N2284/N2293 and World.toTile
(World.java:174-176) is a twin of N918/N1401-N1404
-- neither is ported here. The registry key
`unit_update_bounds.world_unit_height` exists
but is only a call-site input of
`PortGame.source_unit_update_bounds_state`
(UnitComp.update() bounds, java_expr
`world.unitHeight()`), NOT a port of this
method -- no GD function for unitHeight()
existed before this slice. World.unitWidth()
(World.java:98-100) is the pair of this method
and was ported at N2574.

One GD function on the existing file
SourceWorldState.gd (created by N2556 for unconv;
unitHeight sits after height() and after unitWidth()
per Java order 94 < 98 < 102, before unconv at 170).
One slice source: World.java (plus the Tiles.java
field line for the tiles_height input and the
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
PROOF = '/root/C08WorldUnitHeightProof'
UNIT_HEIGHT_OWNER = 'SourceWorldState.source_world_unit_height_state'
TESTS = ['test_c08_world_unit_height_registration', 'test_all_c08_world_unit_height_input_evidence_is_exact', 'test_world_unit_height_state', 'test_reference_graph_and_actual_c08_world_unit_height']
# The slice source the N2579 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/World.java',
]
EXACT_EXPRS = [
    '    public int unitHeight(){',
    '        return height()*tilesize;',
    '    }',
]
JAVA_METHOD = 'World.unitHeight()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Pixel height, not tile count (World.java:103): `return height()*tilesize;` -- unitHeight() returns the map height in pixels (tile count times tilesize), NOT the tile count that height() returns; the GD function multiplies the height() result by the precomputed int tilesize input, pinned by the proof (100 tiles at tilesize 8 -> 800, not 100).',
    'tilesize is a precomputed input (World.java:28, Vars.java:135): tilesize resolves via `import static mindustry.Vars.*` to `public static final int tilesize = 8;` -- the GD function takes tilesize as an int input, not a hard-coded 8, pinned by the proof (tilesize 16 -> 1600, tilesize 4 -> 400 for 100 tiles).',
    'No null-check, no clamp (World.java:103): Java multiplies straight through with no null or bounds check, so a negative tiles_height computes straight through; the GD function takes tiles_height as a precomputed int input and multiplies it unchanged, pinned by the proof (-1 -> -8, -5 -> -40).',
    'int32 range (World.java:103): Java int is 32-bit while GDScript int is 64-bit; the pure function adds NO wrap emulation (nothing in the Java source says what happens past the int32 range, and no behavior is invented). The proof pins only values whose product stays inside the int32 range, including the boundary 2147483647 at tilesize 1.',
    'World.unitHeight() Windows Godot proof -- debt in GOAL.md section 5: the N2579 proof runs headless on Linux here and waits for a Windows Godot run.',
]

DECL_LINE = '    public int unitHeight(){'
HEIGHT_LINE = '    public final int width, height;'
TILESIZE_LINE = '    public static final int tilesize = 8;'
RETURN_LINE = '        return height()*tilesize;'


def definitions():
    def a(typ, expr, rule, source=WORLD, **extra):
        return backed(typ, source, expr, rule, **extra)

    unit_height_inputs = {
        'tiles_height': a('int', HEIGHT_LINE, 'The map height in tiles (Tiles.java:13, `public final int width, height;`, reached via the World.tiles field at World.java:33): a precomputed int input, not hard-coded -- the frame model of the Tiles height, passed through height() (N2578).', source=TILES),
        'tilesize': a('int', TILESIZE_LINE, 'The tile size in world units (Vars.java:135, `public static final int tilesize = 8`, via `import static mindustry.Vars.*` in World.java:28): a precomputed int input, not hard-coded -- the proof pins tilesize 16 and 4 to prove it is not hard-coded.', source=VARS),
    }
    unit_height_outputs = {
        'unit_height': a('int', RETURN_LINE, 'The map height in pixels (World.java:103, the whole method: height() * tilesize, an int -- the pixel height, not the tile count, with no clamp and no wrap emulation, per the int32 precedent).'),
    }
    return unit_height_inputs, unit_height_outputs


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
    unit_height_inputs, unit_height_outputs = definitions()

    entries = [
        ('N2579', UNIT_HEIGHT_OWNER, 'source_world_unit_height_state', WORLD, 'mindustry.core.World', JAVA_METHOD, unit_height_inputs, unit_height_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed World.unitHeight() state from World.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed World.unitHeight() state from World.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2579'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2579', dict(status='done', java_source=WORLD, java_class='mindustry.core.World', java_method=JAVA_METHOD, godot_owner=UNIT_HEIGHT_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2579'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
