"""Register TypeIO.readClientPlanConfig(Reads) (N2654, bundled).

TypeIO.readClientPlanConfig(Reads) (TypeIO.java:643-655) is one
of the six bundled TypeIO plan/mount decodes of
N2654 (batch C8-35 SLOT-B3, Tier B):
    static @Nullable Object readClientPlanConfig(Reads read){
        byte type = read.b();
        return switch(type){
            case 0 -> null;
            case 1 -> read.i();
            case 2 -> read.l();
            case 3 -> read.f();
            case 5 -> content.getByID(ContentType.all[read.b()], read.s());
            case 10 -> read.bool();
            case 11 -> read.d();
            default -> throw new IllegalArgumentException("Unknown plan config object type: " + type);
        };
    }
on `public class TypeIO` (TypeIO.java:39). Frame:
the GD function receives the already-read type byte
and the precomputed resolved value for that branch
(the nested readXxx calls and the content.getByID
callee are NOT ported); type 0 carries no value and
the result is null. The unknown-type default throw
is an error envelope, not a throw (GD has no Java
throw). New GD home: SourceTypeIOState.gd
(canonical-only -- TypeIO lives in io/, nothing
mirrors into the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD a1a533e8 (2026-12-09)
that the java_method is 0-hit in the ledger
(whitespace-normalized, `(` terminator),
the decl+return pair is 0-hit in every slice's
exact_exprs, the registry has 0
`source_type_io_read_client_plan_config_state` symbols
and the GD symbol is 0-hit before this slice.

Bundled-slice note: this script registers ONLY
TypeIO.readClientPlanConfig(Reads). The other five methods
of the bundle have their own register scripts and
merge into the SAME N2654 ledger entry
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
PROOF = '/root/C08TypeIOReadClientPlanConfigProof'
OWNER = 'SourceTypeIOState.source_type_io_read_client_plan_config_state'
TESTS = ['test_c08_type_io_read_client_plan_config_registration', 'test_all_c08_type_io_read_client_plan_config_input_evidence_is_exact', 'test_type_io_read_client_plan_config_state', 'test_reference_graph_and_actual_c08_type_io_read_client_plan_config']
# The slice sources the N2654 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/io/TypeIO.java',
]
DECL = '    static @Nullable Object readClientPlanConfig(Reads read){'
FORMULA = '        return switch(type){'
EXACT_EXPRS = ['    static @Nullable Object readClientPlanConfig(Reads read){', '        byte type = read.b();', '        return switch(type){', '            case 0 -> null;', '            case 1 -> read.i();', '            case 2 -> read.l();', '            case 3 -> read.f();', '            case 5 -> content.getByID(ContentType.all[read.b()], read.s());', '            case 10 -> read.bool();', '            case 11 -> read.d();', '            default -> throw new IllegalArgumentException("Unknown plan config object type: " + type);', 'public class TypeIO{']
JAVA_METHOD = 'TypeIO.readClientPlanConfig(Reads)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'TypeIO.readClientPlanConfig(Reads) Windows Godot proof -- debt in GOAL.md section 5: the N2654 proof runs headless on Linux here and waits for a Windows Godot run.',
    'TypeIO.readClientPlanConfig(Reads) is CLEAN, verified by the main thread (2026-12-09, HEAD a1a533e8): java_method 0-hit (whitespace-normalized, `(` terminator), the decl+return pair 0-hit in ledger exact_exprs, the registry has 0 `source_type_io_read_client_plan_config_state` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed. The closing `    }` and the class line in EXACT_EXPRS are generic literals shared by many slices -- not twins (the pair decides, the N2493 precedent).',
    'Frame (C8-30 SLOT-B3): The frame supplies the already-read type byte as `type` and the precomputed resolved value for that branch as `value` (Variant: int for case 1, long-as-int for case 2 since GD int is 64-bit, float for case 3, content name for case 5, bool for case 10, double-as-float for case 11); type 0 carries no value and the result config is null. The nested readXxx calls and the content.getByID callee are NOT ported. The default throw is an error envelope (GD has no Java throw): {"config": null, "error": "Unknown plan config object type: N"}.',
    'Bundled-slice note: this script registers ONLY TypeIO.readClientPlanConfig(Reads). The other five TypeIO plan/mount decodes of the N2654 bundle have their own register scripts and merge into the SAME N2654 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'No case 4 in the switch -- type 4 falls to the default throw (error envelope in GD), it is NOT a missing branch. The pair anchor is rl=645 `return switch(type){` (the draft trap: a switch-expression return spanning multiple lines). NOT readClientPlans (TypeIO.java:621-641, the caller method of this same slice): different method, different return.',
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
        'type': a('int', FORMULA, 'The already-read type byte (TypeIO.java:644): the switch selector.'),
        'value': a('Variant', FORMULA, 'The precomputed resolved value for the selected branch (TypeIO.java:646-653): int, long, float, content name, bool or double; null for case 0.')
    }
    method_outputs = {
        'config': a('Variant', FORMULA, 'The decoded config value, or null for case 0 (TypeIO.java:646).'),
        'error': a('Variant', FORMULA, 'Null on success; the "Unknown plan config object type: N" message for the default branch (TypeIO.java:654).')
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
        ('N2654', OWNER, 'source_type_io_read_client_plan_config_state', JAVA_FILE, 'mindustry.io.TypeIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TypeIO.readClientPlanConfig(Reads) state from TypeIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TypeIO.readClientPlanConfig(Reads) state from TypeIO.java.'))
        all_names.extend(names)

    # The N2654 ledger entry is shared by the six bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2654', {})
    source_symbols.upsert_source_slice(GODOT, 'N2654', dict(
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
