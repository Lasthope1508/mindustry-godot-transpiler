"""UnitType.afterPatch() register (N2687, bundled).

UnitType.afterPatch() is one of the six bundled lifecycle
postInit/afterPatch/engines methods of N2687 (batch C8-42, C8-33
SLOT-B3, Tier B, MIRROR).
Frame (draft C8-33 SLOT-B3): the stats.intialized flag plus the naval/allowLegStep/flying/hovering flags; super.afterPatch() resets stats (GD calls the ported UnlockableContent.afterPatch of this same slice), the requirement memos null, and initPathType() recomputes flowfieldPathType (Pathfinder constants costGround 0, costLegs 1, costNaval 2, costNone 4, costHover 5), pathCost (ControlPathfinder name) and pathCostId (index in costTypes ground/hover/legs/naval).

NOT a twin-register: java_method `UnitType.afterPatch()` is 0-hit in
the ledger and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (main-thread FREE-check plus
body-literal check at HEAD 86534938; only generic
super-call fragments are shared with other methods, and
the decl+body pair decides). One slice source for the
method itself: core/src/mindustry/type/UnitType.java.

Bundled-slice note: this script registers ONLY
UnitType.afterPatch(). The other five methods of N2687 (UnlockableContent.postInit(), UnlockableContent.afterPatch(), UnitType.postInit(), UnitType.beforeParse(), UnitType.afterPatch(), UnitType.setEnginesMirror(UnitEngine...))
have their own register scripts and merge into the SAME
N2687 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in draft order. MIRROR:
java_source is under /type/ for the bundle, so after all
six register scripts run, the merged contract keyed by
the "; "-joined godot_owner is created manually
(upsert_source_api_contract + shard rebuild, slices
shard before contracts shard) -- it does not
auto-generate from this script.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/UnitType.java'
JAVA_CLASS = 'mindustry.type.UnitType'
PROOF = '/root/C08UnitTypeAfterPatchProof'
OWNER = 'SourceUnitTypeState.source_unit_type_after_patch_state'
PREFIX = 'source_unit_type_after_patch'
TESTS = ['test_c08_unit_type_after_patch_registration', 'test_all_c08_unit_type_after_patch_input_evidence_is_exact', 'test_unit_type_after_patch_state', 'test_reference_graph_and_actual_c08_unit_type_after_patch']
SLICE_SOURCES = ['core/src/mindustry/type/UnitType.java']
EXACT_EXPRS = ['    public void afterPatch(){', '        super.afterPatch();', '        totalRequirements = cachedRequirements = firstRequirements = null;', '        flowfieldPathType = -1;', '        pathCost = null;', '        pathCostId = -1;', '        initPathType();', '    void initPathType(){', '            naval ? Pathfinder.costNaval :', '            allowLegStep ? Pathfinder.costLegs :', '            flying ? Pathfinder.costNone :', '            hovering ? Pathfinder.costHover :', '            Pathfinder.costGround;', '            naval ? ControlPathfinder.costNaval :', '            allowLegStep ? ControlPathfinder.costLegs :', '            hovering ? ControlPathfinder.costHover :', '            ControlPathfinder.costGround;', '        pathCostId = ControlPathfinder.costTypes.indexOf(pathCost);', '        if(pathCostId == -1) pathCostId = 0;', 'public class UnitType extends UnlockableContent implements Senseable{']
JAVA_METHOD = 'UnitType.afterPatch()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['UnitType.afterPatch() Windows Godot proof -- debt in GOAL.md section 5: the N2687 proof runs headless on Linux here and waits for a Windows Godot run.', 'UnitType.afterPatch() is CLEAN, verified at HEAD 86534938: java_method `UnitType.afterPatch()` is 0-hit in the ledger, the distinctive decl/body lines are 0-hit in ledger exact_exprs (only generic super-call fragments shared with other methods -- super.postInit(); in N1321 Block.postInit, super.afterPatch(); in N1703/N2184/N2500 -- decl+body pair decides), and the registry has 0 `source_unit_type_after_patch` symbols before this slice. No twin-register needed.', 'Frame (C8-33 SLOT-B3): the stats.intialized flag plus the naval/allowLegStep/flying/hovering flags; super.afterPatch() resets stats (GD calls the ported UnlockableContent.afterPatch of this same slice), the requirement memos null, and initPathType() recomputes flowfieldPathType (Pathfinder constants costGround 0, costLegs 1, costNaval 2, costNone 4, costHover 5), pathCost (ControlPathfinder name) and pathCostId (index in costTypes ground/hover/legs/naval). VOID in Java; GD returns the new state in the Dictionary envelope and never mutates frame inputs.', 'TRAP: the pathCost ternary has NO flying branch -- a flying unit gets costGround pathCost with costNone flowfield; naval beats allowLegStep in both ternaries.', 'The other five methods of the N2687 bundle (UnlockableContent.postInit(), UnlockableContent.afterPatch(), UnitType.postInit(), UnitType.beforeParse(), UnitType.afterPatch(), UnitType.setEnginesMirror(UnitEngine...)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY UnitType.afterPatch().', 'Fifth of the six N2687 bundled methods; GD placement after source_unit_type_post_init_state and before source_unit_type_before_parse_state in the unit type home (Java 1301).', 'MIRROR bundle (java_source under /type/): the merged contract keyed by the "; "-joined godot_owner is created manually after all six register scripts run (upsert_source_api_contract + shard rebuild, slices shard before contracts shard); the individual contracts stay canonical-only.']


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
        'stats_intialized': a('bool', '        super.afterPatch();', 'The stats.intialized flag carried into the super leg.'),
        'naval': a('bool', '            naval ? Pathfinder.costNaval :', 'The naval flag: first branch of both ternaries.'),
        'allow_leg_step': a('bool', '            allowLegStep ? Pathfinder.costLegs :', 'The allowLegStep flag: second branch of both ternaries.'),
        'flying': a('bool', '            flying ? Pathfinder.costNone :', 'The flying flag: flowfield branch only, no pathCost branch.'),
        'hovering': a('bool', '            hovering ? Pathfinder.costHover :', 'The hovering flag: last named branch of both ternaries.'),
    }
    method_outputs = {
        'stats_intialized': a('bool', '        super.afterPatch();', 'Always false after the super stats reset.'),
        'stats': a('Array', '        super.afterPatch();', 'The fresh empty stat entry list from the super leg.'),
        'total_requirements': a('Variant', '        totalRequirements = cachedRequirements = firstRequirements = null;', 'Always null after afterPatch.'),
        'cached_requirements': a('Variant', '        totalRequirements = cachedRequirements = firstRequirements = null;', 'Always null after afterPatch.'),
        'first_requirements': a('Variant', '        totalRequirements = cachedRequirements = firstRequirements = null;', 'Always null after afterPatch.'),
        'flowfield_path_type': a('int', '        flowfieldPathType = -1;', 'The recomputed Pathfinder cost constant.'),
        'path_cost': a('String', '        pathCost = null;', 'The recomputed ControlPathfinder cost name.'),
        'path_cost_id': a('int', '        pathCostId = -1;', 'The index of pathCost in ControlPathfinder.costTypes.'),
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
        ('N2687', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2687', {})
    source_symbols.upsert_source_slice(GODOT, 'N2687', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), JAVA_CLASS),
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
