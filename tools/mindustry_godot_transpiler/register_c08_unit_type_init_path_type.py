"""UnitType.initPathType() register (N2871, bundled).

UnitType.initPathType() is one of the six methods of N2871 (research C8-42 SLOT-B4, Tier B, MIRROR): PayloadSeq.add(UnlockableContent,int); UnitType.getDependencies(Cons<UnlockableContent>); UnitType.initPathType(); Planet.getRotation(); StatusEffect.affinity(StatusEffect,TransitionHandler); StatusEffect.applyTransition(Unit,StatusEffect,StatusEntry,float).
Frame/twin-register approved by Lasthope 2026-12-21. twin-register approved by Lasthope 2026-12-21: decl + both ternary legs + pathCostId lines are exact_exprs of original owner N2687 and are NOT re-claimed in N2871; only the unowned guard/assignment lines are claimed.
FREE-check at HEAD 1abbb04a: java_method exact 0-hit for all six B4 methods (prefix hits are other overloads/types), body literals free except twin-owned lines (N2131 PayloadSeq.add amount, N1316 getDependencies decl/cons.get(stack.item), N2687 initPathType ternary/pathCostId lines, N2850 content.blocks loop), registry stems and GD symbols 0-hit, planned files absent, N2871 free, ledger 2334 / registry 23059 / mirror contracts 124 before slice.
Bundled-slice note: six register scripts merge into the SAME N2871 ledger entry (combined fields joined with '; '); merge idempotent and order preserving. PayloadSeq.add amount has empty EXACT_EXPRS, so a method with non-empty exact exprs registers first and combined fields are reordered to draft order afterwards.
MIRROR bundle: bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.
GD home SourceUnitTypeState, Java order within the home file.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/UnitType.java'
PROOF = '/root/C08UnitTypeInitPathTypeProof'
OWNER = 'SourceUnitTypeState.source_unit_type_init_path_type_state'
PREFIX = 'source_unit_type_init_path_type_state'
TESTS = ['test_c08_unit_type_init_path_type_registration', 'test_all_c08_unit_type_init_path_type_input_evidence_is_exact', 'test_unit_type_init_path_type_state', 'test_reference_graph_and_actual_c08_unit_type_init_path_type']
SLICE_SOURCES = ['core/src/mindustry/type/UnitType.java']
EXACT_EXPRS = ['        if(flowfieldPathType == -1){', '            flowfieldPathType =', '        if(pathCost == null){', '            pathCost =']
JAVA_METHOD = 'UnitType.initPathType()'
JAVA_CLASS = 'mindustry.type.UnitType'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['UnitType.initPathType() Windows Godot proof -- debt in GOAL.md section 5: the N2871 proof runs headless on Linux here and waits for a Windows Godot run.', 'twin-register approved by Lasthope 2026-12-21: decl + both ternary legs + pathCostId lines are exact_exprs of original owner N2687 and are NOT re-claimed in N2871; only the unowned guard/assignment lines are claimed.', 'Frame/twin-register approved by Lasthope 2026-12-21 (research C8-42 SLOT-B4, Tier B, MIRROR bundle: java_source contains /type/).', 'Bundled-slice note: the six N2871 methods (PayloadSeq.add(UnlockableContent,int); UnitType.getDependencies(Cons<UnlockableContent>); UnitType.initPathType(); Planet.getRotation(); StatusEffect.affinity(StatusEffect,TransitionHandler); StatusEffect.applyTransition(Unit,StatusEffect,StatusEntry,float)) have their own register scripts merging into the SAME N2871 ledger entry; merge idempotent and order preserving.', "MIRROR bundle: after all six register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'Descriptor frame: flowfield recomputes only when -1, pathCost only when null (no flying branch in the pathCost ternary, naval beats allowLegStep in both), pathCostId is indexOf in costTypes with -1 clamped to 0.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'flowfield_path_type': a('int', '        if(flowfieldPathType == -1){', 'Current flowfield type; -1 triggers recompute.'),
        'path_cost': a('Variant', '        if(pathCost == null){', 'Current path cost name; null triggers recompute.'),
        'naval': a('bool', '            naval ? Pathfinder.costNaval :', 'Naval flag, first in both ternaries.'),
        'allow_leg_step': a('bool', '            allowLegStep ? Pathfinder.costLegs :', 'Leg-step flag, second in both ternaries.'),
        'flying': a('bool', '            flying ? Pathfinder.costNone :', 'Flying flag, flowfield ternary only.'),
        'hovering': a('bool', '            hovering ? Pathfinder.costHover :', 'Hovering flag.'),
        'cost_types': a('Array', '        pathCostId = ControlPathfinder.costTypes.indexOf(pathCost);', 'ControlPathfinder costTypes order for indexOf.'),
    }
    method_outputs = {
        'flowfield_path_type': a('int', '            flowfieldPathType =', 'Flowfield type after the guarded recompute.'),
        'path_cost': a('Variant', '            pathCost =', 'Path cost after the guarded recompute.'),
        'path_cost_id': a('int', '        if(pathCostId == -1) pathCostId = 0;', 'Index in costTypes, -1 clamped to 0.'),
        'flowfield_evaluated': a('bool', '        if(flowfieldPathType == -1){', 'Whether the flowfield ternary ran.'),
        'path_cost_evaluated': a('bool', '        if(pathCost == null){', 'Whether the pathCost ternary ran.'),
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
        ('N2871', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2871', {})
    source_symbols.upsert_source_slice(GODOT, 'N2871', dict(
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
