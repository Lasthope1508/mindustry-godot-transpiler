"""Register World.getQuadBounds(Rect) (N2627, bundled).

World.getQuadBounds(Rect) (World.java:240-242) is the third
of the six bundled methods of N2627 (batch C8-30, C8-28
SLOT-B6, Tier B, draft section 2 -- the whole
mixed-singles bundle bundles into 1 slice number: same
frame style, mirror java_source; N2627 ports Sector.name
+ Planet.getLastSector + World.getQuadBounds +
PayloadSeq.contains(Seq) + ModMeta.getMinMajor +
ModListing.toString):
    public Rect getQuadBounds(Rect in){
        return in.set(-finalWorldBounds, -finalWorldBounds, width() * tilesize + finalWorldBounds * 2, height() * tilesize + finalWorldBounds * 2);
    }
on `public class World` (World.java:30). The frame carries
the tile width/height, the tilesize and the
final-world-bounds margin as precomputed inputs; the GD
function returns a NEW 4-float Array [x, y, w, h] -- Java
mutates the `in` Rect, GD never mutates an input.

Bundled-slice note: this script registers ONLY
the World getQuadBounds. The other five methods
have their own register scripts and merge into the
SAME N2627 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is idempotent
and order preserving, so the scripts run in draft
order and any single run leaves the entry
coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
WORLD = 'core/src/mindustry/core/World.java'
PROOF = '/root/C08WorldGetQuadBoundsProof'
SOURCE_WORLD_GET_QUAD_BOUNDS_STATE_OWNER = 'SourceWorldState.source_world_get_quad_bounds_state'
TESTS = ['test_c08_world_get_quad_bounds_registration', 'test_all_c08_world_get_quad_bounds_input_evidence_is_exact', 'test_world_get_quad_bounds_state', 'test_reference_graph_and_actual_c08_world_get_quad_bounds']
# The slice sources the N2627 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/core/World.java',
]
FORMULA = '        return in.set(-finalWorldBounds, -finalWorldBounds, width() * tilesize + finalWorldBounds * 2, height() * tilesize + finalWorldBounds * 2);'
EXACT_EXPRS = [
    '    public Rect getQuadBounds(Rect in){',
    FORMULA,
    'public class World{',
]
JAVA_METHOD = 'World.getQuadBounds(Rect)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'World.getQuadBounds(Rect) Windows Godot proof -- debt in GOAL.md section 5: the N2627 proof runs headless on Linux here and waits for a Windows Godot run.',
    'World.getQuadBounds(Rect) is CLEAN, verified by the main thread (2026-12-08), no twin-register needed: java_method `World.getQuadBounds(Rect)` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_world_get_quad_bounds_state` symbols before this slice. No GD function returns quad bounds yet.',
    'The other five N2627 methods (Sector.name(), Planet.getLastSector(), PayloadSeq.contains(Seq), ModMeta.getMinMajor(), ModListing.toString()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the World getQuadBounds.',
    'The frame carries the tile width/height, the tilesize and the final-world-bounds margin as precomputed inputs; width()/height() were ported in N2565/N2578 but the frame takes their values, never the live World. The GD function returns a NEW 4-float Array [x, y, w, h] -- Java mutates the `in` Rect, GD never mutates an input.',
    'World.isInvalidMap() is NOT ported here (the pair of isGenerating, a later slice) and this slice holds no claim on it.',
]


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
    def a(typ, expr, rule, source=WORLD, **extra):
        return backed(typ, source, expr, rule, **extra)

    world_get_quad_bounds_inputs = {
        'tiles_width': a('int', FORMULA, 'The world width in tiles (World.java:240-242, `width()`): the tile width, precomputed -- the live World is never read from GD.'),
        'tiles_height': a('int', FORMULA, 'The world height in tiles (World.java:240-242, `height()`): the tile height, precomputed -- the live World is never read from GD.'),
        'tilesize': a('int', FORMULA, 'The tile size in pixels (World.java:240-242, `tilesize`): the pixels per tile, precomputed.'),
        'final_world_bounds': a('float', FORMULA, 'The final-world-bounds margin (World.java:240-242, `finalWorldBounds`): the bounds margin in pixels, precomputed -- a real float.'),
    }
    world_get_quad_bounds_outputs = {
        'quad_bounds': a('Array', FORMULA, 'The quad bounds (World.java:240-242, `in.set(...)`): a NEW 4-float Array [x, y, w, h] -- the Rect as [x, y, width, height], all slots real floats (the margin makes every slot a float).'),
    }
    return world_get_quad_bounds_inputs, world_get_quad_bounds_outputs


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
    world_get_quad_bounds_inputs, world_get_quad_bounds_outputs = definitions()

    entries = [
        ('N2627', SOURCE_WORLD_GET_QUAD_BOUNDS_STATE_OWNER, 'source_world_get_quad_bounds_state', WORLD, 'mindustry.core.World', JAVA_METHOD, world_get_quad_bounds_inputs, world_get_quad_bounds_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            # Zero params: skip the input schema entirely (the
            # N2486/N2422 precedent) -- an empty keys object fails
            # state-schema validation.
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed World.getQuadBounds(Rect) state from World.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed World.getQuadBounds(Rect) state from World.java.'))
        all_names.extend(names)

    # The N2627 ledger entry is shared by the six bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2627', {})
    source_symbols.upsert_source_slice(GODOT, 'N2627', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), WORLD),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.World'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), SOURCE_WORLD_GET_QUAD_BOUNDS_STATE_OWNER),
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
