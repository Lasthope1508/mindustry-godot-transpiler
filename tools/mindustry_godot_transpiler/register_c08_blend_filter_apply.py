"""Register BlendFilter.apply(GenerateInput) (N2670, bundled).

BlendFilter.apply(GenerateInput) (BlendFilter.java:34-60) is one
of the five bundled methods of N2670 (batch C8-38,
C8-31 SLOT-B2, Tier B, canonical-only):
    public void apply(GenerateInput in){
        if(in.floor == block || block == Blocks.air || in.floor == ignore || (!floor.isFloor() && (in.block == block || in.block == ignore))) return;

        int rad = (int)radius;
        boolean found = false;

        outer:
        for(int x = -rad; x <= rad; x++){
            for(int y = -rad; y <= rad; y++){
                if(x*x + y*y > rad*rad) continue;
                Tile tile = in.tile(in.x + x, in.y + y);

                if(tile.floor() == block || tile.block() == block || tile.overlay() == block){
                    found = true;
                    break outer;
                }
            }
        }

        if(found){
            if(!floor.isFloor()){
                in.block = floor;
            }else{
                in.floor = floor;
            }
        }
    }
on `public class BlendFilter extends GenerateFilter{`
(BlendFilter.java:8).
Frame: the neighborhood is live world state, so the frame
supplies the scanned tiles precomputed as a Dictionary keyed
"x,y" of tile triples (absolute coords, GenerateInput.tile()
clamping already applied -- the N2645 precedent); radius/angle/
block/floor/overlay config values are precomputed, blocks travel
by name String, and floor.isFloor() is a live type test
precomputed as a bool. The labeled `outer:` break has no GDScript
equivalent -- GD uses a found-flag plus a break out of the outer
loop after the inner loop. The radius truncates: Java
`(int)radius` keeps the floor, it does not round.
GD home: SourceGenerateFilterState.gd (EXISTING -- second of the
five N2670 apply() functions, appended at the end of the file in
draft order (Clear, Blend, Median, OreMedian, Mirror), after
source_clear_filter_apply_state) (canonical-only -- BlendFilter
lives in maps/filters/, nothing mirrors into the type JSONs).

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

Bundled-slice note: this script registers ONLY
BlendFilter.apply(GenerateInput). The four sibling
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
JAVA_FILE = 'core/src/mindustry/maps/filters/BlendFilter.java'
GENERATE_FILTER = 'core/src/mindustry/maps/filters/GenerateFilter.java'
PROOF = '/root/C08BlendFilterApplyProof'
OWNER = 'SourceGenerateFilterState.source_blend_filter_apply_state'
TESTS = ['test_c08_blend_filter_apply_registration', 'test_all_c08_blend_filter_apply_input_evidence_is_exact', 'test_blend_filter_apply_state', 'test_reference_graph_and_actual_c08_blend_filter_apply']
# The slice sources the N2670 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/maps/filters/BlendFilter.java',
    'core/src/mindustry/maps/filters/GenerateFilter.java',
]
DECL = '    public void apply(GenerateInput in){'
GUARD = '        if(in.floor == block || block == Blocks.air || in.floor == ignore || (!floor.isFloor() && (in.block == block || in.block == ignore))) return;'
RAD = '        int rad = (int)radius;'
FOUND = '        boolean found = false;'
OUTER = '        outer:'
CIRCLE = '                if(x*x + y*y > rad*rad) continue;'
LOOKUP = '                Tile tile = in.tile(in.x + x, in.y + y);'
MATCH = '                if(tile.floor() == block || tile.block() == block || tile.overlay() == block){'
SET_FOUND = '                    found = true;'
BREAK_OUTER = '                    break outer;'
FOUND_CHECK = '        if(found){'
NOT_FLOOR = '            if(!floor.isFloor()){'
SET_BLOCK = '                in.block = floor;'
SET_FLOOR = '                in.floor = floor;'
EXACT_EXPRS = [
    DECL,
    GUARD,
    RAD,
    FOUND,
    OUTER,
    CIRCLE,
    LOOKUP,
    MATCH,
    SET_FOUND,
    BREAK_OUTER,
    FOUND_CHECK,
    NOT_FLOOR,
    SET_BLOCK,
    SET_FLOOR,
    'public class BlendFilter extends GenerateFilter{',
]
JAVA_METHOD = 'BlendFilter.apply(GenerateInput)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'BlendFilter.apply(GenerateInput) Windows Godot proof -- debt in GOAL.md section 5: the N2670 proof runs headless on Linux here and waits for a Windows Godot run.',
    'BlendFilter.apply(GenerateInput) is CLEAN, verified by the main thread (2026-12-10, HEAD 12e7d60f): java_method 0-hit (whitespace-normalized), the distinctive body literals 0-hit in ledger exact_exprs, the registry has no sibling symbol and the GD symbol is 0-hit. No twin-register needed.',
    'Frame (C8-31 SLOT-B2): the neighborhood is live world state -- the frame supplies the scanned tiles precomputed as a Dictionary keyed "x,y" of tile triples (GenerateInput.tile() clamping already applied, the N2645 precedent); floor.isFloor() is a live type test precomputed as a bool.',
    'Bundled-slice note: this script registers ONLY BlendFilter.apply(GenerateInput). The four sibling apply() methods have their own register scripts and merge into the SAME N2670 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'The labeled `outer:` break has no GDScript equivalent -- GD uses a found-flag plus a break out of the outer loop after the inner loop. The radius truncates: Java `(int)radius` keeps the floor, it does not round (radius 2.9 scans rad 2, not 3). The scan matches a tile when its floor OR block OR overlay equals the configured block.',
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
        'in_block': a('String', 'in.block == block', 'The input block name (BlendFilter.java:35): when the configured floor is not a floor, a neighborhood block match also guards the tile.'),
        'in_floor': a('String', 'in.floor == block', 'The input floor name (BlendFilter.java:35): the guard leg -- when it already is the configured block, or the ignored block, the tile is left unchanged.'),
        'in_overlay': a('String', '        public Block floor, block, overlay;', 'The input overlay name (GenerateFilter.java:151): untouched by BlendFilter, carried through to the output triple.', source=GENERATE_FILTER),
        'block': a('String', 'block == Blocks.air', 'The block name to blend towards (BlendFilter.java:35): when it is air, the tile is left unchanged.'),
        'floor': a('String', 'floor.isFloor()', 'The floor name to blend in (BlendFilter.java:35): when it is a floor it replaces the floor, otherwise it replaces the block.'),
        'ignore': a('String', 'in.floor == ignore', 'The ignored block name (BlendFilter.java:35): when the input floor equals it, the tile is left unchanged.'),
        'floor_is_floor': a('bool', '!floor.isFloor()', 'Whether the configured floor is a floor (BlendFilter.java:35): precomputed by the frame, guards the tile and routes the replacement.'),
        'radius': a('float', RAD, 'The blend radius (BlendFilter.java:37): truncated to int for the scan -- Java (int)radius keeps the floor, it does not round.'),
        'in_x': a('int', LOOKUP, 'The input tile x (BlendFilter.java:44): the scan origin -- neighborhood tiles are looked up at (in.x + x, in.y + y).'),
        'in_y': a('int', LOOKUP, 'The input tile y (BlendFilter.java:44): the scan origin -- neighborhood tiles are looked up at (in.x + x, in.y + y).'),
        'width': a('int', '        public int x, y, width, height;', 'The input width (GenerateFilter.java:148): the frame clamps neighborhood lookups to it, as GenerateInput.tile() does.', source=GENERATE_FILTER),
        'height': a('int', '        public int x, y, width, height;', 'The input height (GenerateFilter.java:148): the frame clamps neighborhood lookups to it, as GenerateInput.tile() does.', source=GENERATE_FILTER),
        'neighborhood': a('Dictionary', LOOKUP, 'The precomputed neighborhood tiles (BlendFilter.java:44): a Dictionary keyed "x,y" of tile triples, with GenerateInput.tile() clamping already applied.'),
    }
    method_outputs = {
        'block': a('String', SET_BLOCK, 'The output block name (BlendFilter.java:56): the configured floor when a neighbor matched and the floor is not a floor, else unchanged.'),
        'floor': a('String', SET_FLOOR, 'The output floor name (BlendFilter.java:58): the configured floor when a neighbor matched and the floor is a floor, else unchanged.'),
        'overlay': a('String', '        public Block floor, block, overlay;', 'The output overlay name (GenerateFilter.java:151): untouched by BlendFilter, carried through from the input.', source=GENERATE_FILTER),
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
        ('N2670', OWNER, 'source_blend_filter_apply_state', JAVA_FILE, 'mindustry.maps.filters.BlendFilter', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed BlendFilter.apply(GenerateInput) state from BlendFilter.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed BlendFilter.apply(GenerateInput) state from BlendFilter.java.'))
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
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.filters.BlendFilter'),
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
