"""Maps.addDefaultOres(Seq<GenerateFilter>) register (N2719, bundled).

Maps.addDefaultOres(Seq<GenerateFilter>) (core/src/mindustry/maps/Maps.java) is one of the six bundled
methods of N2719 (batch C8-48, C8-35 SLOT-B5, Tier B, CANONICAL-ONLY).
Frame (draft C8-35 SLOT-B5): content.blocks() as block descriptor Dictionaries (name, is_overlay, ore_default, ore_threshold, ore_scale) and the existing filter descriptor list; GD appends one OreFilter descriptor per overlay oreDefault block in content order, carrying the OreFilter.java field defaults (octaves 2, falloff 0.3, tilt 0, target air) with threshold, scl and ore from the block, float fields narrowed to float32. Inputs are not mutated.

NOT a twin-register: java_method `Maps.addDefaultOres(Seq<GenerateFilter>)` is 0-hit in the ledger (exact,
shorthand and raw-type forms checked, overloads distinguished) and every distinctive body line is
0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry
has 0 `source_maps_add_default_ores_state` symbols before this slice. No twin-register needed.
The class line is decl-share, not a body twin. Slice sources
for the method itself: core/src/mindustry/maps/Maps.java; core/src/mindustry/maps/filters/OreFilter.java.

Bundled-slice note: this script registers ONLY Maps.addDefaultOres(Seq<GenerateFilter>). The other
five methods of N2719 (FileTree.addFile(String, Fi); FileTree.get(String, boolean); FileTree.clear(); GenerateFilter.GenerateInput.set(int, int, Block, Block, Block, long); GenerateFilter.GenerateInput.set(Tile)) have their own register scripts
and merge into the SAME N2719 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/Maps.java'
PROOF = '/root/C08MapsAddDefaultOresProof'
OWNER = 'SourceMapsState.source_maps_add_default_ores_state'
TESTS = ['test_c08_maps_add_default_ores_registration', 'test_all_c08_maps_add_default_ores_input_evidence_is_exact', 'test_maps_add_default_ores_state', 'test_reference_graph_and_actual_c08_maps_add_default_ores']
SLICE_SOURCES = ['core/src/mindustry/maps/Maps.java', 'core/src/mindustry/maps/filters/OreFilter.java']
EXACT_EXPRS = ['    public void addDefaultOres(Seq<GenerateFilter> filters){', '        Seq<Block> ores = content.blocks().select(b -> b.isOverlay() && b.asFloor().oreDefault);', '        for(Block block : ores){', '            OreFilter filter = new OreFilter();', '            filter.threshold = block.asFloor().oreThreshold;', '            filter.scl = block.asFloor().oreScale;', '            filter.ore = block;', '            filters.add(filter);', 'public class Maps{', '    public float scl = 23, threshold = 0.81f, octaves = 2f, falloff = 0.3f, tilt = 0f;', '    public Block ore = Blocks.oreCopper, target = Blocks.air;', 'public class OreFilter extends GenerateFilter{']
JAVA_METHOD = 'Maps.addDefaultOres(Seq<GenerateFilter>)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Maps.addDefaultOres(Seq<GenerateFilter>) Windows Godot proof -- debt in GOAL.md section 5: the N2719 proof runs headless on Linux here and waits for a Windows Godot run.', 'Maps.addDefaultOres(Seq<GenerateFilter>) is CLEAN, verified at HEAD 2e374484: java_method `Maps.addDefaultOres(Seq<GenerateFilter>)` is 0-hit in the ledger (exact, shorthand and raw-type forms; overloads distinguished) and every distinctive body line is 0-hit in ledger exact_exprs (generic lines shared with other methods and the class line are decl-share, not twins), so the decl+body pair is clean. No twin-register needed.', 'Frame (draft C8-35 SLOT-B5): content.blocks() as block descriptor Dictionaries (name, is_overlay, ore_default, ore_threshold, ore_scale) and the existing filter descriptor list; GD appends one OreFilter descriptor per overlay oreDefault block in content order, carrying the OreFilter.java field defaults (octaves 2, falloff 0.3, tilt 0, target air) with threshold, scl and ore from the block, float fields narrowed to float32. Inputs are not mutated.', 'The other five methods of the N2719 bundle (FileTree.addFile(String, Fi); FileTree.get(String, boolean); FileTree.clear(); GenerateFilter.GenerateInput.set(int, int, Block, Block, Block, long); GenerateFilter.GenerateInput.set(Tile)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Maps.addDefaultOres(Seq<GenerateFilter>).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2719.']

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
        'blocks': a('Array', '        Seq<Block> ores = content.blocks().select(b -> b.isOverlay() && b.asFloor().oreDefault);', 'content.blocks() as block descriptor Dictionaries with name, is_overlay, ore_default, ore_threshold and ore_scale.'),
        'filters': a('Array', '    public void addDefaultOres(Seq<GenerateFilter> filters){', 'The existing GenerateFilter descriptor list the OreFilters are appended to.'),
    }
    method_outputs = {
        'filters': a('Array', '            filters.add(filter);', 'The filter descriptor list copy with one OreFilter descriptor per default ore appended.'),
    }
    return method_inputs, method_outputs


def verify():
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
        ('N2719', OWNER, 'source_maps_add_default_ores', JAVA_FILE, 'mindustry.maps.Maps', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Maps.addDefaultOres(Seq<GenerateFilter>) state from Maps.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Maps.addDefaultOres(Seq<GenerateFilter>) state from Maps.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2719', {})
    source_symbols.upsert_source_slice(GODOT, 'N2719', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.Maps'),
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
