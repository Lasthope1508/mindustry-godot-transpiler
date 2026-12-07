"""Register SaveIO.backupFileFor(Fi) (N2606, bundled).

SaveIO.backupFileFor(Fi) (SaveIO.java:114-116)
is the fourth of the five bundled methods of
N2606 (batch C8-26 SLOT-A1, the SaveIO family
-- the first slice of the io cluster, Tier A):
    public static Fi backupFileFor(Fi file){
        return file.sibling(file.name() + "-backup." + file.extension());
    }
on `public class SaveIO` (SaveIO.java:20).
Fi.sibling stays in the same parent directory
as the file; the frame carries the parent
path, the file name and the extension
precomputed. One new result symbol: backup_file
(String).

NOT a twin-register: the decl+return pair is
empty -- no slice quotes `public static Fi
backupFileFor(Fi file){` together with this
return (main-thread verified: java_method
0-hit whitespace-normalized, registry 0
`source_save_io_*` symbols before this
slice). One slice source for the method
itself: core/src/mindustry/io/SaveIO.java.

Bundled-slice note: this script registers ONLY
the SaveIO backupFileFor. The other four
methods (getSaveWriter(), getSaveWriter(int),
fileFor(int), getVersion()) have their own
register scripts and merge into the SAME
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
PROOF = '/root/C08SaveIOBackupFileForProof'
OWNER = 'SourceSaveIOState.source_save_io_backup_file_for_state'
TESTS = ['test_c08_save_io_backup_file_for_registration', 'test_all_c08_save_io_backup_file_for_input_evidence_is_exact', 'test_save_io_backup_file_for_state', 'test_reference_graph_and_actual_c08_save_io_backup_file_for']
# The slice sources the N2606 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/io/SaveIO.java',
]
FORMULA = '        return file.sibling(file.name() + "-backup." + file.extension());'
EXACT_EXPRS = [
    '    public static Fi backupFileFor(Fi file){',
    FORMULA,
    'public class SaveIO{',
]
JAVA_METHOD = 'SaveIO.backupFileFor(Fi)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'SaveIO.backupFileFor(Fi) Windows Godot proof -- debt in GOAL.md section 5: the N2606 proof runs headless on Linux here and waits for a Windows Godot run.',
    'SaveIO.backupFileFor(Fi) is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `SaveIO.backupFileFor(Fi)` is 0-hit (whitespace-normalized), the decl+return pair (`public static Fi backupFileFor(Fi file){` + `return file.sibling(file.name() + "-backup." + file.extension());`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_save_io_*` symbols before this slice. No GD function computes the SaveIO backupFileFor path yet.',
    'The other four SaveIO methods of the N2606 bundle (SaveIO.getSaveWriter(), SaveIO.getSaveWriter(int), SaveIO.fileFor(int), SaveIO.getVersion()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the SaveIO backupFileFor.',
    'Fi.sibling stays in the same parent directory as the file (arc Fi): the GD function joins the precomputed parent path, the file name plus the "-backup." suffix and the extension -- "saves/campaign1-backup.msav" for ("saves", "campaign1", "msav"). The suffix is literal, never derived from the extension.',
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

    backup_file_for_inputs = {
        'parent_path': a('String', '    public static Fi backupFileFor(Fi file){', 'The parent directory path of the file (SaveIO.java:114, the `Fi file` argument of backupFileFor): Fi.sibling stays in the same parent directory, so the frame carries the parent path precomputed as a string.'),
        'file_name': a('String', FORMULA, 'The file name without its directory (SaveIO.java:115, `file.name()` inside the sibling expression): the base name the "-backup." suffix is appended to -- the frame carries it precomputed.'),
        'extension': a('String', FORMULA, 'The file extension without the dot (SaveIO.java:115, `file.extension()` inside the sibling expression): appended after the "-backup." suffix -- the frame carries it precomputed.'),
    }
    backup_file_for_outputs = {
        'backup_file': a('String', FORMULA, 'The backup file path (SaveIO.java:114-116, `return file.sibling(file.name() + "-backup." + file.extension());`): parent path + "/" + file name + "-backup." + extension -- a real string (TYPE_STRING).'),
    }
    return backup_file_for_inputs, backup_file_for_outputs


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
    backup_file_for_inputs, backup_file_for_outputs = definitions()

    entries = [
        ('N2606', OWNER, 'source_save_io_backup_file_for_state', JAVA_FILE, 'mindustry.io.SaveIO', JAVA_METHOD, backup_file_for_inputs, backup_file_for_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SaveIO.backupFileFor(Fi) state from SaveIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SaveIO.backupFileFor(Fi) state from SaveIO.java.'))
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
