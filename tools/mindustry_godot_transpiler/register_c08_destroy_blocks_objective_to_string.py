"""MapObjectives.DestroyBlocksObjective.toString() (N2636, bundled).

MapObjectives.DestroyBlocksObjective.toString() (core/src/mindustry/game/MapObjectives.java) is one of the fifteen
bundled methods of N2636 (batch C8-32,
C8-29 SLOT-A18, Tier A, draft section 1 -- the
MapObjective base + toString bundle bundles into 1 slice
number: same frame style, canonical-only
java_source; N2636 ports MapObjectives.MapObjective.isCompleted(), MapObjectives.MapObjective.qualified(), MapObjectives.MapObjective.text(), MapObjectives.MapObjective.details(), MapObjectives.MapObjective.typeName(), MapObjectives.ResearchObjective.toString(), MapObjectives.ProduceObjective.toString(), MapObjectives.ItemObjective.toString(), MapObjectives.CoreItemObjective.toString(), MapObjectives.BuildCountObjective.toString(), MapObjectives.UnitCountObjective.toString(), MapObjectives.DestroyUnitsObjective.toString(), MapObjectives.TimerObjective.toString(), MapObjectives.DestroyBlockObjective.toString(), MapObjectives.DestroyBlocksObjective.toString()):
        public String toString(){
            return "destroyBlocks: " + block + ":" + team + " " + Arrays.toString(positions);

Bundled-slice note: this script registers ONLY
the MapObjectives.DestroyBlocksObjective.toString(). The other fourteen methods have
their own register scripts and merge into the
SAME N2636 ledger entry (combined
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
JAVA_FILE = 'core/src/mindustry/game/MapObjectives.java'
PROOF = '/root/C08DestroyBlocksObjectiveToStringProof'
OWNER = 'SourceMapObjectivesState.source_map_objectives_destroy_blocks_objective_to_string_state'
TESTS = ['test_c08_destroy_blocks_objective_to_string_registration', 'test_all_c08_destroy_blocks_objective_to_string_input_evidence_is_exact', 'test_destroy_blocks_objective_to_string_state', 'test_reference_graph_and_actual_c08_destroy_blocks_objective_to_string']
# The slice sources the N2636 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/game/MapObjectives.java',
]
EXACT_EXPRS = ['        public String toString(){', '            return "destroyBlocks: " + block + ":" + team + " " + Arrays.toString(positions);', '    public static class DestroyBlocksObjective extends MapObjective{']
JAVA_METHOD = 'MapObjectives.DestroyBlocksObjective.toString()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['MapObjectives.DestroyBlocksObjective.toString() Windows Godot proof -- debt in GOAL.md section 5: the N2636 proof runs headless on Linux here and waits for a Windows Godot run.', 'MapObjectives.DestroyBlocksObjective.toString() is CLEAN, verified by the main thread (2026-12-09), no twin-register needed: java_method `MapObjectives.DestroyBlocksObjective.toString()` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_map_objectives_destroy_blocks_objective_to_string_state` symbols before this slice. No GD function computes this yet.', 'The other fourteen N2636 methods (MapObjectives.MapObjective.isCompleted(), MapObjectives.MapObjective.qualified(), MapObjectives.MapObjective.text(), MapObjectives.MapObjective.details(), MapObjectives.MapObjective.typeName(), MapObjectives.ResearchObjective.toString(), MapObjectives.ProduceObjective.toString(), MapObjectives.ItemObjective.toString(), MapObjectives.CoreItemObjective.toString(), MapObjectives.BuildCountObjective.toString(), MapObjectives.UnitCountObjective.toString(), MapObjectives.DestroyUnitsObjective.toString(), MapObjectives.TimerObjective.toString(), MapObjectives.DestroyBlockObjective.toString()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the MapObjectives.DestroyBlocksObjective.toString().', 'Java Arrays.toString(positions) is "[(x1, y1), (x2, y2)]"; the frame hands the precomputed string.', 'GD never formats the positions array itself; the frame hands the Java Arrays.toString result verbatim.']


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
        'block_name': a('String', 'block', 'The block to destroy (MapObjectives.java:626).'),
        'team_name': a('String', 'team', 'The owning team (MapObjectives.java:625).'),
        'positions_text': a('String', 'Arrays.toString(positions)', 'The positions as a Java Arrays.toString string (MapObjectives.java:624).'),
    }
    method_outputs = {
        'to_string': a('String', '            return "destroyBlocks: " + block + ":" + team + " " + Arrays.toString(positions);', 'The destroy-blocks objective as "destroyBlocks: <block>:<team> [(x, y), ...]" (MapObjectives.java:663-665).'),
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
        ('N2636', OWNER, 'source_destroy_blocks_objective_to_string', JAVA_FILE, 'mindustry.game.MapObjectives', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MapObjectives.DestroyBlocksObjective.toString() state from core/src/mindustry/game/MapObjectives.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MapObjectives.DestroyBlocksObjective.toString() state from core/src/mindustry/game/MapObjectives.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2636', {})
    source_symbols.upsert_source_slice(GODOT, 'N2636', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.MapObjectives'),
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
