"""Register TypeIO.writeStrings(Writes, String[], int) (N2731, bundled).

TypeIO.writeStrings(Writes, String[], int) is one of the six bundled
TypeIO write spare methods of N2731
(batch C8-51 slice 1/5, research C8-34
section 2 spare, canonical-only -- TypeIO
lives in io/, nothing mirrors into the type
JSONs).

FRAME APPROVAL: the TypeIO write-frame
(op-list descriptor [[kind, value], ...], kind
b/s/i/f/str/bytes, draft C8-34 section 6.1) was
approved by the main thread on 2026-12-12
~03:09 +07 for slots A1/A2/B1/C1 and consumed
by N2711-N2714; this spare bundle reuses the
same approved frame. GD returns the ordered
write ops the Java body would perform, with
Java narrowing ((byte)/(short) casts,
write.b/s/i/f) replicated in GD; there is no
stream in GD. No null check in Java: a null array throws NullPointerException on strings.length before any op, modeled as ops=[] plus throws=true. Only the first min(length, maxLen) entries write through writeString (null element writes flag byte 0, no throw); the count byte narrows to signed byte so a cap past 127 truncates while every capped entry still writes, and a negative maxLen writes just the negative count byte.

NOT a twin-register: java_method
`TypeIO.writeStrings(Writes, String[], int)` is 0-hit in the ledger
(whitespace-normalized, shorthand and raw-type
forms checked), the decl+body pair is 0-hit in
ledger exact_exprs, the registry has 0
`source_type_io_write_strings_max_len_state` symbols and the GD symbol is 0-hit
before this slice (FREE-check at HEAD cffb9c85).

Bundled-slice note: this script registers ONLY
TypeIO.writeStrings(Writes, String[], int). The other five methods
of N2731 have their own register scripts and
merge into the SAME N2731 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N2622 precedent); the merge
is idempotent and order preserving, so the
scripts run in Java order.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/TypeIO.java'
PROOF = '/root/C08TypeIOWriteStringsMaxLenProof'
OWNER = 'SourceTypeIOState.source_type_io_write_strings_max_len_state'
TESTS = ['test_c08_type_io_write_strings_max_len_registration', 'test_all_c08_type_io_write_strings_max_len_input_evidence_is_exact', 'test_type_io_write_strings_max_len_state', 'test_reference_graph_and_actual_c08_type_io_write_strings_max_len']
SLICE_SOURCES = ['core/src/mindustry/io/TypeIO.java']
DECL = '    public static void writeStrings(Writes write, String[] strings, int maxLen){'
BODY = '        write.b(Math.min(strings.length, maxLen));'
EXACT_EXPRS = ['    public static void writeStrings(Writes write, String[] strings, int maxLen){', '        write.b(Math.min(strings.length, maxLen));', '        for(int i = 0; i < Math.min(strings.length, maxLen); i++){', '            writeString(write, strings[i]);', 'public class TypeIO{']
JAVA_METHOD = 'TypeIO.writeStrings(Writes, String[], int)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['TypeIO.writeStrings(Writes, String[], int) Windows Godot proof -- debt in GOAL.md section 5: the N2731 proof runs headless on Linux here and waits for a Windows Godot run.', 'TypeIO.writeStrings(Writes, String[], int) is CLEAN, verified at HEAD cffb9c85: java_method 0-hit in the ledger (whitespace-normalized, shorthand/raw forms checked), decl+body pair 0-hit in ledger exact_exprs, registry 0 `source_type_io_write_strings_max_len_state` symbols, GD symbol 0-hit. No twin-register needed. The class line in EXACT_EXPRS is a generic literal shared by many slices -- not a twin (the pair decides).', 'Write-frame approval (C8-34 section 6.1): main thread approved the op-list descriptor frame on 2026-12-12 ~03:09 +07 for TypeIO write slots A1/A2/B1/C1, consumed by N2711-N2714; N2731 is the research C8-34 section 2 write spare reusing the same approved frame. GD returns ordered [[kind, narrowed_value], ...] ops (kind b/s/i/f/str/bytes); Java narrowing replicated in GD via wrapi/float32 narrowing; no stream in GD. No null check in Java: a null array throws NullPointerException on strings.length before any op, modeled as ops=[] plus throws=true. Only the first min(length, maxLen) entries write through writeString (null element writes flag byte 0, no throw); the count byte narrows to signed byte so a cap past 127 truncates while every capped entry still writes, and a negative maxLen writes just the negative count byte.', 'Bundled-slice note: this script registers ONLY TypeIO.writeStrings(Writes, String[], int); the other five N2731 methods merge into the same ledger entry via their own register scripts.', 'Canonical-only bundle: java_source io/TypeIO.java has no /type/, so no type mirror contract is created for N2731.']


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
        'is_null': a('bool', BODY, 'Frame input for TypeIO.writeStrings(Writes, String[], int): precomputed is_null the Java body reads'),
        'strings': a('Array', BODY, 'Frame input for TypeIO.writeStrings(Writes, String[], int): precomputed strings the Java body reads'),
        'max_len': a('int', BODY, 'Frame input for TypeIO.writeStrings(Writes, String[], int): precomputed max_len the Java body reads'),
    }
    method_outputs = {
        'ops': a('Array', BODY, 'Result of TypeIO.writeStrings(Writes, String[], int): ordered op-list descriptor [[kind, narrowed_value], ...] (kind b/s/i/f/str/bytes) of the write ops Java performs.'),
        'throws': a('bool', BODY, 'Result of TypeIO.writeStrings(Writes, String[], int): true when Java throws NullPointerException on a null argument before any op.'),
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
        ('N2731', OWNER, 'source_type_io_write_strings_max_len_state', JAVA_FILE, 'mindustry.io.TypeIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TypeIO.writeStrings(Writes, String[], int) state from TypeIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TypeIO.writeStrings(Writes, String[], int) state from TypeIO.java.'))
        all_names.extend(names)

    # The N2731 ledger entry is shared by the six bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2731', {})
    source_symbols.upsert_source_slice(GODOT, 'N2731', dict(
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
