"""PerfCounter.valueMs() register (N2756, bundled).

PerfCounter.valueMs() (core/src/mindustry/core/PerfCounter.java) is one of the eleven bundled
methods of N2756 (batch C8-56 slice 1/5, research C8-37 SLOT-A3, Tier A,
CANONICAL-ONLY). Frame: millis precomputed: refresh only when now-value_refresh_time > 100 (strict, refreshTimeMillis); refresh leg delegates rawValueMs sibling N2600 and float32-rounds refreshValue; stale leg returns stored value/time untouched.

NOT a twin-register: java_method `PerfCounter.valueMs()` is 0-hit in the ledger (exact,
shorthand and raw-type forms) and every distinctive body line is 0-hit as a
full exact_expr line, so the decl+body pair is clean. Generic shared lines
(decl/brace shapes also quoted by earlier slices) are not twins. The registry
has 0 `source_perf_counter_value_ms` symbols before this slice. No twin-register needed.
NetServer/GameService/PerfCounter Tier A stays on the VM line; this method is
not part of the net Tier-C transfer to the Windows line.
One slice source for the method itself: core/src/mindustry/core/PerfCounter.java.

Bundled-slice note: this script registers ONLY PerfCounter.valueMs(). The other
methods of N2756 have their own register scripts
and merge into the SAME N2756 ledger entry (combined java_method /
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
JAVA_FILE = 'core/src/mindustry/core/PerfCounter.java'
PROOF = '/root/C08PerfCounterValueMsProof'
OWNER = 'SourcePerfCounterState.source_perf_counter_value_ms_state'
TESTS = ['test_c08_perf_counter_value_ms_registration', 'test_all_c08_perf_counter_value_ms_input_evidence_is_exact', 'test_perf_counter_value_ms_state', 'test_reference_graph_and_actual_c08_perf_counter_value_ms']
SLICE_SOURCES = ['core/src/mindustry/core/PerfCounter.java']
EXACT_EXPRS = ['    public float valueMs(){', '        if(Time.timeSinceMillis(valueRefreshTime) > refreshTimeMillis){', '            refreshValue = rawValueMs();', '            valueRefreshTime = Time.millis();', '        }', '        return refreshValue;', '    }']
JAVA_METHOD = 'PerfCounter.valueMs()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['PerfCounter.valueMs() Windows Godot proof -- debt in GOAL.md section 5: the N2756 proof runs headless on Linux here and waits for a Windows Godot run.', 'PerfCounter.valueMs() is CLEAN, verified at HEAD d31bf3f2: java_method exact/shorthand/raw-type 0-hit in the ledger and every distinctive body line 0-hit as a full exact_expr line, so the decl+body pair is clean. Generic shared decl/brace lines quoted by earlier slices are not twins (PerfCounter begin/end decls share the generic shape with World.Context begin/end in N2737 -- decl-share only). Registry stem source_perf_counter_value_ms 0-hit before this slice. No twin-register needed.', 'Frame: millis precomputed: refresh only when now-value_refresh_time > 100 (strict, refreshTimeMillis); refresh leg delegates rawValueMs sibling N2600 and float32-rounds refreshValue; stale leg returns stored value/time untouched. (research C8-37 SLOT-A3 descriptor-frame).', 'NetServer/GameService/PerfCounter Tier A stays on the VM line; PerfCounter.valueMs() is not part of the net Tier-C transfer to the Windows line.', 'The other methods of the N2756 bundle (GameService.completeAchievement(String), GameService.clearAchievement(String), GameService.setStat(String, int), GameService.storeStats(), PerfCounter.begin(), PerfCounter.end(), PerfCounter.valueMs(), NetServer.requestDebugStatus(Player), NetServer.requestWorld(Player), NetServer.buildHealthUpdate(Building), NetServer.kickAll(KickReason)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY PerfCounter.valueMs().', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2756.']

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
        'value_refresh_time': a('int', '        if(Time.timeSinceMillis(valueRefreshTime) > refreshTimeMillis){', 'The stored valueRefreshTime in millis.'),
        'now_millis': a('int', '            valueRefreshTime = Time.millis();', 'Precomputed Time.millis().'),
        'refresh_value': a('float', '        return refreshValue;', 'The stored refreshValue float.'),
        'raw_mean_ns': a('float', '            refreshValue = rawValueMs();', 'Precomputed WindowedMean rawMean in nanos for the rawValueMs sibling delegate.'),
    }
    method_outputs = {
        'value_ms': a('float', '        return refreshValue;', 'The returned refreshValue after the refresh-window check.'),
        'refresh_value': a('float', '            refreshValue = rawValueMs();', 'refreshValue after the call, float32-rounded on the refresh leg.'),
        'value_refresh_time': a('int', '            valueRefreshTime = Time.millis();', 'valueRefreshTime after the call; now_millis only on the refresh leg.'),
        'refreshed': a('bool', '        if(Time.timeSinceMillis(valueRefreshTime) > refreshTimeMillis){', 'Whether the strict >100ms refresh leg ran.'),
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
        ('N2756', OWNER, 'source_perf_counter_value_ms', JAVA_FILE, 'mindustry.core.PerfCounter', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed PerfCounter.valueMs() state from PerfCounter.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed PerfCounter.valueMs() state from PerfCounter.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2756', {})
    source_symbols.upsert_source_slice(GODOT, 'N2756', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.PerfCounter'),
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
