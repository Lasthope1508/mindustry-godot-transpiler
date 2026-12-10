"""Register MirrorFilter.apply(GenerateInput) (N2670, bundled).

MirrorFilter.apply(GenerateInput) (MirrorFilter.java:33-52) is one
of the five bundled methods of N2670 (batch C8-38,
C8-31 SLOT-B2, Tier B, canonical-only):
    public void apply(GenerateInput in){
        v1.trnsExact(angle - 90, 1f);
        v2.set(v1).scl(-1f);

        v1.add(in.width/2f - 0.5f, in.height/2f - 0.5f);
        v2.add(in.width/2f - 0.5f, in.height/2f - 0.5f);

        v3.set(in.x, in.y);

        if(!left(v1, v2, v3)){
            mirror(in.width, in.height, v3, v1.x, v1.y, v2.x, v2.y);
            Tile tile = in.tile(v3.x, v3.y);
            in.floor = tile.floor();
            if(!tile.block().synthetic()){
                in.block = tile.block();
            }
            in.overlay = tile.overlay();
            in.packedData = tile.getPackedData();
        }
    }
with the private helpers in the same file:
    void mirror(int width, int height, Vec2 p, float x0, float y0, float x1, float y1){
        //special case: uneven map mirrored at 45 degree angle (or someone might just want rotational symmetry)
        if((width != height && angle % 90 != 0) || rotate){
            p.x = width - p.x - 1;
            p.y = height - p.y - 1;
        }else{
            float dx = x1 - x0;
            float dy = y1 - y0;

            float a = (dx * dx - dy * dy) / (dx * dx + dy * dy);
            float b = 2 * dx * dy / (dx * dx + dy * dy);

            p.set((a * (p.x - x0) + b * (p.y - y0) + x0), (b * (p.x - x0) - a * (p.y - y0) + y0));
        }
    }

    boolean left(Vec2 a, Vec2 b, Vec2 c){
        return ((b.x - a.x)*(c.y - a.y) > (b.y - a.y)*(c.x - a.x));
    }

    void clipHalfLine(Vec2 v, float xmin, float ymin, float xmax, float ymax){
        //finds the coordinates of the intersection of the half line created by the vector at (0,0) with the clipping rectangle
        v.scl(1f / Math.max(Math.abs(v.x < 0 ? v.x / xmin : v.x / xmax), Math.abs(v.y < 0 ? v.y / ymin : v.y / ymax)));
    }
on `public class MirrorFilter extends GenerateFilter{`
(MirrorFilter.java:8). `left()` is already ported in N2613 as
source_mirror_filter_left_state -- apply() calls it directly
(the N2669 cross-call precedent: fixName calls checkColor).
`mirror()` is only ever called from apply(), so it is INLINED
into the GD apply function. `clipHalfLine()` is only called from
draw() (MirrorFilter.java:55-70, not this slice), so it rides
as a plain GD helper `_mirror_filter_clip_half_line` (no
`source_` prefix, unregistered -- the validator only
discovers `source_`/`generated_`/`tile_` functions), covered
by 2 keys in the Mirror proof.
Frame: the mirrored tile is live world state, so the frame
supplies the map precomputed as a Dictionary keyed "x,y" of
tile records {block, floor, overlay, packed_data,
block_synthetic} (absolute coords, GenerateInput.tile()
clamping already applied -- the N2645 precedent); angle/rotate
config values are precomputed, blocks travel by name String,
and tile.block().synthetic() is a live type test precomputed
as a per-tile bool. `trnsExact` uses Math.cos/Math.sin (double),
NOT the Mathf sin/cos lookup table; Java radians are float32
((angle-90) * 0.017453292f) while GD deg_to_rad is double --
about 1e-8 approximation, noted in DEFERRED. `angle % 90` is
Java float remainder -- GD fmod(angle, 90.0).
GD home: SourceGenerateFilterState.gd (EXISTING -- fifth of the
five N2670 apply() functions, appended at the end of the file
in draft order (Clear, Blend, Median, OreMedian, Mirror), after
source_ore_median_filter_apply_state) (canonical-only --
MirrorFilter lives in maps/filters/, nothing mirrors into the
type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 12e7d60f (2026-12-10)
that all five java_methods are 0-hit in the ledger
(whitespace-normalized), the distinctive body
literals are 0-hit in every slice's exact_exprs,
the registry has no sibling symbol for any of the
five filter apply methods and all five GD symbols
are 0-hit before this slice. The generic
`blocks.clear();` literal appears in N2128-N2130
/N2139 but belongs to UnitFactory/UnitAssembler
build methods, NOT MedianFilter -- not a twin.
`MirrorFilter.left()` is NOT re-registered here:
it already exists as source_mirror_filter_left_state
(N2613) and apply() calls it directly.

Bundled-slice note: this script registers ONLY
MirrorFilter.apply(GenerateInput). The four sibling
apply() methods have their own register scripts
and merge into the SAME N2670 ledger entry
(combined java_method / godot_owner / runtime_proof
joined with "; ", the N1800/N2585 precedent); the
merge is idempotent and order preserving, so the
scripts run in bundle order and any single run
leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/filters/MirrorFilter.java'
PROOF = '/root/C08MirrorFilterApplyProof'
OWNER = 'SourceGenerateFilterState.source_mirror_filter_apply_state'
TESTS = ['test_c08_mirror_filter_apply_registration', 'test_all_c08_mirror_filter_apply_input_evidence_is_exact', 'test_mirror_filter_apply_state', 'test_reference_graph_and_actual_c08_mirror_filter_apply']
# The slice sources the N2670 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/maps/filters/MirrorFilter.java',
]
DECL = '    public void apply(GenerateInput in){'
TRNS = '        v1.trnsExact(angle - 90, 1f);'
V2 = '        v2.set(v1).scl(-1f);'
ADD1 = '        v1.add(in.width/2f - 0.5f, in.height/2f - 0.5f);'
ADD2 = '        v2.add(in.width/2f - 0.5f, in.height/2f - 0.5f);'
V3 = '        v3.set(in.x, in.y);'
LEFT_CHECK = '        if(!left(v1, v2, v3)){'
MIRROR_CALL = '            mirror(in.width, in.height, v3, v1.x, v1.y, v2.x, v2.y);'
LOOKUP = '            Tile tile = in.tile(v3.x, v3.y);'
SET_FLOOR = '            in.floor = tile.floor();'
SYNTH_CHECK = '            if(!tile.block().synthetic()){'
SET_BLOCK = '                in.block = tile.block();'
SET_OVERLAY = '            in.overlay = tile.overlay();'
SET_PACKED = '            in.packedData = tile.getPackedData();'
MIRROR_DECL = '    void mirror(int width, int height, Vec2 p, float x0, float y0, float x1, float y1){'
MIRROR_SPECIAL = '        if((width != height && angle % 90 != 0) || rotate){'
MIRROR_PX = '            p.x = width - p.x - 1;'
MIRROR_PY = '            p.y = height - p.y - 1;'
MIRROR_DX = '            float dx = x1 - x0;'
MIRROR_DY = '            float dy = y1 - y0;'
MIRROR_A = '            float a = (dx * dx - dy * dy) / (dx * dx + dy * dy);'
MIRROR_B = '            float b = 2 * dx * dy / (dx * dx + dy * dy);'
MIRROR_SET = '            p.set((a * (p.x - x0) + b * (p.y - y0) + x0), (b * (p.x - x0) - a * (p.y - y0) + y0));'
LEFT_DECL = '    boolean left(Vec2 a, Vec2 b, Vec2 c){'
LEFT_BODY = '        return ((b.x - a.x)*(c.y - a.y) > (b.y - a.y)*(c.x - a.x));'
CLIP_DECL = '    void clipHalfLine(Vec2 v, float xmin, float ymin, float xmax, float ymax){'
CLIP_BODY = '        v.scl(1f / Math.max(Math.abs(v.x < 0 ? v.x / xmin : v.x / xmax), Math.abs(v.y < 0 ? v.y / ymin : v.y / ymax)));'
EXACT_EXPRS = [
    DECL,
    TRNS,
    V2,
    ADD1,
    ADD2,
    V3,
    LEFT_CHECK,
    MIRROR_CALL,
    LOOKUP,
    SET_FLOOR,
    SYNTH_CHECK,
    SET_BLOCK,
    SET_OVERLAY,
    SET_PACKED,
    MIRROR_DECL,
    MIRROR_SPECIAL,
    MIRROR_PX,
    MIRROR_PY,
    MIRROR_DX,
    MIRROR_DY,
    MIRROR_A,
    MIRROR_B,
    MIRROR_SET,
    LEFT_DECL,
    LEFT_BODY,
    CLIP_DECL,
    CLIP_BODY,
    'public class MirrorFilter extends GenerateFilter{',
]
JAVA_METHOD = 'MirrorFilter.apply(GenerateInput)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 7 entries.
DEFERRED = [
    'MirrorFilter.apply(GenerateInput) Windows Godot proof -- debt in GOAL.md section 5: the N2670 proof runs headless on Linux here and waits for a Windows Godot run.',
    'MirrorFilter.apply(GenerateInput) is CLEAN, verified by the main thread (2026-12-10, HEAD 12e7d60f): java_method 0-hit (whitespace-normalized), the distinctive body literals 0-hit in ledger exact_exprs, the registry has no sibling symbol and the GD symbol is 0-hit. No twin-register needed.',
    'Frame (C8-31 SLOT-B2): the mirrored tile is live world state -- the frame supplies the map precomputed as a Dictionary keyed "x,y" of tile records {block, floor, overlay, packed_data, block_synthetic} (GenerateInput.tile() clamping already applied, the N2645 precedent); tile.block().synthetic() is precomputed as a per-tile bool.',
    'Bundled-slice note: this script registers ONLY MirrorFilter.apply(GenerateInput). The four sibling apply() methods have their own register scripts and merge into the SAME N2670 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'Helper ride-along: MirrorFilter.left() is already ported in N2613 as source_mirror_filter_left_state -- apply() calls it directly (the N2669 cross-call precedent), NOT re-registered. mirror() is only ever called from apply(), so it is INLINED into the GD apply function. clipHalfLine() is only called from draw() (not this slice), so it rides as a plain GD helper _mirror_filter_clip_half_line (no source_ prefix, unregistered -- the validator only discovers source_/generated_/tile_ functions), covered by 2 keys in the Mirror proof.',
    'trnsExact uses Math.cos/Math.sin (double), NOT the Mathf sin/cos lookup table; Java radians are float32 ((angle-90) * 0.017453292f) while GD deg_to_rad is double -- about 1e-8 approximation on the mirror line endpoints. The mirror lookup clamps like GenerateInput.tile() (the N2645 precedent): a mirrored point outside the map clamps to the edge tile.',
    'clipHalfLine returns a Vector2, whose components are float32 -- the proof compares with epsilon 1e-6, not 1e-9 (float32 rounding is about 8e-8 at these magnitudes; verified live: (-6,2) scales to (-10, 10/3) with y off by 7.9e-8). The non-square special case fires when width != height AND angle % 90 != 0, or when rotate is set -- angle % 90 is Java float remainder, GD fmod(angle, 90.0).',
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
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'in_block': a('String', SET_BLOCK, 'The input block name (MirrorFilter.java:47): kept when the tile is on the left side of the mirror line, or when the mirrored tile block is synthetic.'),
        'in_floor': a('String', SET_FLOOR, 'The input floor name (MirrorFilter.java:46): replaced by the mirrored tile floor when the tile is on the right side.'),
        'in_overlay': a('String', SET_OVERLAY, 'The input overlay name (MirrorFilter.java:50): replaced by the mirrored tile overlay when the tile is on the right side.'),
        'in_packed_data': a('int', SET_PACKED, 'The input packed data (MirrorFilter.java:51): replaced by the mirrored tile packed data when the tile is on the right side.'),
        'in_x': a('int', V3, 'The input tile x (MirrorFilter.java:41): the point to test against the mirror line and to mirror.'),
        'in_y': a('int', V3, 'The input tile y (MirrorFilter.java:41): the point to test against the mirror line and to mirror.'),
        'width': a('int', ADD1, 'The map width in tiles (MirrorFilter.java:38): centers the mirror line and gates the non-square special case.'),
        'height': a('int', ADD1, 'The map height in tiles (MirrorFilter.java:38): centers the mirror line and gates the non-square special case.'),
        'angle': a('int', TRNS, 'The mirror angle in degrees (MirrorFilter.java:34): the mirror line direction -- trnsExact(angle - 90, 1).'),
        'rotate': a('bool', MIRROR_SPECIAL, 'Whether to rotate-mirror the point itself (MirrorFilter.java:74): forces the non-square special case.'),
        'grid': a('Dictionary', LOOKUP, 'The precomputed map tiles (MirrorFilter.java:44): a Dictionary keyed "x,y" of tile records {block, floor, overlay, packed_data, block_synthetic}, with GenerateInput.tile() clamping already applied.'),
    }
    method_outputs = {
        'block': a('String', SET_BLOCK, 'The output block name (MirrorFilter.java:47): the mirrored tile block when on the right side and it is not synthetic, else unchanged.'),
        'floor': a('String', SET_FLOOR, 'The output floor name (MirrorFilter.java:46): the mirrored tile floor when on the right side, else unchanged.'),
        'overlay': a('String', SET_OVERLAY, 'The output overlay name (MirrorFilter.java:50): the mirrored tile overlay when on the right side, else unchanged.'),
        'packed_data': a('int', SET_PACKED, 'The output packed data (MirrorFilter.java:51): the mirrored tile packed data when on the right side, else unchanged.'),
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
        ('N2670', OWNER, 'source_mirror_filter_apply_state', JAVA_FILE, 'mindustry.maps.filters.MirrorFilter', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MirrorFilter.apply(GenerateInput) state from MirrorFilter.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MirrorFilter.apply(GenerateInput) state from MirrorFilter.java.'))
        all_names.extend(names)

    # The N2670 ledger entry is shared by the five bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2670', {})
    source_symbols.upsert_source_slice(GODOT, 'N2670', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.filters.MirrorFilter'),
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
