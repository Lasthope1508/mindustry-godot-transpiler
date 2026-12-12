"""PayloadSeq.removeAll(Boolf<UnlockableContent>) register (N2724, bundled).

PayloadSeq.removeAll(Boolf<UnlockableContent>) is one of the six bundled type/content seq + Planet rules/sector methods of N2724 (batch C8-49, C8-35 SLOT-B10, Tier B, MIRROR).
Frame (draft C8-35 SLOT-B10): payload entries in iterator order (content + amount Dictionaries, ObjectMap hash order frame-supplied), the total and the pred.get result per entry precomputed parallel to the entries; GD removes every entry whose pred result is true and subtracts its amount from the total. The live Boolf is never in the frame and GD does not delegate into any mutator-twin function.

NOT a twin-register: java_method `PayloadSeq.removeAll(Boolf<UnlockableContent>)` is 0-hit in
the ledger and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (FREE-check at HEAD 34b9eacc). One slice source
for the method itself: core/src/mindustry/type/PayloadSeq.java.

Bundled-slice note: this script registers ONLY
PayloadSeq.removeAll(Boolf<UnlockableContent>). The other five methods of N2724 (ItemSeq.each(ItemConsumer), ItemSeq.add(ItemModule), Planet.applyRules(Rules, boolean), Planet.getSector(Ray, float), ErekirTechTree.rebalanceBullet(BulletType))
have their own register scripts and merge into the SAME
N2724 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in draft order. MIRROR: the bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the "; "-joined godot_owner of ALL bundle owners (including the content/ owner) is created manually (upsert_source_api_contract + shard rebuild, slices shard before contracts shard) -- it does not auto-generate from this script.

PayloadSeq.removeAll CONDITIONAL CONFIRMATION (main thread, N2724): the mutator-twin family N2130/N2131 owns add/remove/clear evidence only; FREE-check at HEAD 34b9eacc verified the removeAll body lines (iterator decl, pred.get branch, total -= e.value) are 0-hit in ledger exact_exprs including N2130/N2131, and GD implements the iterator removal directly without delegating into any twin function -- so removeAll is taken in this slice.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/PayloadSeq.java'
JAVA_CLASS = 'mindustry.type.PayloadSeq'
PROOF = '/root/C08PayloadSeqRemoveAllProof'
OWNER = 'SourceContentRegistryRuntimeState.source_payload_seq_remove_all_state'
PREFIX = 'source_payload_seq_remove_all'
TESTS = ['test_c08_payload_seq_remove_all_registration', 'test_all_c08_payload_seq_remove_all_input_evidence_is_exact', 'test_payload_seq_remove_all_state', 'test_reference_graph_and_actual_c08_payload_seq_remove_all']
SLICE_SOURCES = ['core/src/mindustry/type/PayloadSeq.java']
EXACT_EXPRS = ['    public PayloadSeq removeAll(Boolf<UnlockableContent> pred){', '        Entries<UnlockableContent> iter = payloads.iterator();', '        while(iter.hasNext()){', '            Entry<UnlockableContent> e = iter.next();', '            if(pred.get(e.key)){', '                iter.remove();', '                total -= e.value;', '        return this;']
JAVA_METHOD = 'PayloadSeq.removeAll(Boolf<UnlockableContent>)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['PayloadSeq.removeAll(Boolf<UnlockableContent>) Windows Godot proof -- debt in GOAL.md section 5: the N2724 proof runs headless on Linux here and waits for a Windows Godot run.', 'PayloadSeq.removeAll(Boolf<UnlockableContent>) is CLEAN, verified at HEAD 34b9eacc: java_method `PayloadSeq.removeAll(Boolf<UnlockableContent>)` is 0-hit in the ledger (exact, shorthand and raw-type forms), the distinctive decl/body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_payload_seq_remove_all` symbols before this slice. No twin-register needed.', 'PayloadSeq.removeAll CONDITIONAL CONFIRMATION (main thread, N2724): the mutator-twin family N2130/N2131 owns add/remove/clear evidence only; FREE-check at HEAD 34b9eacc verified the removeAll body lines (iterator decl, pred.get branch, total -= e.value) are 0-hit in ledger exact_exprs including N2130/N2131, and GD implements the iterator removal directly without delegating into any twin function -- so removeAll is taken in this slice.', 'Frame (C8-35 SLOT-B10): payload entries in iterator order (content + amount Dictionaries, ObjectMap hash order frame-supplied), the total and the pred.get result per entry precomputed parallel to the entries; GD removes every entry whose pred result is true and subtracts its amount from the total. The live Boolf is never in the frame and GD does not delegate into any mutator-twin function. GD returns the result in the Dictionary envelope and never mutates frame inputs.', 'TRAP (total only drops by removed amounts): surviving amounts never touch the total, and an inconsistent frame total can go negative -- nothing is recomputed from the survivors.', 'TRAP (iterator order): survivors and removed keep frame order; the Java ObjectMap hash order is supplied by the frame, not sorted.', 'The other five methods of the N2724 bundle (ItemSeq.each(ItemConsumer), ItemSeq.add(ItemModule), Planet.applyRules(Rules, boolean), Planet.getSector(Ray, float), ErekirTechTree.rebalanceBullet(BulletType)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY PayloadSeq.removeAll(Boolf<UnlockableContent>).', 'MIRROR: the bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the "; "-joined godot_owner of ALL bundle owners (including the content/ ErekirTechTree owner) is created manually (upsert_source_api_contract + shard rebuild, slices shard before contracts shard) -- it does not auto-generate from this script.']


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
        'entries': a('Array', '        Entries<UnlockableContent> iter = payloads.iterator();', 'Payload entries in iterator order as content + amount Dictionaries; ObjectMap hash order is frame-supplied, never modeled.'),
        'total': a('int', '                total -= e.value;', 'The running total the removed amounts are subtracted from.'),
        'pred_results': a('Array', '            if(pred.get(e.key)){', 'The pred.get(e.key) result per entry, precomputed parallel to entries; the live Boolf is never in the frame.'),
    }
    method_outputs = {
        'entries': a('Array', '                iter.remove();', 'The surviving entries in iterator order.'),
        'total': a('int', '                total -= e.value;', 'The total minus every removed amount, int32-wrapped.'),
        'removed': a('Array', '                iter.remove();', 'The removed content names in iterator order.'),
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
        ('N2724', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2724', {})
    source_symbols.upsert_source_slice(GODOT, 'N2724', dict(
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
