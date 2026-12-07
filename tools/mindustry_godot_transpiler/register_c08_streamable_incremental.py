"""Register Streamable.incremental() (N2602, bundled).

Streamable.incremental() (Streamable.java:
23-25) is the fifth of the five bundled
methods of N2602 (batch C8-25 SLOT-B, the net
packet family):
    public boolean incremental(){
        return false;
    }
on `public class Streamable extends Packet`
(Streamable.java:9). A trivial-default
constant: by default a stream is handled all
at once when received, not incrementally. It
takes no params, so no input schema is
upserted (the N2486/N2422 zero-param contract
precedent). One new result symbol:
incremental.

NOT a twin-register: the decl+return pair is
empty -- no slice quotes `public boolean
incremental(){` together with `return
false;` (main-thread verified). The body
literal `return false;` is a GENERIC literal.
One slice source for the method itself:
core/src/mindustry/net/Streamable.java. NOT
the inner StreamBuilder class
(Streamable.java:27+) -- its progress() /
isDone() are a C8-26 spare.

Bundled-slice note: this script registers ONLY
the Streamable incremental. The other four
methods (Packet.allow, Packet.getPriority,
Streamable.getPriority, Streamable.allow)
have their own register scripts and merge
into the SAME N2602 ledger entry (combined
java_method / godot_owner / runtime_proof
joined with "; ", the N1800/N2585 precedent);
the merge is idempotent and order preserving,
so the scripts run in bundle order and any
single run leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/Streamable.java'
PROOF = '/root/C08StreamableIncrementalProof'
OWNER = 'SourceNetState.source_streamable_incremental_state'
TESTS = ['test_c08_streamable_incremental_registration', 'test_all_c08_streamable_incremental_input_evidence_is_exact', 'test_streamable_incremental_state', 'test_reference_graph_and_actual_c08_streamable_incremental']
# The 1 slice source the N2602 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/net/Streamable.java',
]
FORMULA = '        return false;'
EXACT_EXPRS = [
    '    public boolean incremental(){',
    FORMULA,
    'public class Streamable extends Packet{',
]
JAVA_METHOD = 'Streamable.incremental()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Streamable.incremental() Windows Godot proof -- debt in GOAL.md section 5: the N2602 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Streamable.incremental() is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `Streamable.incremental()` is 0-hit (whitespace-normalized), the decl `public boolean incremental(){` is 0-hit in ledger exact_exprs, and the registry has 0 `source_streamable_*` symbols before this slice. The body literal `return false;` is a GENERIC literal. No GD function computes the Streamable incremental flag yet.',
    'The other four net packet methods of the N2602 bundle (Packet.allow(boolean), Packet.getPriority(), Streamable.getPriority(), Streamable.allow(boolean)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Streamable incremental.',
    'Streamable.incremental() is a trivial-default constant (`return false;`) -- the GD function takes no params (the N2486/N2422 zero-param precedent) and the proof pins the constant false as a real bool (TYPE_BOOL, typeof checks -- the N2583 lesson: `bool != int` is a script error). Do not invent an input for it.',
    'The inner StreamBuilder class (Streamable.java:27+) with progress() / isDone() is a C8-26 spare -- NOT ported here. Streamable.read(Reads) / add / close / finish are live IO -- NOT ported here.',
]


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

    # Zero params: Streamable.incremental() takes no state -- no input schema
    # is registered (the N2486/N2422 precedent) -- an empty keys object fails
    # state-schema validation.
    incremental_inputs = {}
    incremental_outputs = {
        'incremental': a('bool', FORMULA, 'Whether the stream is handled incrementally as it is received (Streamable.java:23-25, `return false;`): the constant false -- a real bool (TYPE_BOOL), not int 0.'),
    }
    return incremental_inputs, incremental_outputs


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
    incremental_inputs, incremental_outputs = definitions()

    entries = [
        ('N2602', OWNER, 'source_streamable_incremental_state', JAVA_FILE, 'mindustry.net.Streamable', JAVA_METHOD, incremental_inputs, incremental_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            # Zero params: skip the input schema entirely (the
            # N2486/N2422 precedent) -- an empty keys object fails
            # state-schema validation.
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Streamable.incremental() state from Streamable.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Streamable.incremental() state from Streamable.java.'))
        all_names.extend(names)

    # The N2602 ledger entry is shared by the five bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2602', {})
    source_symbols.upsert_source_slice(GODOT, 'N2602', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.net.Streamable'),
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
