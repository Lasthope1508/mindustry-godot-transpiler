"""SaveIO.load(Fi) (N2771, bundled).

SaveIO.load(Fi) is one of the two methods of
N2771 (research C8-37 SLOT-C1, Tier C,
canonical-only -- io/ has no /type/, nothing
mirrors into the type JSONs).

Frame: delegate load(file, world.context)
descriptor; the callee body (backup fallback)
is not quoted; throws/error precomputed.

GD home: stem convention -- both in
SourceSaveIOState.gd (save_io_load_file after
load_name 139, before get_version 182;
save_version_get_meta after add_custom_chunk 39).

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 3d10add4 (2026-12-14) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
forms too; only sibling SaveIO.load(String) N2735),
the decl+body pair 0-hit in every slice's
exact_exprs, the registry has 0
`source_save_io_load_file_state` symbols, planned
files absent, and the GD symbol 0-hit before this
slice.

Bundled-slice note: this script registers ONLY
SaveIO.load(Fi). The other method of the bundle
has its own register script and merges into the
SAME N2771 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/SaveIO.java'
PROOF = '/root/C08SaveIOLoadFileProof'
OWNER = 'SourceSaveIOState.source_save_io_load_file_state'
TESTS = ['test_c08_save_io_load_file_registration', 'test_all_c08_save_io_load_file_input_evidence_is_exact', 'test_save_io_load_file_state', 'test_reference_graph_and_actual_c08_save_io_load_file']
SLICE_SOURCES = [
    'core/src/mindustry/io/SaveIO.java',
]
EXACT_EXPRS = ['    public static void load(Fi file) throws SaveException{', '        load(file, world.context);']
JAVA_METHOD = 'SaveIO.load(Fi)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['SaveIO.load(Fi) Windows Godot proof -- debt in GOAL.md section 5: the N2771 proof runs headless on Linux here and waits for a Windows Godot run.', 'SaveIO.load(Fi) is CLEAN, verified FREE-check 6 steps at HEAD 3d10add4 (2026-12-14): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand forms too; only sibling SaveIO.load(String) in N2735), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_save_io_load_file_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: delegate load(file, world.context) descriptor; the load(Fi, WorldContext) callee body (backup fallback) is not quoted; throws/error precomputed. (research C8-37 SLOT-C1)', 'Canonical-only slice: io/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2761-N2770 precedent).', "Bundled-slice note: this script registers ONLY SaveIO.load(Fi). The other method of the N2771 bundle (SaveVersion.getMeta(DataInput), SaveIO.load(Fi)) has its own register script and merges into the SAME N2771 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- both in SourceSaveIOState.gd (save_io_load_file after load_name 139, before get_version 182; save_version_get_meta after add_custom_chunk 39 at the SaveVersion family tail). Canonical-only: io/ has no /type/, no mirror.']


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
        'file_path': a('String', '    public static void load(Fi file) throws SaveException{', 'Fi file argument as path descriptor.'),
        'load_throws': a('bool', '        load(file, world.context);', 'Whether the delegate throws SaveException.'),
        'load_error': a('String', '        load(file, world.context);', 'SaveException message descriptor when throwing.'),
    }
    method_outputs = {
        'file': a('String', '        load(file, world.context);', 'File path passed through unchanged.'),
        'context': a('String', '        load(file, world.context);', 'world.context descriptor.'),
        'delegate': a('String', '        load(file, world.context);', 'load_file_context delegate name.'),
        'ops': a('Array', '        load(file, world.context);', 'Single load descriptor with file and context.'),
        'throws': a('bool', '    public static void load(Fi file) throws SaveException{', 'Delegate throws flag.'),
        'error': a('String', '    public static void load(Fi file) throws SaveException{', 'Error text when throwing, empty on success.'),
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
        ('N2771', OWNER, 'source_save_io_load_file_state', JAVA_FILE, 'mindustry.io.SaveIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SaveIO.load(Fi) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SaveIO.load(Fi) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2771', {})
    source_symbols.upsert_source_slice(GODOT, 'N2771', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.SaveIO'),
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
