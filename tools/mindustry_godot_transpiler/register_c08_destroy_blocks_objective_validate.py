"""Register MapObjectives.DestroyBlocksObjective.validate() (N2682, bundled).

MapObjectives.DestroyBlocksObjective.validate() (MapObjectives.java:658-660) is one of the five bundled
methods of N2682 (batch C8-41, C8-32 SLOT-B12, Tier B, CANONICAL-ONLY):
public void validate(){
            if(block == null) block = Blocks.router;
on `public static class DestroyBlocksObjective extends MapObjective{`
(MapObjectives.java). Frame (draft C8-32 SLOT-B12): block is the precomputed
block descriptor (nullable -- the live object is never carried into the
frame) and router is the Blocks.router descriptor handed in by the frame.
Java mutates the field in place and returns void; GD returns the validated
block in a single-key envelope. Only null defaults: any non-null descriptor
(including empty string, zero, false) is kept as-is. The empty base
MapObjective.validate() (MapObjectives.java:291) is NOT ported.

NOT a twin-register: java_method `MapObjectives.DestroyBlocksObjective.validate()` is 0-hit in the ledger (both the full
inner-class form and the short DestroyBlocksObjective form) and the distinctive body line
`if(block == null) block = Blocks.router;` is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The
generic decl `public void validate(){` is shared with the base class and
sibling subclasses -- decl-share only, not a twin. The registry has 0
`source_destroy_blocks_objective_validate` symbols before this slice. No twin-register needed.
One slice source for the method itself: core/src/mindustry/game/MapObjectives.java.

Bundled-slice note: this script registers ONLY MapObjectives.DestroyBlocksObjective.validate(). The other
four methods of N2682 (MapObjectives.BuildCountObjective.validate(); MapObjectives.UnitCountObjective.validate(); MapObjectives.TimerObjective.reset(); MapObjectives.DestroyBlockObjective.validate()) have their own register scripts
and merge into the SAME N2682 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: java_source is
game/MapObjectives.java (no /type/), so NO mirror contract is created
in the type JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/MapObjectives.java'
PROOF = '/root/C08DestroyBlocksObjectiveValidateProof'
OWNER = 'SourceMapObjectivesState.source_map_objectives_destroy_blocks_objective_validate_state'
TESTS = ['test_c08_destroy_blocks_objective_validate_registration', 'test_all_c08_destroy_blocks_objective_validate_input_evidence_is_exact', 'test_destroy_blocks_objective_validate_state', 'test_reference_graph_and_actual_c08_destroy_blocks_objective_validate']
SLICE_SOURCES = ['core/src/mindustry/game/MapObjectives.java']
EXACT_EXPRS = ['        public void validate(){', '            if(block == null) block = Blocks.router;', '    public static class DestroyBlocksObjective extends MapObjective{']
JAVA_METHOD = 'MapObjectives.DestroyBlocksObjective.validate()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['MapObjectives.DestroyBlocksObjective.validate() Windows Godot proof -- debt in GOAL.md section 5: the N2682 proof runs headless on Linux here and waits for a Windows Godot run.', 'MapObjectives.DestroyBlocksObjective.validate() is CLEAN, verified at HEAD d4090de3: java_method `MapObjectives.DestroyBlocksObjective.validate()` is 0-hit in the ledger (both the full inner-class form and the short DestroyBlocksObjective form) and the distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The generic decl is shared with the base class and sibling subclasses -- decl-share only, not a twin. The registry has 0 `source_destroy_blocks_objective_validate` symbols before this slice. No twin-register needed.', 'Frame (C8-32 SLOT-B12): block is the precomputed block descriptor (nullable) and router is the Blocks.router descriptor handed in by the frame. Java mutates the field in place and returns void; GD returns the validated block in a single-key envelope. Only null defaults to router; any non-null descriptor is kept.', 'The empty base MapObjective.validate() (MapObjectives.java:291-293) is NOT ported -- it is not a slot. The other four methods of the N2682 bundle (MapObjectives.BuildCountObjective.validate(); MapObjectives.UnitCountObjective.validate(); MapObjectives.TimerObjective.reset(); MapObjectives.DestroyBlockObjective.validate()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY MapObjectives.DestroyBlocksObjective.validate().', 'CANONICAL-ONLY bundle (java_source game/MapObjectives.java, no /type/): no mirror contract is created in the type JSONs for N2682.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'block': a('Variant', '        public @Synthetic Block block = Blocks.router;', 'The block field before validation (MapObjectives.java:626): the precomputed descriptor, or null after reading.'),
        'router': a('Variant', '            if(block == null) block = Blocks.router;', 'The Blocks.router descriptor, handed in by the frame as the null default.'),
    }
    method_outputs = {
        'block': a('Variant', '            if(block == null) block = Blocks.router;', 'The block field after validation: router when it was null, otherwise the descriptor kept as-is.'),
    }
    return method_inputs, method_outputs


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
        ('N2682', OWNER, 'source_destroy_blocks_objective_validate', JAVA_FILE, 'mindustry.game.MapObjectives', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MapObjectives.DestroyBlocksObjective.validate() state from MapObjectives.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MapObjectives.DestroyBlocksObjective.validate() state from MapObjectives.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2682', {})
    source_symbols.upsert_source_slice(GODOT, 'N2682', dict(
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
