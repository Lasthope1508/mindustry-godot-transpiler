"""SaveIO.getMeta(Fi) register (N2735, bundled).

SaveIO.getMeta(Fi) (core/src/mindustry/io/SaveIO.java) is one of the six bundled
methods of N2735 (batch C8-51 slice 5/5, research C8-36 SLOT-B2, Tier B,
CANONICAL-ONLY). Frame: meta descriptor + throws flag per branch; file branch first, on throw Log.err then backup branch in exact Java order, backup throw propagates.

NOT a twin-register: java_method `SaveIO.getMeta(Fi)` is 0-hit in the ledger (exact,
shorthand and raw-type forms) and every distinctive body line is 0-hit as a
full exact_expr line and as a substring, so the decl+body pair is clean. The registry has 0
`source_save_io_get_meta_state` symbols before this slice. No twin-register needed.
One slice source for the method itself: core/src/mindustry/io/SaveIO.java.

Bundled-slice note: this script registers ONLY SaveIO.getMeta(Fi). The other
methods of N2735 have their own register scripts and merge into the SAME N2735 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/SaveIO.java'
PROOF = '/root/C08SaveIOGetMetaProof'
OWNER = 'SourceSaveIOState.source_save_io_get_meta_state'
PREFIX = 'source_save_io_get_meta_state'
TESTS = ['test_c08_save_io_get_meta_registration', 'test_all_c08_save_io_get_meta_input_evidence_is_exact', 'test_save_io_get_meta_state', 'test_reference_graph_and_actual_c08_save_io_get_meta']
SLICE_SOURCES = ['core/src/mindustry/io/SaveIO.java']
EXACT_EXPRS = ['    public static SaveMeta getMeta(Fi file){', '            return getMeta(getStream(file));', '        }catch(Throwable e){', '            Log.err(e);', '            return getMeta(getBackupStream(file));']
JAVA_METHOD = 'SaveIO.getMeta(Fi)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['SaveIO.getMeta(Fi) Windows Godot proof -- debt in GOAL.md section 5: the N2735 proof runs headless on Linux here and waits for a Windows Godot run.', 'SaveIO.getMeta(Fi) is CLEAN, verified at HEAD 5865dff1: java_method exact/shorthand/raw-type 0-hit in the ledger and every distinctive body line 0-hit as a full exact_expr line and as a substring (only the generic Log.err(e); line is shared with N2730, not a twin by the decl+body pair rule), so the decl+body pair is clean. Registry stem source_save_io_get_meta_state 0-hit before this slice. No twin-register needed.', 'Frame: meta descriptor + throws flag per branch; file branch first, on throw Log.err then backup branch in exact Java order, backup throw propagates. (research C8-36 SLOT-B2 descriptor-frame).', 'The other methods of the N2735 bundle (SaveIO.isSaveValid(DataInputStream), SaveIO.getMeta(Fi), SaveIO.getMeta(DataInputStream), SaveIO.write(Fi, SaveOptions), SaveIO.write(Fi), SaveIO.load(String)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY SaveIO.getMeta(Fi).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2735.']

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
        'file_path': a('String', '    public static SaveMeta getMeta(Fi file){', 'Save file path (Fi descriptor).'),
        'backup_path': a('String', '            return getMeta(getBackupStream(file));', 'Backup sibling path precomputed by backupFileFor frame.'),
        'file_meta': a('Variant', '            return getMeta(getStream(file));', 'Precomputed SaveMeta descriptor from the file branch.'),
        'file_throws': a('bool', '        }catch(Throwable e){', 'Precomputed flag: file branch throws.'),
        'file_error': a('String', '            Log.err(e);', 'File-branch error text logged via Log.err.'),
        'backup_meta': a('Variant', '            return getMeta(getBackupStream(file));', 'Precomputed SaveMeta descriptor from the backup branch.'),
        'backup_throws': a('bool', '            return getMeta(getBackupStream(file));', 'Precomputed flag: backup branch throws (propagates).'),
        'backup_error': a('String', '            return getMeta(getBackupStream(file));', 'Backup-branch error text when it propagates.')
    }
    method_outputs = {
        'file': a('String', '    public static SaveMeta getMeta(Fi file){', 'Save file path echoed.'),
        'backup_file': a('String', '            return getMeta(getBackupStream(file));', 'Backup path echoed.'),
        'meta': a('Variant', '            return getMeta(getStream(file));', 'Meta from the branch that succeeded, identity preserved; null when backup throws.'),
        'source': a('String', '            return getMeta(getBackupStream(file));', 'Branch that produced the meta: file or backup.'),
        'logged_error': a('String', '            Log.err(e);', 'Error passed to Log.err, empty when the file branch succeeds.'),
        'throws': a('bool', '        }catch(Throwable e){', 'True only when the backup branch also throws.'),
        'error': a('String', '            return getMeta(getBackupStream(file));', 'Propagated backup error text, empty on success.')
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
        ('N2735', OWNER, PREFIX, JAVA_FILE, 'mindustry.io.SaveIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed %s state from SaveIO.java.' % JAVA_METHOD))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed %s state from SaveIO.java.' % JAVA_METHOD))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2735', {})
    source_symbols.upsert_source_slice(GODOT, 'N2735', dict(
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
