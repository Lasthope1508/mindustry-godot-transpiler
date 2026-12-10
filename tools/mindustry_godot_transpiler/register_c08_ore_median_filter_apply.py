"""Register OreMedianFilter.apply(GenerateInput) (N2670, bundled).

OreMedianFilter.apply(GenerateInput) (OreMedianFilter.java:36-67)
is one of the five bundled methods of N2670 (batch C8-38,
C8-31 SLOT-B2, Tier B, canonical-only):
    public void apply(GenerateInput in){
        if(in.overlay == Blocks.spawn) return;

        int cx = (in.x / 2) * 2;
        int cy = (in.y / 2) * 2;
        if(in.overlay != Blocks.air){
            if(!(in.tile(cx + 1, cy).overlay() == in.overlay && in.tile(cx, cy).overlay() == in.overlay && in.tile(cx + 1, cy + 1).overlay() == in.overlay && in.tile(cx, cy + 1).overlay() == in.overlay &&
            !in.tile(cx + 1, cy).block().isStatic() && !in.tile(cx, cy).block().isStatic() && !in.tile(cx + 1, cy + 1).block().isStatic() && !in.tile(cx, cy + 1).block().isStatic())){
                in.overlay = Blocks.air;
            }
        }

        int rad = (int)radius;

        blocks.clear();
        for(int x = -rad; x <= rad; x++){
            for(int y = -rad; y <= rad; y++){
                if(Mathf.dst2(x, y) > rad*rad) continue;

                Tile tile = in.tile(in.x + x, in.y + y);
                if(tile.overlay() != Blocks.spawn)
                blocks.add(tile.overlay().id);
            }
        }

        blocks.sort();

        int index = Math.min((int)(blocks.size * percentile), blocks.size - 1);
        int overlay = blocks.get(index);

        in.overlay = Vars.content.block(overlay);
    }
on `public class OreMedianFilter extends GenerateFilter{`
(OreMedianFilter.java:8).
Frame: the neighborhood is live world state, so the frame
supplies the scanned tiles precomputed as a Dictionary keyed
"x,y" of {overlay_id, block_id} pairs (absolute coords,
GenerateInput.tile() clamping already applied -- the N2645
precedent); overlays travel by id, resolved to names through
the frame-supplied id -> name map, and block().isStatic() is
a live type test precomputed as an id -> bool map. The static
IntSeq is cleared per call, so GD uses a fresh local Array --
nothing persists between calls. The center tile is always
inside the circle and its overlay is never spawn (the early
return), so the scan list is non-empty. The radius truncates:
Java `(int)radius` keeps the floor, it does not round. The
percentile index truncates too: Java `(int)(size *
percentile)` keeps the floor, clamped to size - 1.
GD home: SourceGenerateFilterState.gd (EXISTING -- fourth of
the five N2670 apply() functions, appended at the end of the
file in draft order (Clear, Blend, Median, OreMedian, Mirror),
after source_median_filter_apply_state) (canonical-only --
OreMedianFilter lives in maps/filters/, nothing mirrors into
the type JSONs).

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
build methods, NOT OreMedianFilter -- not a twin.

Bundled-slice note: this script registers ONLY
OreMedianFilter.apply(GenerateInput). The four
sibling apply() methods have their own register
scripts and merge into the SAME N2670 ledger entry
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
JAVA_FILE = 'core/src/mindustry/maps/filters/OreMedianFilter.java'
GENERATE_FILTER = 'core/src/mindustry/maps/filters/GenerateFilter.java'
PROOF = '/root/C08OreMedianFilterApplyProof'
OWNER = 'SourceGenerateFilterState.source_ore_median_filter_apply_state'
TESTS = ['test_c08_ore_median_filter_apply_registration', 'test_all_c08_ore_median_filter_apply_input_evidence_is_exact', 'test_ore_median_filter_apply_state', 'test_reference_graph_and_actual_c08_ore_median_filter_apply']
# The slice sources the N2670 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/maps/filters/OreMedianFilter.java',
    'core/src/mindustry/maps/filters/GenerateFilter.java',
]
DECL = '    public void apply(GenerateInput in){'
SPAWN_GUARD = '        if(in.overlay == Blocks.spawn) return;'
CX = '        int cx = (in.x / 2) * 2;'
CY = '        int cy = (in.y / 2) * 2;'
NON_AIR = '        if(in.overlay != Blocks.air){'
TWO_BY_TWO = '            if(!(in.tile(cx + 1, cy).overlay() == in.overlay && in.tile(cx, cy).overlay() == in.overlay && in.tile(cx + 1, cy + 1).overlay() == in.overlay && in.tile(cx, cy + 1).overlay() == in.overlay &&'
STATIC_CHECK = '            !in.tile(cx + 1, cy).block().isStatic() && !in.tile(cx, cy).block().isStatic() && !in.tile(cx + 1, cy + 1).block().isStatic() && !in.tile(cx, cy + 1).block().isStatic())){'
RESET = '                in.overlay = Blocks.air;'
RAD = '        int rad = (int)radius;'
CLEAR = '        blocks.clear();'
CIRCLE = '                if(Mathf.dst2(x, y) > rad*rad) continue;'
LOOKUP = '                Tile tile = in.tile(in.x + x, in.y + y);'
EXCLUDE_SPAWN = '                if(tile.overlay() != Blocks.spawn)'
ADD = '                blocks.add(tile.overlay().id);'
SORT = '        blocks.sort();'
INDEX = '        int index = Math.min((int)(blocks.size * percentile), blocks.size - 1);'
GET = '        int overlay = blocks.get(index);'
SET_OVERLAY = '        in.overlay = Vars.content.block(overlay);'
EXACT_EXPRS = [
    DECL,
    SPAWN_GUARD,
    CX,
    CY,
    NON_AIR,
    TWO_BY_TWO,
    STATIC_CHECK,
    RESET,
    RAD,
    CLEAR,
    CIRCLE,
    LOOKUP,
    EXCLUDE_SPAWN,
    ADD,
    SORT,
    INDEX,
    GET,
    SET_OVERLAY,
    'public class OreMedianFilter extends GenerateFilter{',
]
JAVA_METHOD = 'OreMedianFilter.apply(GenerateInput)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'OreMedianFilter.apply(GenerateInput) Windows Godot proof -- debt in GOAL.md section 5: the N2670 proof runs headless on Linux here and waits for a Windows Godot run.',
    'OreMedianFilter.apply(GenerateInput) is CLEAN, verified by the main thread (2026-12-10, HEAD 12e7d60f): java_method 0-hit (whitespace-normalized), the distinctive body literals 0-hit in ledger exact_exprs, the registry has no sibling symbol and the GD symbol is 0-hit. No twin-register needed. The generic `blocks.clear();` literal is shared with N2128-N2130/N2139 (UnitFactory/UnitAssembler build methods, different methods) -- not a twin.',
    'Frame (C8-31 SLOT-B2): the neighborhood is live world state -- the frame supplies the scanned tiles precomputed as a Dictionary keyed "x,y" of {overlay_id, block_id} pairs (GenerateInput.tile() clamping already applied, the N2645 precedent); overlays travel by id, resolved through the frame-supplied id -> name map, and isStatic() is precomputed as an id -> bool map.',
    'Bundled-slice note: this script registers ONLY OreMedianFilter.apply(GenerateInput). The four sibling apply() methods have their own register scripts and merge into the SAME N2670 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'The 2x2 reset is unobservable through the returned triple: the reset only changes in.overlay, and the median assignment afterwards always overwrites it -- GD still implements the reset faithfully (the proof pins the final triple, which equals the median in both the match and the mismatch case). The static IntSeq is cleared per call, so GD uses a fresh local Array. The radius and the percentile index both truncate (Java (int) keeps the floor).',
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
        'in_block': a('String', '        public Block floor, block, overlay;', 'The input block name (GenerateFilter.java:151): untouched by OreMedianFilter, carried through to the output triple.', source=GENERATE_FILTER),
        'in_floor': a('String', '        public Block floor, block, overlay;', 'The input floor name (GenerateFilter.java:151): untouched by OreMedianFilter, carried through to the output triple.', source=GENERATE_FILTER),
        'in_overlay_id': a('int', SPAWN_GUARD, 'The input overlay id (OreMedianFilter.java:37): spawn returns early; air skips the 2x2 check; otherwise it is the 2x2 match target.'),
        'in_x': a('int', CX, 'The input tile x (OreMedianFilter.java:39): halved-and-doubled to the 2x2 origin cx, and the scan origin.'),
        'in_y': a('int', CY, 'The input tile y (OreMedianFilter.java:40): halved-and-doubled to the 2x2 origin cy, and the scan origin.'),
        'width': a('int', '        public int x, y, width, height;', 'The input width (GenerateFilter.java:148): the frame clamps neighborhood lookups to it, as GenerateInput.tile() does.', source=GENERATE_FILTER),
        'height': a('int', '        public int x, y, width, height;', 'The input height (GenerateFilter.java:148): the frame clamps neighborhood lookups to it, as GenerateInput.tile() does.', source=GENERATE_FILTER),
        'radius': a('float', RAD, 'The median radius (OreMedianFilter.java:49): truncated to int for the scan -- Java (int)radius keeps the floor, it does not round.'),
        'percentile': a('float', INDEX, 'The percentile into the sorted overlay ids (OreMedianFilter.java:64): the index (int)(size * percentile) truncates, clamped to size - 1.'),
        'air_id': a('int', RESET, 'The air block id (OreMedianFilter.java:46): the 2x2 reset value when the four tiles do not all match and are non-static.'),
        'spawn_id': a('int', SPAWN_GUARD, 'The spawn block id (OreMedianFilter.java:37): the early-return guard, and the scan exclusion.'),
        'neighborhood': a('Dictionary', LOOKUP, 'The precomputed neighborhood tiles (OreMedianFilter.java:58): a Dictionary keyed "x,y" of {overlay_id, block_id} pairs, with GenerateInput.tile() clamping already applied.'),
        'block_name_by_id': a('Dictionary', SET_OVERLAY, 'The id -> block name map (OreMedianFilter.java:67): the frame read it from Vars.content -- resolves the chosen overlay id to a name.'),
        'block_static_by_id': a('Dictionary', '!in.tile(cx + 1, cy).block().isStatic()', 'The id -> static flag map (OreMedianFilter.java:44): precomputed by the frame from block().isStatic() -- gates the 2x2 reset.'),
    }
    method_outputs = {
        'block': a('String', '        public Block floor, block, overlay;', 'The output block name (GenerateFilter.java:151): untouched by OreMedianFilter, carried through from the input.', source=GENERATE_FILTER),
        'floor': a('String', '        public Block floor, block, overlay;', 'The output floor name (GenerateFilter.java:151): untouched by OreMedianFilter, carried through from the input.', source=GENERATE_FILTER),
        'overlay': a('String', SET_OVERLAY, 'The output overlay name (OreMedianFilter.java:67): the median scanned overlay id, resolved through the name map -- the 2x2 reset is always overwritten by it.'),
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
        ('N2670', OWNER, 'source_ore_median_filter_apply_state', JAVA_FILE, 'mindustry.maps.filters.OreMedianFilter', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed OreMedianFilter.apply(GenerateInput) state from OreMedianFilter.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed OreMedianFilter.apply(GenerateInput) state from OreMedianFilter.java.'))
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
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.filters.OreMedianFilter'),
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
