"""Register PerfCounter.rawValueMs() (N2600, bundled).

PerfCounter.rawValueMs() (PerfCounter.java:49-51) is the
first of the three bundled methods of N2600 (batch
C8-24 BACKUP-E, the PerfCounter + World trio): a pure
accessor, `return mean.rawMean() / Time.nanosPerMilli;`
-- the frame passes only the precomputed float mean
(WindowedMean.rawMean(), arc WindowedMean.java:87),
never a live WindowedMean object. Time.nanosPerMilli
= 1000000 (arc Time.java:19); the GD function divides
the precomputed mean by the float literal 1000000.0
so the result stays a float. PerfCounter is an enum
(PerfCounter.java:7-13, 7 values frame..render); mean
is its field (PerfCounter.java:26, `private
WindowedMean mean = new WindowedMean(meanWindow);`).

The slice is CLEAN -- no twin-register: the
signature `PerfCounter.rawValueMs()` is 0-hit in the
ledger, the body line `return mean.rawMean() /
Time.nanosPerMilli;` is 0-hit in every slice's
exact_exprs, the registry key
`perf_counter_raw_value_ms` is 0-hit, the GD symbol
is 0-hit, and no slice's deferred_exprs reserves
this method. The closing `    }` in EXACT_EXPRS is
a generic literal shared by many slices (precedent:
N2548/N2549/N2550/N2551/N2558/N2559/N2562/N2563 all
carry it) -- not a twin. PerfCounter.java lives
under core/, NOT type/ -- the merged contract goes
into the canonical source_api_contracts.json ONLY,
never into source_modules/type_api_contracts.json or
type_slices.json (the mirror-iff-"/type/" rule).

Two GD functions on the NEW file
SourcePerfCounterState.gd (home of the perf-counter
state functions, the N2588 SourceMapsState.gd
precedent -- a new file needs no extra registration:
_discover_godot_owner_functions finds source_*
functions by rglob), rawValueMs first by Java order
(49 < 53). The other two N2600 methods (rawValueNs,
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
PROOF = '/root/C08PerfCounterRawValueMsProof'
RAW_VALUE_MS_OWNER = 'SourcePerfCounterState.source_perf_counter_raw_value_ms_state'
TESTS = ['test_c08_perf_counter_raw_value_ms_registration', 'test_all_c08_perf_counter_raw_value_ms_input_evidence_is_exact', 'test_perf_counter_raw_value_ms_state', 'test_reference_graph_and_actual_c08_perf_counter_raw_value_ms']
# The slice source the N2600 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/PerfCounter.java',
]
EXACT_EXPRS = [
    '    public float rawValueMs(){',
    '        return mean.rawMean() / Time.nanosPerMilli;',
    '    }',
]
JAVA_METHOD = 'PerfCounter.rawValueMs()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Pure accessor (PerfCounter.java:50): `return mean.rawMean() / Time.nanosPerMilli;` -- NO logic is copied beyond the division. The frame passes only the precomputed float mean; the GD function divides it by 1000000.0.',
    'mean is a field of the PerfCounter enum (PerfCounter.java:26, `private WindowedMean mean = new WindowedMean(meanWindow);`), NOT a parameter -- no WindowedMean object is ever passed to the GD function. PerfCounter is an enum with 7 values (frame, update, entityUpdate, buildingUpdate, unitUpdate, ui, render; PerfCounter.java:7-13).',
    'rawMean() returns float (arc-core/src/arc/math/WindowedMean.java:87) and Time.nanosPerMilli = 1000000 (arc-core/src/arc/util/Time.java:19) -- the GD divisor is the float literal 1000000.0 so the result stays TYPE_FLOAT, never an int division.',
    'PerfCounter.rawValueMs() Windows Godot proof -- debt in GOAL.md section 5: the N2600 proof runs headless on Linux here and waits for a Windows Godot run.',
    'PerfCounter.valueMs() (PerfCounter.java:42-48, refresh-interval wrapper around rawValueMs()) is a DIFFERENT method with periodic-refresh logic -- NOT ported here (live-path spare).',
]

RETURN_LINE = '        return mean.rawMean() / Time.nanosPerMilli;'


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

    raw_value_ms_inputs = {
        'raw_mean_ns': a('float', RETURN_LINE, 'The precomputed WindowedMean.rawMean() value in nanoseconds (PerfCounter.java:50, `return mean.rawMean() / Time.nanosPerMilli;` -- the only PerfCounter.java line mentioning rawMean()): the frame model of the mean field, since Java passes the live WindowedMean; the GD function divides it by 1000000.0.'),
    }
    raw_value_ms_outputs = {
        'raw_value_ms': a('float', RETURN_LINE, 'The raw mean in milliseconds (PerfCounter.java:49-51, `return mean.rawMean() / Time.nanosPerMilli;`): the input divided by 1000000.0 -- a real float (TYPE_FLOAT), not int.'),
    }
    return raw_value_ms_inputs, raw_value_ms_outputs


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
    raw_value_ms_inputs, raw_value_ms_outputs = definitions()

    entries = [
        ('N2600', RAW_VALUE_MS_OWNER, 'source_perf_counter_raw_value_ms_state', PERF_COUNTER, 'mindustry.core.PerfCounter', JAVA_METHOD, raw_value_ms_inputs, raw_value_ms_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed PerfCounter.rawValueMs() state from PerfCounter.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed PerfCounter.rawValueMs() state from PerfCounter.java.'))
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
        godot_owner=_merge_combined(existing.get('godot_owner', ''), RAW_VALUE_MS_OWNER),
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
