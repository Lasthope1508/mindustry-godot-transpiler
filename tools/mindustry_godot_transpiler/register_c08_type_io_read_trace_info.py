"""Register TypeIO.readTraceInfo(Reads) (N2611, bundled).

TypeIO.readTraceInfo(Reads) (TypeIO.java:1221-1222) is one of the
thirteen bundled TypeIO read-decode delegates of
N2611 (batch C8-27 SLOT-A1, Tier A):
    public static TraceInfo readTraceInfo(Reads read){
        return new TraceInfo(readString(read), readString(read), readString(read), read.b() == 1, read.b() == 1, read.i(), read.i(), readStrings(read), readStrings(read));
    }
on `public class TypeIO` (TypeIO.java:39). Frame:
the GD function receives the values the Java
Reads stream would have produced, already read
(precomputed) -- there is no stream in GD, and
helper callees inside the body are not ported;
the frame supplies their resolved values. New
GD home: SourceTypeIOState.gd (canonical-only --
TypeIO lives in io/, nothing mirrors into the
type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD c60060a6 (2026-12-08)
that the java_method is 0-hit in the ledger
(whitespace-normalized), the decl+return pair
is 0-hit in every slice's exact_exprs, the
registry has 0 `source_type_io_read_*` symbols
and the GD symbol is 0-hit before this slice.

Bundled-slice note: this script registers ONLY
TypeIO.readTraceInfo(Reads). The other twelve methods of
the bundle have their own register scripts and
merge into the SAME N2611 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent
and order preserving, so the scripts run in
bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/TypeIO.java'
PROOF = '/root/C08TypeIOReadTraceInfoProof'
OWNER = 'SourceTypeIOState.source_type_io_read_trace_info_state'
TESTS = ['test_c08_type_io_read_trace_info_registration', 'test_all_c08_type_io_read_trace_info_input_evidence_is_exact', 'test_type_io_read_trace_info_state', 'test_reference_graph_and_actual_c08_type_io_read_trace_info']
# The slice sources the N2611 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/io/TypeIO.java',
]
DECL = '    public static TraceInfo readTraceInfo(Reads read){'
FORMULA = '        return new TraceInfo(readString(read), readString(read), readString(read), read.b() == 1, read.b() == 1, read.i(), read.i(), readStrings(read), readStrings(read));'
EXACT_EXPRS = [
    DECL,
    FORMULA,
    'public class TypeIO{',
]
JAVA_METHOD = 'TypeIO.readTraceInfo(Reads)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'TypeIO.readTraceInfo(Reads) Windows Godot proof -- debt in GOAL.md section 5: the N2611 proof runs headless on Linux here and waits for a Windows Godot run.',
    'TypeIO.readTraceInfo(Reads) is CLEAN, verified by the main thread (2026-12-08, HEAD c60060a6): java_method 0-hit (whitespace-normalized), the decl+return pair 0-hit in ledger exact_exprs, the registry has 0 `source_type_io_read_*` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed. The closing `    }` and the class line in EXACT_EXPRS are generic literals shared by many slices -- not twins (the pair decides, the N2493 precedent).',
    'Frame (C8-27 SLOT-A1): the GD function receives the values the Java Reads stream would have produced, already read (precomputed) -- there is no stream in GD. Helper callees inside the Java body (readItem/readString/readStrings, content.getByID, Team.get, Effect.get, Sounds.getSound) are NOT ported by this slice; the frame supplies their resolved values.',
    'Bundled-slice note: this script registers ONLY TypeIO.readTraceInfo(Reads). The other twelve TypeIO read-decode delegates of the N2611 bundle have their own register scripts and merge into the SAME N2611 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'Field names follow the REAL TraceInfo class (Administration.java:657-672): ip, uuid, locale, modded, mobile, timesJoined, timesKicked, ips, names. The C8-27 draft A1.13 table wrote usid/admin/trace for fields 3-5 -- those names do not exist in the Java class (writeTraceInfo at TypeIO.java:1208-1219 writes trace.locale, trace.modded, trace.mobile), so this slice registers the source-backed names. The helpers readString/readStrings are NOT ported; the frame supplies the resolved strings/arrays, and the two `read.b() == 1` comparisons are precomputed into real bools by the frame.',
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

    method_inputs = {
        'ip': a('String', FORMULA, 'The first string the frame resolved from readString(read) (TypeIO.java:1222): the TraceInfo ip field -- readString itself is NOT ported here.'),
        'uuid': a('String', FORMULA, 'The second string the frame resolved from readString(read) (TypeIO.java:1222): the TraceInfo uuid field.'),
        'locale': a('String', FORMULA, 'The third string the frame resolved from readString(read) (TypeIO.java:1222): the TraceInfo locale field (Administration.java:659).'),
        'modded': a('bool', FORMULA, 'The first flag byte already compared by the frame (TypeIO.java:1222, `read.b() == 1`): the TraceInfo modded field -- a real bool.'),
        'mobile': a('bool', FORMULA, 'The second flag byte already compared by the frame (TypeIO.java:1222, `read.b() == 1`): the TraceInfo mobile field -- a real bool.'),
        'times_joined': a('int', FORMULA, 'The first int the Reads stream produced (TypeIO.java:1222, the first `read.i()`): the TraceInfo timesJoined field.'),
        'times_kicked': a('int', FORMULA, 'The second int the Reads stream produced (TypeIO.java:1222, the second `read.i()`): the TraceInfo timesKicked field.'),
        'ips': a('Array', FORMULA, 'The first string array the frame resolved from readStrings(read) (TypeIO.java:1222): the TraceInfo ips field.'),
        'names': a('Array', FORMULA, 'The second string array the frame resolved from readStrings(read) (TypeIO.java:1222): the TraceInfo names field.'),
    }
    method_outputs = {
        'ip': a('String', FORMULA, 'The TraceInfo ip (Administration.java:659): the first readString value, stored untouched.'),
        'uuid': a('String', FORMULA, 'The TraceInfo uuid (Administration.java:659): the second readString value, stored untouched.'),
        'locale': a('String', FORMULA, 'The TraceInfo locale (Administration.java:659): the third readString value, stored untouched.'),
        'modded': a('bool', FORMULA, 'The TraceInfo modded (Administration.java:660): the first `read.b() == 1` flag -- a real bool.'),
        'mobile': a('bool', FORMULA, 'The TraceInfo mobile (Administration.java:660): the second `read.b() == 1` flag -- a real bool.'),
        'times_joined': a('int', FORMULA, 'The TraceInfo timesJoined (Administration.java:661): the first read int, stored untouched.'),
        'times_kicked': a('int', FORMULA, 'The TraceInfo timesKicked (Administration.java:661): the second read int, stored untouched.'),
        'ips': a('Array', FORMULA, 'The TraceInfo ips (Administration.java:662): the first readStrings array, stored untouched.'),
        'names': a('Array', FORMULA, 'The TraceInfo names (Administration.java:662): the second readStrings array, stored untouched.'),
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
        ('N2611', OWNER, 'source_type_io_read_trace_info_state', JAVA_FILE, 'mindustry.io.TypeIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TypeIO.readTraceInfo(Reads) state from TypeIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TypeIO.readTraceInfo(Reads) state from TypeIO.java.'))
        all_names.extend(names)

    # The N2611 ledger entry is shared by the thirteen bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2611', {})
    source_symbols.upsert_source_slice(GODOT, 'N2611', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.TypeIO'),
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
