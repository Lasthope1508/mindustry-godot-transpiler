"""Register SaveIO.getSaveWriter() (N2606, bundled).

SaveIO.getSaveWriter() (SaveIO.java:31-33) is the
first of the five bundled methods of N2606
(batch C8-26 SLOT-A1, the SaveIO family --
the first slice of the io cluster, Tier A):
    public static SaveVersion getSaveWriter(){
        return versionArray.peek();
    }
on `public class SaveIO` (SaveIO.java:20).
versionArray (SaveIO.java:23) is a static
Seq<SaveVersion> holding Save1..Save13, so
peek() is the latest version. The frame
carries it as its version number
(SaveVersion.version, SaveVersion.java:31).
One new result symbol: save_writer (int).

NOT a twin-register: the decl+return pair is
empty -- no slice quotes `public static
SaveVersion getSaveWriter(){` together with
this return (main-thread verified: java_method
0-hit whitespace-normalized, registry 0
`source_save_io_*` symbols before this slice).
The body literal `return versionArray.peek();`
is SHARED with getVersion() (A1.5 of this same
bundle) -- the C8-26 draft finding (3): the
two are DIFFERENT methods with different
decls, so the shared body is NOT a twin of
either (the pair decides, the N2493
precedent). One slice source for the method
itself: core/src/mindustry/io/SaveIO.java
(the version-number input is backed by
SaveVersion.java:31).

Bundled-slice note: this script registers ONLY
the SaveIO getSaveWriter. The other four
methods (getSaveWriter(int), fileFor(int),
backupFileFor(Fi), getVersion()) have their
own register scripts and merge into the SAME
N2606 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ",
the N1800/N2585 precedent); the merge is
idempotent and order preserving, so the
scripts run in bundle order and any single
run leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/SaveIO.java'
SAVE_VERSION = 'core/src/mindustry/io/SaveVersion.java'
PROOF = '/root/C08SaveIOGetSaveWriterProof'
OWNER = 'SourceSaveIOState.source_save_io_get_save_writer_state'
TESTS = ['test_c08_save_io_get_save_writer_registration', 'test_all_c08_save_io_get_save_writer_input_evidence_is_exact', 'test_save_io_get_save_writer_state', 'test_reference_graph_and_actual_c08_save_io_get_save_writer']
# The slice sources the N2606 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/io/SaveIO.java',
    'core/src/mindustry/io/SaveVersion.java',
]
FORMULA = '        return versionArray.peek();'
EXACT_EXPRS = [
    '    public static SaveVersion getSaveWriter(){',
    FORMULA,
    'public class SaveIO{',
]
JAVA_METHOD = 'SaveIO.getSaveWriter()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'SaveIO.getSaveWriter() Windows Godot proof -- debt in GOAL.md section 5: the N2606 proof runs headless on Linux here and waits for a Windows Godot run.',
    'SaveIO.getSaveWriter() is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `SaveIO.getSaveWriter()` is 0-hit (whitespace-normalized), the decl+return pair (`public static SaveVersion getSaveWriter(){` + `return versionArray.peek();`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_save_io_*` symbols before this slice. No GD function computes the SaveIO getSaveWriter yet. The body literal is shared with SaveIO.getVersion() (same bundle, different decl) -- the C8-26 draft finding (3): a shared body across two DIFFERENT methods is not a twin (the pair decides, the N2493 precedent).',
    'The other four SaveIO methods of the N2606 bundle (SaveIO.getSaveWriter(int), SaveIO.fileFor(int), SaveIO.backupFileFor(Fi), SaveIO.getVersion()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the SaveIO getSaveWriter.',
    'versionArray.peek() is the latest SaveVersion (Save1..Save13, SaveIO.java:23) -- the GD function takes the peeked version as a precomputed int frame input (SaveVersion.version, SaveVersion.java:31) and returns it as the save_writer int (TYPE_INT, never a bool). The GD function takes no live SaveVersion object.',
    'SaveIO.save(Fi) / write(Fi, SaveOptions) / readHeader(DataInput) and the other live stream IO of SaveIO.java are NOT ported here.',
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

    get_save_writer_inputs = {
        'save_version': a('int', '    public final int version;', 'The version number of the peeked SaveVersion (SaveVersion.java:31, `public final int version;`): versionArray.peek() is the latest version (Save13), so the frame carries its version number as a real int.', source=SAVE_VERSION),
    }
    get_save_writer_outputs = {
        'save_writer': a('int', FORMULA, 'The latest save version number (SaveIO.java:31-33, `return versionArray.peek();`): the peeked SaveVersion represented by its version number -- a real int (TYPE_INT).'),
    }
    return get_save_writer_inputs, get_save_writer_outputs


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
    get_save_writer_inputs, get_save_writer_outputs = definitions()

    entries = [
        ('N2606', OWNER, 'source_save_io_get_save_writer_state', JAVA_FILE, 'mindustry.io.SaveIO', JAVA_METHOD, get_save_writer_inputs, get_save_writer_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SaveIO.getSaveWriter() state from SaveIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SaveIO.getSaveWriter() state from SaveIO.java.'))
        all_names.extend(names)

    # The N2606 ledger entry is shared by the five bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2606', {})
    source_symbols.upsert_source_slice(GODOT, 'N2606', dict(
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
