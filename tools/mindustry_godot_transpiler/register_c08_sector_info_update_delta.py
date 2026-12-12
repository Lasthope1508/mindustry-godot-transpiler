"""SectorInfo.updateDelta(Item, ObjectMap<Item, ExportStat>, int[]) register (N2726, bundled).

SectorInfo.updateDelta(Item, ObjectMap<Item, ExportStat>, int[]) (core/src/mindustry/game/SectorInfo.java) is one of the four bundled
methods of N2726 (batch C8-50, C8-35 SLOT-B12, Tier B, CANONICAL-ONLY).
Frame (draft C8-35 SLOT-B12): ExportStat descriptors as N2716 plus the deltas array; GD get-or-new appends a fresh stat, fills the WindowedMean(60) when unloaded (added=window, last untouched), adds deltas[item_id] as float32 sample (negative allowed, no max clamp unlike updateStats) and sets mean=rawMean; counter is NOT reset. Out-of-bounds delta yields throws with the fill/append mutation kept.

NOT a twin-register: java_method `SectorInfo.updateDelta(Item, ObjectMap<Item, ExportStat>, int[])` is 0-hit in the ledger and every distinctive body line is 0-hit as a full exact_expr line, so the decl+body pair is clean. The registry has 0 `source_sector_info_update_delta` symbols before this slice. No twin-register needed.
The class line is decl-share, not a body twin. One slice source
for the method itself: core/src/mindustry/game/SectorInfo.java.

Bundled-slice note: this script registers ONLY SectorInfo.updateDelta(Item, ObjectMap<Item, ExportStat>, int[]). The other
three methods of N2726 (SectorInfo.refreshImportRates(Planet); SectorInfo.write(); SectorInfo.eachImport(Planet, Cons<Sector>)) have their own register scripts
and merge into the SAME N2726 ledger entry (combined java_method /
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
JAVA_FILE = 'core/src/mindustry/game/SectorInfo.java'
PROOF = '/root/C08SectorInfoUpdateDeltaProof'
OWNER = 'SourceSectorInfoState.source_sector_info_update_delta_state'
TESTS = ['test_c08_sector_info_update_delta_registration', 'test_all_c08_sector_info_update_delta_input_evidence_is_exact', 'test_sector_info_update_delta_state', 'test_reference_graph_and_actual_c08_sector_info_update_delta']
SLICE_SOURCES = ['core/src/mindustry/game/SectorInfo.java']
EXACT_EXPRS = ['    void updateDelta(Item item, ObjectMap<Item, ExportStat> map, int[] deltas){', '        ExportStat stat = map.get(item, ExportStat::new);', '        if(!stat.loaded){', '            stat.means.fill(stat.mean);', '            stat.loaded = true;', '        stat.means.add(deltas[item.id]);', '        stat.mean = stat.means.rawMean();', 'public class SectorInfo{']
JAVA_METHOD = 'SectorInfo.updateDelta(Item, ObjectMap<Item, ExportStat>, int[])'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['SectorInfo.updateDelta(Item, ObjectMap<Item, ExportStat>, int[]) Windows Godot proof -- debt in GOAL.md section 5: the N2726 proof runs headless on Linux here and waits for a Windows Godot run.', 'SectorInfo.updateDelta(Item, ObjectMap<Item, ExportStat>, int[]) is CLEAN, verified at HEAD a2e1d403: java_method `SectorInfo.updateDelta(Item, ObjectMap<Item, ExportStat>, int[])` is 0-hit in the ledger (exact, shorthand and raw-type forms; bare write() hits belong to other classes) and every distinctive body line is 0-hit as a full exact_expr line, so the decl+body pair is clean. Shared fragments (updateDelta fill/loaded/rawMean vs N2716 updateStats at different indent, generic else-brace) are not twins. The registry has 0 `source_sector_info_update_delta` symbols before this slice. No twin-register needed.', 'Frame (C8-35 SLOT-B12): ExportStat descriptors as N2716 plus the deltas array; GD get-or-new appends a fresh stat, fills the WindowedMean(60) when unloaded (added=window, last untouched), adds deltas[item_id] as float32 sample (negative allowed, no max clamp unlike updateStats) and sets mean=rawMean; counter is NOT reset. Out-of-bounds delta yields throws with the fill/append mutation kept.', 'The other three methods of the N2726 bundle (SectorInfo.refreshImportRates(Planet); SectorInfo.write(); SectorInfo.eachImport(Planet, Cons<Sector>)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY SectorInfo.updateDelta(Item, ObjectMap<Item, ExportStat>, int[]).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2726.']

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
        'item_id': a('int', '        ExportStat stat = map.get(item, ExportStat::new);', 'item.id selecting the ExportStat and the delta slot.'),
        'stats': a('Array', '        ExportStat stat = map.get(item, ExportStat::new);', 'ExportStat entry array {item,counter,mean,loaded,means,added,last} in frame order, as N2726.'),
        'deltas': a('Array', '        stat.means.add(deltas[item.id]);', 'The int[] deltas array; deltas[item_id] is the sample.'),
    }
    method_outputs = {
        'stats': a('Array', '        stat.mean = stat.means.rawMean();', 'Updated entries: get-or-new, fill-if-unloaded, add delta, mean = rawMean; counter untouched.'),
        'throws': a('bool', '        stat.means.add(deltas[item.id]);', 'True when item_id is out of bounds for deltas, after get-or-new/fill mutation.'),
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
        ('N2726', OWNER, 'source_sector_info_update_delta', JAVA_FILE, 'mindustry.game.SectorInfo', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SectorInfo.updateDelta(Item, ObjectMap<Item, ExportStat>, int[]) state from SectorInfo.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SectorInfo.updateDelta(Item, ObjectMap<Item, ExportStat>, int[]) state from SectorInfo.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2726', {})
    source_symbols.upsert_source_slice(GODOT, 'N2726', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.SectorInfo'),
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
