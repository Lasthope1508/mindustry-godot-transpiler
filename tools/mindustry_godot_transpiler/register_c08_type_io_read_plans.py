"""TypeIO.readPlans(Reads) (N2819, bundled).

TypeIO.readPlans(Reads) is one of the six methods of N2819
(research C8-40 SLOT-B2, canonical-only --
io/ has no /type/, nothing mirrors into the type
JSONs).

MAIN THREAD XÁC NHẬN conditional stream-descriptor frame khi cấp số 2026-12-16 (tiền lệ N2778-N2781/N2795) -- recorded here and in deferred.

Frame: read short count; -1 returns null before any readPlan; other negatives throw NegativeArraySizeException at the array allocation; otherwise reqamount readPlan callee results fill the array, null plans leave null slots (config inside readPlan goes through readObjectSafe callee-result, the F1 readObject body is NOT extracted here).

GD home: stem convention -- SourceTypeIOState.gd,
Java order within its file.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD fa460b03 (2026-12-16) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, prefix and
shorthand forms too), the decl+body pair 0-hit in
every slice's exact_exprs (lines already owned by
N2778/N2818 are not re-claimed), the registry has
0 `source_type_io_read_plans_state` symbols, planned files
absent, and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
TypeIO.readPlans(Reads). The other methods of the bundle have their
own register scripts and merge into the SAME
N2819 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/TypeIO.java'
PROOF = '/root/C08TypeIOReadPlansProof'
OWNER = 'SourceTypeIOState.source_type_io_read_plans_state'
TESTS = ['test_c08_type_io_read_plans_registration', 'test_all_c08_type_io_read_plans_input_evidence_is_exact', 'test_type_io_read_plans_state', 'test_reference_graph_and_actual_c08_type_io_read_plans']
SLICE_SOURCES = [
    'core/src/mindustry/io/TypeIO.java',
]
EXACT_EXPRS = ['    public static BuildPlan[] readPlans(Reads read){', '        short reqamount = read.s();', '        BuildPlan[] reqs = new BuildPlan[reqamount];', '        for(int i = 0; i < reqamount; i++){', '            BuildPlan plan = readPlan(read);', '            if(plan != null){', '                reqs[i] = plan;', '        return reqs;']
JAVA_METHOD = 'TypeIO.readPlans(Reads)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['TypeIO.readPlans(Reads) Windows Godot proof -- debt in GOAL.md section 5: the N2819 proof runs headless on Linux here and waits for a Windows Godot run.', 'TypeIO.readPlans(Reads) is CLEAN, verified FREE-check 6 steps at HEAD fa460b03 (2026-12-16): java_method 0-hit (whitespace-normalized, `(` terminator, prefix/shorthand forms too), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_type_io_read_plans_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: read short count; -1 returns null before any readPlan; other negatives throw NegativeArraySizeException at the array allocation; otherwise reqamount readPlan callee results fill the array, null plans leave null slots (config inside readPlan goes through readObjectSafe callee-result, the F1 readObject body is NOT extracted here). MAIN THREAD XÁC NHẬN conditional stream-descriptor frame khi cấp số 2026-12-16 (tiền lệ N2778-N2781/N2795) -- recorded here and in deferred. (research C8-40 SLOT-B2)', 'Canonical-only slice: io/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2778 precedent).', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2819 bundle (TypeIO.readTile(Reads), TypeIO.readPlans(Reads), TypeIO.BuildingBox.unbox(), TypeIO.UnitBox.unbox(), LegacyIO.readServers(), LegacyRegionSaveVersion.read(DataInputStream,CounterInputStream,WorldContext)) have their own register scripts and merge into the SAME N2819 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- SourceTypeIOState.gd in Java order within its file. Canonical-only: io/ has no /type/, no mirror.', 'readPlan body is a callee result (already ported in an earlier slice), not re-ported here; its config leg is readObjectSafe callee-result, NOT the F1 readObject body.']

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
        'reqamount': a('int', '        short reqamount = read.s();', 'Already-read short plan count; -1 is the null sentinel.'),
        'plans': a('Array', '            BuildPlan plan = readPlan(read);', 'readPlan callee results in stream order, null entries allowed.'),
    }
    method_outputs = {
        'ops': a('Array', '        short reqamount = read.s();', 'Stream descriptor ops in Java order.'),
        'result': a('Variant', '        return reqs;', 'BuildPlan array token list, null on the -1 sentinel.'),
        'is_null': a('bool', '        BuildPlan[] reqs = new BuildPlan[reqamount];', 'True only on the -1 sentinel.'),
        'throws': a('bool', '        BuildPlan[] reqs = new BuildPlan[reqamount];', 'NegativeArraySizeException on reqamount < -1.'),
        'error': a('String', '        BuildPlan[] reqs = new BuildPlan[reqamount];', 'Throw message, empty when no throw.'),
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
        ('N2819', OWNER, 'source_type_io_read_plans_state', JAVA_FILE, 'mindustry.io.TypeIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TypeIO.readPlans(Reads) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TypeIO.readPlans(Reads) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2819', {})
    source_symbols.upsert_source_slice(GODOT, 'N2819', dict(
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
