"""RiverNoiseFilter.options() (N2643, bundled).

RiverNoiseFilter.options() (core/src/mindustry/maps/filters/RiverNoiseFilter.java) is one of the seven
bundled methods of N2643 (batch C8-33,
C8-29 SLOT-B10, Tier B, the
Filter options x7 bundle bundles into 1 slice
number: same frame style, canonical-only
java_source; N2643 ports OreFilter.options(), OreMedianFilter.options(), RandomItemFilter.options(), RiverNoiseFilter.options(), ScatterFilter.options(), SpawnPathFilter.options(), TerrainFilter.options()):
            public FilterOption[] options(){
                return new FilterOption[]{
                    new SliderOption("scale", () -> scl, f -> scl = f, 1f, 500f),
                    new SliderOption("threshold", () -> threshold, f -> threshold = f, -1f, 1f),
                    new SliderOption("threshold2", () -> threshold2, f -> threshold2 = f, -1f, 1f),
                    new SliderOption("octaves", () -> octaves, f -> octaves = f, 1f, 10f),
                    new SliderOption("falloff", () -> falloff, f -> falloff = f, 0f, 1f),
                    new BlockOption("target", () -> target, b -> target = b, anyOptional),
                    new BlockOption("block", () -> block, b -> block = b, wallsOptional),
                    new BlockOption("floor", () -> floor, b -> floor = b, floorsOptional),
                    new BlockOption("floor2", () -> floor2, b -> floor2 = b, floorsOptional)
                };
            }

Bundled-slice note: this script registers ONLY
the RiverNoiseFilter.options(). The other six methods have
their own register scripts and merge into the
SAME N2643 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N1999 precedent); the merge
is idempotent and order preserving, so the scripts
run in draft order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/filters/RiverNoiseFilter.java'
PROOF = '/root/C08RiverNoiseFilterOptionsProof'
OWNER = 'SourceGenerateFilterState.source_river_noise_filter_options_state'
TESTS = ['test_c08_river_noise_filter_options_registration', 'test_all_c08_river_noise_filter_options_input_evidence_is_exact', 'test_river_noise_filter_options_state', 'test_reference_graph_and_actual_c08_river_noise_filter_options']
# The slice sources the N2643 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/maps/filters/RiverNoiseFilter.java',
]
EXACT_EXPRS = ["public class RiverNoiseFilter extends GenerateFilter{", "    public FilterOption[] options(){", "        return new FilterOption[]{", "            new SliderOption(\"scale\", () -> scl, f -> scl = f, 1f, 500f),", "            new BlockOption(\"floor2\", () -> floor2, b -> floor2 = b, floorsOptional)"]
JAVA_METHOD = 'RiverNoiseFilter.options()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
"RiverNoiseFilter.options() Windows Godot proof -- debt in GOAL.md section 5: the N2643 proof runs headless on Linux here and waits for a Windows Godot run.",
"RiverNoiseFilter.options() is CLEAN, verified by the main thread (2026-12-09), no twin-register needed: java_method `RiverNoiseFilter.options()` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_river_noise_filter_options` symbols before this slice. No GD function computes this yet. The shared decl `public FilterOption[] options(){` is decl-share only (all fourteen B9/B10 filters declare it); the decl+return pair is unique per filter.",
"The other six N2643 methods (OreFilter.options(), OreMedianFilter.options(), RandomItemFilter.options(), RiverNoiseFilter.options(), ScatterFilter.options(), SpawnPathFilter.options(), TerrainFilter.options()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the RiverNoiseFilter.options().",
"Setter lambdas are NOT modeled: the frame carries the current field values precomputed; a SliderOption step defaults to (max - min) / 200 and display defaults to true (FilterOption.java); BlockOption filter predicates travel by name (\"anyOptional\" / \"floorsOptional\" / \"wallsOptional\" / \"wallsOnly\" / \"wallsOresOptional\" / \"oresOnly\" / \"oresFloorsOptional\"). The shared descriptor literal `new SliderOption(\"scale\", () -> scl, f -> scl = f, 1f, 500f),` is also an exact_expr of N2642 (NoiseFilter.options()) -- descriptor-line share only, the decl+return pair is unique per filter.",
"LogicFilter.options() is NOT in this slice -- it is flagged in the C8-28 draft (section 4) and needs its own frame decision; B9.1-B9.7 (BlendFilter, ClearFilter, DistortFilter, EnemySpawnFilter, MedianFilter, MirrorFilter, NoiseFilter) were done in N2642."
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
        'scl': a('Float', "    public float scl = 40, threshold = 0f, threshold2 = 0.1f, octaves = 1, falloff = 0.5f;", "The scl field (RiverNoiseFilter.java:10)."),
        'threshold': a('Float', "    public float scl = 40, threshold = 0f, threshold2 = 0.1f, octaves = 1, falloff = 0.5f;", "The threshold field (RiverNoiseFilter.java:10)."),
        'threshold2': a('Float', "    public float scl = 40, threshold = 0f, threshold2 = 0.1f, octaves = 1, falloff = 0.5f;", "The threshold2 field (RiverNoiseFilter.java:10)."),
        'octaves': a('Float', "    public float scl = 40, threshold = 0f, threshold2 = 0.1f, octaves = 1, falloff = 0.5f;", "The octaves field (RiverNoiseFilter.java:10)."),
        'falloff': a('Float', "    public float scl = 40, threshold = 0f, threshold2 = 0.1f, octaves = 1, falloff = 0.5f;", "The falloff field (RiverNoiseFilter.java:10)."),
        'target_name': a('String', "    public Block floor = Blocks.water, floor2 = Blocks.deepwater, block = Blocks.sandWall, target = Blocks.air;", "The target field name (RiverNoiseFilter.java:11)."),
        'block_name': a('String', "    public Block floor = Blocks.water, floor2 = Blocks.deepwater, block = Blocks.sandWall, target = Blocks.air;", "The block field name (RiverNoiseFilter.java:11)."),
        'floor_name': a('String', "    public Block floor = Blocks.water, floor2 = Blocks.deepwater, block = Blocks.sandWall, target = Blocks.air;", "The floor field name (RiverNoiseFilter.java:11)."),
        'floor2_name': a('String', "    public Block floor = Blocks.water, floor2 = Blocks.deepwater, block = Blocks.sandWall, target = Blocks.air;", "The floor2 field name (RiverNoiseFilter.java:11)."),
    }
    method_outputs = {
        'options': a('Array', "        return new FilterOption[]{", "The descriptor array (RiverNoiseFilter.java:15)."),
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
        ('N2643', OWNER, 'source_river_noise_filter_options', JAVA_FILE, 'mindustry.maps.filters.RiverNoiseFilter', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed RiverNoiseFilter.options() state from core/src/mindustry/maps/filters/RiverNoiseFilter.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed RiverNoiseFilter.options() state from core/src/mindustry/maps/filters/RiverNoiseFilter.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2643', {})
    source_symbols.upsert_source_slice(GODOT, 'N2643', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.filters.RiverNoiseFilter'),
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
