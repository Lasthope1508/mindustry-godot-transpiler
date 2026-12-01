"""Register World.unconv(float) (N2556).

World.unconv(float) (World.java:170-172) is one
slice (batch C8-10 SLOT-C, the third slot of the
Phase-2 batch after C8-9): a single pure
multiplication -- `return coord * tilesize;` --
converting tile coordinates to world coordinates,
the multiply direction of the conv/unconv pair.
tilesize is the Vars constant (Vars.java:135,
`public static final int tilesize = 8`, reached
via `import static mindustry.Vars.*` in
World.java:28) and is passed in as a precomputed
float input, not hard-coded.

Traps, all pinned by the proof (draft C8-10 §3):
(a) Java float is 32-bit while GDScript float is
64-bit -- the pure function adds NO rounding
epsilon (the N2293 sense / Radar read-write
precedent); the proof round-trips float32-safe
values exactly and checks the inexact value 0.1
with is_equal_approx; (b) zero sign (the Godot
4.6.2 trap): -0.0 * tilesize stays -0.0 in IEEE,
so the proof generates -0.0 by runtime negation,
never a -0.0 literal, and pins the sign with a
reciprocal check (1.0 / -0.0 is -inf); (c)
tilesize is a precomputed input -- a different
tilesize value scales differently, so the
function cannot hard-code 8; (d) conv is NOT
this slice: World.conv(float) (World.java:165-167,
`return coord / tilesize;`, the divide direction)
is a twin of N638/N1078/N2284/N2293 and needs a
separate twin-register approval -- unconv is the
multiply direction, a separate method; World.toTile
(World.java:174-176) is likewise a twin of
N918/N1401-N1404 and is not ported here.

This slice is CLEAN -- no twin-register: the
method body as a whole is 0-hit in the ledger
(java_method exact 0-hit, both body literals
0-hit), and no deferred reserves it. The single
'unconv' hit in the ledger is N2264's call-site
exact_expr (`targetPos.set(World.unconv((float)p1),
World.unconv((float)p2));`) -- a consumer of the
method, not its definition.

One GD function on the NEW file SourceWorldState.gd
(World has no GD home of its own yet; unconv is
the first function of the file, the N2548
SourceVersionState.gd precedent). One slice
source: World.java (plus the Vars.java constant
line for the tilesize input).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
WORLD = 'core/src/mindustry/core/World.java'
VARS = 'core/src/mindustry/Vars.java'
PROOF = '/root/C08WorldUnconvProof'
UNCONV_OWNER = 'SourceWorldState.source_world_unconv_state'
TESTS = ['test_c08_world_unconv_registration', 'test_all_c08_world_unconv_input_evidence_is_exact', 'test_world_unconv_state', 'test_reference_graph_and_actual_c08_world_unconv']
# The slice source the N2556 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/World.java',
]
EXACT_EXPRS = [
    '    public static float unconv(float coord){',
    '        return coord * tilesize;',
    '    }',
]
JAVA_METHOD = 'World.unconv(float)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Float32 vs float64 (World.java:171): `return coord * tilesize;` -- Java computes in float32 (coord is float, tilesize is the int constant Vars.tilesize = 8, Vars.java:135) while GDScript float is 64-bit; the pure function adds NO rounding epsilon (the N2293 sense / Radar read-write precedent). The GD function keeps the plain product, pinned by the proof (float32-safe values round-trip exactly, the inexact value 0.1 is checked with is_equal_approx).',
    'Zero sign (World.java:171, Godot 4.6.2 trap): -0.0 * tilesize stays -0.0 in IEEE, so a negative-zero coord must come back negative-zero -- the proof generates -0.0 by runtime negation, never a -0.0 literal (float zero constants in one script take the sign of the first zero constant in the file), pinned by the proof (a reciprocal check: 1.0 / -0.0 is -inf, 1.0 / +0.0 is +inf).',
    'tilesize is a precomputed input (World.java:28, Vars.java:135): `import static mindustry.Vars.*;` brings in `public static final int tilesize = 8` -- the GD function takes tilesize as a float input, not a hard-coded 8, pinned by the proof (a tilesize of 16.0 scales 1.5 to 24.0, a tilesize of 4.0 scales 2.0 to 8.0).',
    'conv is NOT this slice (World.java:165-167): `return coord / tilesize;` -- World.conv(float), the divide direction of the pair, is a twin of N638/N1078/N2284/N2293 (its decl and return are their exact_exprs) and needs a separate twin-register approval; World.toTile(float) (World.java:174-176) is likewise a twin of N918/N1401-N1404. unconv is the multiply direction, a separate method, and neither conv nor toTile is ported here.',
    'World.unconv(float) Windows Godot proof -- debt in GOAL.md section 5: the N2556 proof runs headless on Linux here and waits for a Windows Godot run.',
]

DECL_LINE = '    public static float unconv(float coord){'
TILESIZE_LINE = '    public static final int tilesize = 8;'
RETURN_LINE = '        return coord * tilesize;'


def definitions():
    def a(typ, expr, rule, source=WORLD, **extra):
        return backed(typ, source, expr, rule, **extra)

    unconv_inputs = {
        'coord': a('float', DECL_LINE, 'The tile coordinate to convert (World.java:170, the `coord` parameter; a float, converted to world coordinates by multiplying by tilesize).'),
        'tilesize': a('float', TILESIZE_LINE, 'The tile size in world units (Vars.java:135, `public static final int tilesize = 8`, reached via `import static mindustry.Vars.*` in World.java:28): a precomputed float input, not hard-coded -- the frame model of the Vars constant.', source=VARS),
    }
    unconv_outputs = {
        'world_coord': a('float', RETURN_LINE, 'The world coordinate (World.java:171, the whole method: coord * tilesize, a float -- the product, with no rounding epsilon, per the float32/float64 precedent).'),
    }
    return unconv_inputs, unconv_outputs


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
    unconv_inputs, unconv_outputs = definitions()

    entries = [
        ('N2556', UNCONV_OWNER, 'source_world_unconv_state', WORLD, 'mindustry.core.World', JAVA_METHOD, unconv_inputs, unconv_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed World.unconv(float) state from World.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed World.unconv(float) state from World.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2556'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2556', dict(status='done', java_source=WORLD, java_class='mindustry.core.World', java_method=JAVA_METHOD, godot_owner=UNCONV_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2556'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
