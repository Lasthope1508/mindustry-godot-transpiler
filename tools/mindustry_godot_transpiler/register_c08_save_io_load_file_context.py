"""SaveIO.load(Fi, WorldContext) (N2781, bundled).

SaveIO.load(Fi, WorldContext) is one of the four methods of N2781
(research C8-38 SLOT-B4, Tier B, canonical-only --
io/ has no /type/, nothing mirrors into the type
JSONs).

MAIN THREAD XÁC NHẬN stream-descriptor frame khi cấp số 2026-12-15 (tiền lệ B1 N2778/B2 N2779/B3 N2780 đã push) + save-event descriptor; load version/header descriptor + throw wrap nguyên văn; writeMeta tags descriptor, JsonIO là callee-result KHÔNG trích thân JsonIO (không đụng F2) -- recorded here and in deferred.

Frame: load InflaterInputStream(file.read(8192)) descriptor; on SaveException log_err then backup sibling "-backup." descriptor: backup exists loads backup (its throw propagates unwrapped), else throw new SaveException(e.getCause()) so error is the cause.

GD home: stem convention -- all four in
SourceSaveIOState.gd in Java order.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD b9c345d2 (2026-12-15) verified the
java_method exact 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
forms checked -- SaveIO.write(/load( shorthand hits
are other overloads), the decl+body pair 0-hit in
every slice's exact_exprs, the registry has 0
`source_save_io_load_file_context_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice. Generic
lines already owned not re-quoted.

Bundled-slice note: this script registers ONLY
SaveIO.load(Fi, WorldContext). The other methods of the bundle
have their own register scripts and merge into
the SAME N2781 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/SaveIO.java'
PROOF = '/root/C08SaveIoLoadFileContextProof'
OWNER = 'SourceSaveIOState.source_save_io_load_file_context_state'
TESTS = ['test_c08_save_io_load_file_context_registration', 'test_all_c08_save_io_load_file_context_input_evidence_is_exact', 'test_save_io_load_file_context_state', 'test_reference_graph_and_actual_c08_save_io_load_file_context']
SLICE_SOURCES = [
    'core/src/mindustry/io/SaveIO.java',
]
EXACT_EXPRS = ['    public static void load(Fi file, WorldContext context) throws SaveException{', '            load(new InflaterInputStream(file.read(bufferSize)), context);', '        }catch(SaveException e){', '            Fi backup = file.sibling(file.name() + "-backup." + file.extension());', '            if(backup.exists()){', '                load(new InflaterInputStream(backup.read(bufferSize)), context);', '                throw new SaveException(e.getCause());']
JAVA_METHOD = 'SaveIO.load(Fi, WorldContext)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['SaveIO.load(Fi, WorldContext) Windows Godot proof -- debt in GOAL.md section 5: the N2781 proof runs headless on Linux here and waits for a Windows Godot run.', 'SaveIO.load(Fi, WorldContext) is CLEAN, verified FREE-check 6 steps at HEAD b9c345d2 (2026-12-15): java_method exact 0-hit (whitespace-normalized, `(` terminator; shorthand SaveIO.write(/load( hits are the Fi/String overloads N2735/N2771, not this overload), decl+distinctive body pair 0-hit in ledger exact_exprs, registry 0 source_save_io_load_file_context_state symbols, planned test/register/proof files absent, GD symbol 0-hit, N2781 free. No twin-register needed. Generic lines already owned not re-quoted.', 'Frame: load InflaterInputStream(file.read(8192)) descriptor; on SaveException log_err then backup sibling "-backup." descriptor: backup exists loads backup (its throw propagates unwrapped), else throw new SaveException(e.getCause()) so error is the cause. MAIN THREAD XÁC NHẬN stream-descriptor frame khi cấp số 2026-12-15 (tiền lệ B1 N2778/B2 N2779/B3 N2780 đã push) + save-event descriptor; load version/header descriptor + throw wrap nguyên văn; writeMeta tags descriptor, JsonIO là callee-result KHÔNG trích thân JsonIO (không đụng F2) -- recorded here and in deferred. (research C8-38 SLOT-B4)', 'Canonical-only slice: io/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2778/N2779/N2780 precedent).', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2781 bundle (SaveIO.write(OutputStream, SaveOptions); SaveIO.load(Fi, WorldContext); SaveIO.load(InputStream, WorldContext); SaveVersion.writeMeta(DataOutput, StringMap)) have their own register scripts and merge into the SAME N2781 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- all four in SourceSaveIOState.gd in Java order write(OutputStream) 126/load(Fi,Context) 147/load(InputStream,Context) 163 (between write(Fi) 122/load(Fi) 143/getVersion 182) and writeMeta 112 (between readCustomChunks 99 and writeTeamBlocks 380). Canonical-only: io/ has no /type/, no mirror.']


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
        'parent_path': a('String', '            Fi backup = file.sibling(file.name() + "-backup." + file.extension());', 'File parent descriptor for the backup sibling path.'),
        'file_name': a('String', '            Fi backup = file.sibling(file.name() + "-backup." + file.extension());', 'File name descriptor; backup is name + "-backup." + extension.'),
        'extension': a('String', '            Fi backup = file.sibling(file.name() + "-backup." + file.extension());', 'File extension descriptor.'),
        'context': a('Variant', '            load(new InflaterInputStream(file.read(bufferSize)), context);', 'WorldContext descriptor passed to both loads.'),
        'load_throws': a('bool', '        }catch(SaveException e){', 'Whether the primary load descriptor throws SaveException.'),
        'error': a('String', '        }catch(SaveException e){', 'Primary SaveException descriptor.'),
        'cause': a('String', '                throw new SaveException(e.getCause());', 'e.getCause() descriptor; becomes the rethrown error when no backup.'),
        'backup_exists': a('bool', '            if(backup.exists()){', 'Whether the backup sibling exists.'),
        'backup_load_throws': a('bool', '                load(new InflaterInputStream(backup.read(bufferSize)), context);', 'Whether the backup load descriptor throws.'),
        'backup_error': a('String', '                load(new InflaterInputStream(backup.read(bufferSize)), context);', 'Backup load error descriptor, propagated unwrapped.'),
    }
    method_outputs = {
        'ops': a('Array', '            load(new InflaterInputStream(file.read(bufferSize)), context);', 'Load/log/backup descriptor ops in Java order.'),
        'file': a('String', '            load(new InflaterInputStream(file.read(bufferSize)), context);', 'Primary file path descriptor.'),
        'backup_file': a('String', '            Fi backup = file.sibling(file.name() + "-backup." + file.extension());', 'Backup sibling path built in GD.'),
        'used_backup': a('bool', '            if(backup.exists()){', 'True when the backup load runs.'),
        'error': a('String', '                throw new SaveException(e.getCause());', 'Final error descriptor; empty on success.'),
        'cause': a('String', '                throw new SaveException(e.getCause());', 'Cause descriptor on the no-backup rethrow.'),
        'thrown': a('bool', '        }catch(SaveException e){', 'True when an error propagates.'),
        'completed': a('bool', '            load(new InflaterInputStream(file.read(bufferSize)), context);', 'True when a load completes.'),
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
        ('N2781', OWNER, 'source_save_io_load_file_context_state', JAVA_FILE, 'mindustry.io.SaveIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SaveIO.load(Fi, WorldContext) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SaveIO.load(Fi, WorldContext) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2781', {})
    source_symbols.upsert_source_slice(GODOT, 'N2781', dict(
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
