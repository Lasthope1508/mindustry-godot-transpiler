"""Register MedianFilter.apply(GenerateInput) (N2670, bundled).

MedianFilter.apply(GenerateInput) (MedianFilter.java:36-57) is one
of the five bundled methods of N2670 (batch C8-38,
C8-31 SLOT-B2, Tier B, canonical-only):
    public void apply(GenerateInput in){
        int rad = (int)radius;
        blocks.clear();
        floors.clear();
        for(int x = -rad; x <= rad; x++){
            for(int y = -rad; y <= rad; y++){
                if(Mathf.dst2(x, y) > rad*rad) continue;

                Tile tile = in.tile(in.x + x, in.y + y);
                blocks.add(tile.block().id);
                floors.add(tile.floor().id);
            }
        }

        floors.sort();
        blocks.sort();

        int floor = floors.get(Math.min((int)(floors.size * percentile), floors.size - 1)), block = blocks.get(Math.min((int)(blocks.size * percentile), blocks.size - 1));

        in.floor = content.block(floor);
        if(!content.block(block).synthetic() && !in.block.synthetic()) in.block = content.block(block);
    }
on `public class MedianFilter extends GenerateFilter{`
(MedianFilter.java:8).
Frame: the neighborhood is live world state, so the frame
supplies the scanned tiles precomputed as a Dictionary keyed
"x,y" of {block_id, floor_id} pairs (absolute coords,
GenerateInput.tile() clamping already applied -- the N2645
precedent); blocks travel by id, resolved to names through the
frame-supplied id -> name map, and content.block(id).synthetic()
is a live type test precomputed as an id -> bool map. The
static IntSeqs are cleared per call, so GD uses fresh local
Arrays -- nothing persists between calls. The center tile is
always inside the circle, so both lists are non-empty. The
radius truncates: Java `(int)radius` keeps the floor, it does
not round. The percentile index truncates too: Java
`(int)(size * percentile)` keeps the floor, clamped to
size - 1.
GD home: SourceGenerateFilterState.gd (EXISTING -- third of the
five N2670 apply() functions, appended at the end of the file in
draft order (Clear, Blend, Median, OreMedian, Mirror), after
source_blend_filter_apply_state) (canonical-only --
MedianFilter lives in maps/filters/, nothing mirrors into the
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
build methods, NOT MedianFilter -- not a twin
(the distinctive MedianFilter lines are the
neighborhood scan with Mathf.dst2 and the
blocks/floors IntSeq median accumulation).

Bundled-slice note: this script registers ONLY
MedianFilter.apply(GenerateInput). The four sibling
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
JAVA_FILE = 'core/src/mindustry/maps/filters/MedianFilter.java'
GENERATE_FILTER = 'core/src/mindustry/maps/filters/GenerateFilter.java'
PROOF = '/root/C08MedianFilterApplyProof'
OWNER = 'SourceGenerateFilterState.source_median_filter_apply_state'
TESTS = ['test_c08_median_filter_apply_registration', 'test_all_c08_median_filter_apply_input_evidence_is_exact', 'test_median_filter_apply_state', 'test_reference_graph_and_actual_c08_median_filter_apply']
# The slice sources the N2670 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/maps/filters/MedianFilter.java',
    'core/src/mindustry/maps/filters/GenerateFilter.java',
]
DECL = '    public void apply(GenerateInput in){'
RAD = '        int rad = (int)radius;'
CLEAR_BLOCKS = '        blocks.clear();'
CLEAR_FLOORS = '        floors.clear();'
CIRCLE = '                if(Mathf.dst2(x, y) > rad*rad) continue;'
LOOKUP = '                Tile tile = in.tile(in.x + x, in.y + y);'
ADD_BLOCK = '                blocks.add(tile.block().id);'
ADD_FLOOR = '                floors.add(tile.floor().id);'
SORT_FLOORS = '        floors.sort();'
SORT_BLOCKS = '        blocks.sort();'
PICK = '        int floor = floors.get(Math.min((int)(floors.size * percentile), floors.size - 1)), block = blocks.get(Math.min((int)(blocks.size * percentile), blocks.size - 1));'
SET_FLOOR = '        in.floor = content.block(floor);'
SET_BLOCK = '        if(!content.block(block).synthetic() && !in.block.synthetic()) in.block = content.block(block);'
EXACT_EXPRS = [
    DECL,
    RAD,
    CLEAR_BLOCKS,
    CLEAR_FLOORS,
    CIRCLE,
    LOOKUP,
    ADD_BLOCK,
    ADD_FLOOR,
    SORT_FLOORS,
    SORT_BLOCKS,
    PICK,
    SET_FLOOR,
    SET_BLOCK,
    'public class MedianFilter extends GenerateFilter{',
]
JAVA_METHOD = 'MedianFilter.apply(GenerateInput)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'MedianFilter.apply(GenerateInput) Windows Godot proof -- debt in GOAL.md section 5: the N2670 proof runs headless on Linux here and waits for a Windows Godot run.',
    'MedianFilter.apply(GenerateInput) is CLEAN, verified by the main thread (2026-12-10, HEAD 12e7d60f): java_method 0-hit (whitespace-normalized), the distinctive body literals 0-hit in ledger exact_exprs, the registry has no sibling symbol and the GD symbol is 0-hit. No twin-register needed. The generic `blocks.clear();` literal is shared with N2128-N2130/N2139 (UnitFactory/UnitAssembler build methods, different methods) -- not a twin.',
    'Frame (C8-31 SLOT-B2): the neighborhood is live world state -- the frame supplies the scanned tiles precomputed as a Dictionary keyed "x,y" of {block_id, floor_id} pairs (GenerateInput.tile() clamping already applied, the N2645 precedent); blocks travel by id, resolved through the frame-supplied id -> name map, and synthetic() is precomputed as an id -> bool map.',
    'Bundled-slice note: this script registers ONLY MedianFilter.apply(GenerateInput). The four sibling apply() methods have their own register scripts and merge into the SAME N2670 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'The static IntSeqs are cleared per call, so GD uses fresh local Arrays -- nothing persists between calls. The center tile is always inside the circle, so both lists are non-empty and the percentile index never underflows. The radius and the percentile index both truncate (Java (int) keeps the floor); the overlay is untouched and carried through.',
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
        'in_block': a('String', '!in.block.synthetic()', 'The input block name (MedianFilter.java:56): kept when it is synthetic -- the chosen block is only applied when the input block is not synthetic.'),
        'in_block_synthetic': a('bool', '!in.block.synthetic()', 'Whether the input block is synthetic (MedianFilter.java:56): precomputed by the frame, gates the block replacement alongside the chosen block being synthetic.'),
        'in_overlay': a('String', '        public Block floor, block, overlay;', 'The input overlay name (GenerateFilter.java:151): untouched by MedianFilter, carried through to the output triple.', source=GENERATE_FILTER),
        'radius': a('float', RAD, 'The median radius (MedianFilter.java:37): truncated to int for the scan -- Java (int)radius keeps the floor, it does not round.'),
        'percentile': a('float', PICK, 'The percentile into the sorted id lists (MedianFilter.java:54): the index (int)(size * percentile) truncates, clamped to size - 1.'),
        'in_x': a('int', LOOKUP, 'The input tile x (MedianFilter.java:44): the scan origin -- neighborhood tiles are looked up at (in.x + x, in.y + y).'),
        'in_y': a('int', LOOKUP, 'The input tile y (MedianFilter.java:44): the scan origin -- neighborhood tiles are looked up at (in.x + x, in.y + y).'),
        'width': a('int', '        public int x, y, width, height;', 'The input width (GenerateFilter.java:148): the frame clamps neighborhood lookups to it, as GenerateInput.tile() does.', source=GENERATE_FILTER),
        'height': a('int', '        public int x, y, width, height;', 'The input height (GenerateFilter.java:148): the frame clamps neighborhood lookups to it, as GenerateInput.tile() does.', source=GENERATE_FILTER),
        'neighborhood': a('Dictionary', LOOKUP, 'The precomputed neighborhood tiles (MedianFilter.java:44): a Dictionary keyed "x,y" of {block_id, floor_id} pairs, with GenerateInput.tile() clamping already applied.'),
        'block_name_by_id': a('Dictionary', SET_FLOOR, 'The id -> block name map (MedianFilter.java:55): the frame read it from content -- resolves the chosen block/floor ids to names.'),
        'block_synthetic_by_id': a('Dictionary', SET_BLOCK, 'The id -> synthetic flag map (MedianFilter.java:56): precomputed by the frame from content.block(id).synthetic().'),
    }
    method_outputs = {
        'block': a('String', SET_BLOCK, 'The output block name (MedianFilter.java:56): the median block, applied only when neither the chosen block nor the input block is synthetic, else unchanged.'),
        'floor': a('String', SET_FLOOR, 'The output floor name (MedianFilter.java:55): always the median floor, resolved from its id through the name map.'),
        'overlay': a('String', '        public Block floor, block, overlay;', 'The output overlay name (GenerateFilter.java:151): untouched by MedianFilter, carried through from the input.', source=GENERATE_FILTER),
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
        ('N2670', OWNER, 'source_median_filter_apply_state', JAVA_FILE, 'mindustry.maps.filters.MedianFilter', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MedianFilter.apply(GenerateInput) state from MedianFilter.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MedianFilter.apply(GenerateInput) state from MedianFilter.java.'))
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
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.filters.MedianFilter'),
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
