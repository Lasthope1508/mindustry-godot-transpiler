"""Register PerfCounter.rawValueNs() (N2600, bundled).

PerfCounter.rawValueNs() (PerfCounter.java:53-55) is the
second of the three bundled methods of N2600 (batch
C8-24 BACKUP-E, the PerfCounter + World trio): a pure
accessor, `return (long)mean.rawMean();` -- the frame
passes only the precomputed float mean
(WindowedMean.rawMean(), arc WindowedMean.java:87),
never a live WindowedMean object. Java (long)
TRUNCATES toward zero -- GD int() has the same
semantics, so the proof pins truncation (never
round(), never floor()). PerfCounter is an enum
(PerfCounter.java:7-13, 7 values frame..render); mean
is its field (PerfCounter.java:26, `private
WindowedMean mean = new WindowedMean(meanWindow);`).

The slice is CLEAN -- no twin-register: the
signature `PerfCounter.rawValueNs()` is 0-hit in the
ledger, the body line `return (long)mean.rawMean();`
is 0-hit in every slice's exact_exprs, the registry
key `perf_counter_raw_value_ns` is 0-hit, the GD
symbol is 0-hit, and no slice's deferred_exprs
reserves this method. The closing `    }` in
EXACT_EXPRS is a generic literal shared by many
slices (precedent: N2548/N2549/N2550/N2551/N2558/
N2559/N2562/N2563 all carry it) -- not a twin.
PerfCounter.java lives under core/, NOT type/ --
the merged contract goes into the canonical
source_api_contracts.json ONLY, never into
source_modules/type_api_contracts.json or
type_slices.json (the mirror-iff-"/type/" rule).

Two GD functions on the NEW file
SourcePerfCounterState.gd (home of the perf-counter
state functions, the N2588 SourceMapsState.gd
precedent -- a new file needs no extra registration:
_discover_godot_owner_functions finds source_*
functions by rglob), rawValueNs second by Java order
(49 < 53). The other two N2600 methods (rawValueMs,
isInvalidMap) have their own register scripts and
merge into the SAME N2600 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N1999 precedent).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
PERF_COUNTER = 'core/src/mindustry/core/PerfCounter.java'
PROOF = '/root/C08PerfCounterRawValueNsProof'
RAW_VALUE_NS_OWNER = 'SourcePerfCounterState.source_perf_counter_raw_value_ns_state'
TESTS = ['test_c08_perf_counter_raw_value_ns_registration', 'test_all_c08_perf_counter_raw_value_ns_input_evidence_is_exact', 'test_perf_counter_raw_value_ns_state', 'test_reference_graph_and_actual_c08_perf_counter_raw_value_ns']
# The slice source the N2600 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/PerfCounter.java',
]
EXACT_EXPRS = [
    '    public long rawValueNs(){',
    '        return (long)mean.rawMean();',
    '    }',
]
JAVA_METHOD = 'PerfCounter.rawValueNs()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Pure accessor (PerfCounter.java:54): `return (long)mean.rawMean();` -- NO logic is copied beyond the cast. The frame passes only the precomputed float mean; the GD function truncates it with int().',
    'mean is a field of the PerfCounter enum (PerfCounter.java:26, `private WindowedMean mean = new WindowedMean(meanWindow);`), NOT a parameter -- no WindowedMean object is ever passed to the GD function. PerfCounter is an enum with 7 values (frame, update, entityUpdate, buildingUpdate, unitUpdate, ui, render; PerfCounter.java:7-13).',
    'Java (long) TRUNCATES toward zero (it does NOT round and does NOT floor) -- GD int() has the same semantics, so the proof pins truncation on both signs (1500000.9 -> 1500000, -1500000.9 -> -1500000) and never uses round().',
    'PerfCounter.rawValueNs() Windows Godot proof -- debt in GOAL.md section 5: the N2600 proof runs headless on Linux here and waits for a Windows Godot run.',
    'PerfCounter.rawValueMs() (PerfCounter.java:49-51, N2600 E1) is the SIBLING of this method -- the same precomputed input, a different computation (divide by 1000000.0 vs cast to long); the proofs pin both on the same input (raw_mean 1500000 -> ms 1.5, ns 1500000).',
]

RETURN_LINE = '        return (long)mean.rawMean();'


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
    def a(typ, expr, rule, source=PERF_COUNTER, **extra):
        return backed(typ, source, expr, rule, **extra)

    raw_value_ns_inputs = {
        'raw_mean_ns': a('float', RETURN_LINE, 'The precomputed WindowedMean.rawMean() value in nanoseconds (PerfCounter.java:54, `return (long)mean.rawMean();` -- the only PerfCounter.java line mentioning rawMean() besides the rawValueMs return): the frame model of the mean field, since Java passes the live WindowedMean; the GD function truncates it with int().'),
    }
    raw_value_ns_outputs = {
        'raw_value_ns': a('int', RETURN_LINE, 'The raw mean in nanoseconds, truncated toward zero (PerfCounter.java:53-55, `return (long)mean.rawMean();`): the input truncated with int() -- a real int (TYPE_INT), not float.'),
    }
    return raw_value_ns_inputs, raw_value_ns_outputs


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
    raw_value_ns_inputs, raw_value_ns_outputs = definitions()

    entries = [
        ('N2600', RAW_VALUE_NS_OWNER, 'source_perf_counter_raw_value_ns_state', PERF_COUNTER, 'mindustry.core.PerfCounter', JAVA_METHOD, raw_value_ns_inputs, raw_value_ns_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed PerfCounter.rawValueNs() state from PerfCounter.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed PerfCounter.rawValueNs() state from PerfCounter.java.'))
        all_names.extend(names)

    # The N2600 ledger entry is shared by the three bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2600', {})
    source_symbols.upsert_source_slice(GODOT, 'N2600', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), PERF_COUNTER),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.PerfCounter'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), RAW_VALUE_NS_OWNER),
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
