"""BeControl.download(String,Fi,Intc,Floatc,Boolp,Runnable,Cons<Throwable>) register (N2910, C8-48 SLOT-X1, canonical-only).

Descriptor frame (private method, N2901 precedent): the body submits to mainExecutor, opens URL connection stream then dest writer, reports the content length, then loops read-then-cancel-check so a chunk read as cancel lands is dropped unwritten and uncounted while EOF short-circuits its cancel check; counter increments before the float32 progress report, which precedes the write; no finally, so throws leave streams open, an out-close throw skips in-close, and only a false final cancel check after both closes runs done; every throwable including a done throw routes to the error callback. FREE-check at HEAD 1ea46fad: java_method exact/prefix 0-hit for BeControl.showUpdateDialog() and BeControl.download( (siblings active/isUpdateAvailable N2630, init/checkUpdate N2909, different names -- no twin, no shorthand-credit), characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (if(!headless){ N2775; mainExecutor.submit(() -> { N2770/N2800; try/catch/brace/});/}else{/e.printStackTrace(); generic), registry stem boundary and GD symbol 0-hit, planned files absent, N2910 free in ledger/GOAL/registry/git log, ledger 2373 / registry 24137 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/BeControl.java'
PROOF = '/root/C08BeControlDownloadProof'
OWNER = 'SourceNetState.source_be_control_download_state'
PREFIX = 'source_be_control_download_state'
TESTS = ['test_c08_be_control_download_registration', 'test_all_c08_be_control_download_input_evidence_is_exact', 'test_be_control_download_state', 'test_reference_graph_and_actual_c08_be_control_download']
SLICE_SOURCES = ['core/src/mindustry/net/BeControl.java']
EXACT_EXPRS = ['    private void download(String furl, Fi dest, Intc length, Floatc progressor, Boolp canceled, Runnable done, Cons<Throwable> error){', '                HttpURLConnection con = (HttpURLConnection)new URL(furl).openConnection();', '                BufferedInputStream in = new BufferedInputStream(con.getInputStream());', '                OutputStream out = dest.write(false, 4096);', '                byte[] data = new byte[4096];', '                long size = con.getContentLength();', '                long counter = 0;', '                length.get((int)size);', '                while((x = in.read(data, 0, data.length)) >= 0 && !canceled.get()){', '                    counter += x;', '                    progressor.get((float)counter / (float)size);', '                    out.write(data, 0, x);', '                out.close();', '                in.close();', '                if(!canceled.get()) done.run();', '                error.get(e);']
JAVA_METHOD = 'BeControl.download(String,Fi,Intc,Floatc,Boolp,Runnable,Cons<Throwable>)'
JAVA_CLASS = 'mindustry.net.BeControl'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['BeControl.download(String,Fi,Intc,Floatc,Boolp,Runnable,Cons<Throwable>) Windows Godot proof -- debt in GOAL.md section 5: the N2910 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: open_error_stage models URL/openConnection/cast/getInputStream/dest.write throws; read_results are stream byte counts with a negative EOF, exhaustion without EOF is blocked (Java blocks in read); canceled_values are consumed per check with exhausted checks reading false; present flags model null callbacks (length/progressor/canceled/done/error NullPointerExceptions at their exact evaluation points). Owned generic lines not re-claimed: mainExecutor.submit(() -> { (N2770/N2800), try/catch/brace/}); generic.', 'Deviation from draft risk note: con.getContentLength() returns int in java.net.URLConnection, widened to long size, so (int)size is the identity and cannot overflow past 2GB; -1 is the unknown length and drives negative progress. Pinned from upstream BeControl.java:175-199.', 'FREE-check at HEAD 1ea46fad: java_method exact/prefix 0-hit for BeControl.showUpdateDialog() and BeControl.download( (siblings active/isUpdateAvailable N2630, init/checkUpdate N2909, different names -- no twin, no shorthand-credit), characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (if(!headless){ N2775; mainExecutor.submit(() -> { N2770/N2800; try/catch/brace/});/}else{/e.printStackTrace(); generic), registry stem boundary and GD symbol 0-hit, planned files absent, N2910 free in ledger/GOAL/registry/git log, ledger 2373 / registry 24137 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'furl': a('Variant', '                HttpURLConnection con = (HttpURLConnection)new URL(furl).openConnection();', 'Download URL string handed to new URL(furl); null/bad values surface via open_error_stage.'),
        'dest_path': a('String', '                OutputStream out = dest.write(false, 4096);', 'Dest Fi path opened with write(false, 4096) after the input stream.'),
        'open_error_stage': a('String', '                BufferedInputStream in = new BufferedInputStream(con.getInputStream());', 'Open throw stage: empty, url, open_connection, cast, input_stream, or dest_write; no finally closes anything.'),
        'open_error': a('Variant', '                HttpURLConnection con = (HttpURLConnection)new URL(furl).openConnection();', 'Throwable name thrown at the open stage, or null; routed to the error callback.'),
        'content_length': a('int', '                long size = con.getContentLength();', 'con.getContentLength() int widened to long size: -1 unknown, never above Integer.MAX_VALUE.'),
        'length_present': a('bool', '                length.get((int)size);', 'Whether the Intc length callback is non-null; null NullPointerExceptions after streams open, nothing closed.'),
        'length_throw_error': a('Variant', '                length.get((int)size);', 'Throwable name from the length callback, or null; no read and no close follow.'),
        'read_results': a('Array', '                while((x = in.read(data, 0, data.length)) >= 0 && !canceled.get()){', 'Stream read results in order: byte counts (0 allowed) and a negative EOF; exhaustion without EOF models a blocking read.'),
        'read_error_index': a('int', '                while((x = in.read(data, 0, data.length)) >= 0 && !canceled.get()){', 'Read iteration whose in.read throws, or -1; earlier writes stand, nothing is closed.'),
        'read_error': a('Variant', '            }catch(Throwable e){', 'Throwable name from the failing read, or null.'),
        'canceled_present': a('bool', '!canceled.get()', 'Whether the Boolp canceled callback is non-null; null NullPointerExceptions after the first non-EOF read, dropping that chunk.'),
        'canceled_values': a('Array', '                if(!canceled.get()) done.run();', 'Canceled callback values consumed per check: after each non-EOF read, then once more before done; exhausted checks read false.'),
        'canceled_throw_check_index': a('int', '!canceled.get()', 'Canceled check index that throws, or -1; the just-read chunk is dropped.'),
        'canceled_throw_error': a('Variant', '!canceled.get()', 'Throwable name from the canceled callback, or null.'),
        'progressor_present': a('bool', '                    progressor.get((float)counter / (float)size);', 'Whether the Floatc progressor is non-null; null NullPointerExceptions after counter increments, before write.'),
        'progressor_throw_index': a('int', '                    progressor.get((float)counter / (float)size);', 'Iteration whose progressor throws, or -1; counter already incremented, chunk not written.'),
        'progressor_throw_error': a('Variant', '                    progressor.get((float)counter / (float)size);', 'Throwable name from the progressor, or null.'),
        'write_throw_index': a('int', '                    out.write(data, 0, x);', 'Iteration whose out.write throws, or -1; progress already reported, chunk not counted written.'),
        'write_throw_error': a('Variant', '                    out.write(data, 0, x);', 'Throwable name from out.write, or null.'),
        'out_close_error': a('Variant', '                out.close();', 'Throwable name from out.close(), or null; in.close and done are skipped.'),
        'in_close_error': a('Variant', '                in.close();', 'Throwable name from in.close(), or null; done is skipped.'),
        'done_present': a('bool', '                if(!canceled.get()) done.run();', 'Whether the Runnable done is non-null; null NullPointerExceptions inside the try and routes to error.'),
        'done_throw_error': a('Variant', '                if(!canceled.get()) done.run();', 'Throwable name from done.run(), or null; error callback still fires after done.'),
        'error_present': a('bool', '                error.get(e);', 'Whether the Cons error callback is non-null; null NullPointerExceptions inside the catch, replacing delivery.'),
        'error_callback_throw_error': a('Variant', '                error.get(e);', 'Throwable name from the error callback itself, or null; propagates out of the submit runnable.'),
    }
    method_outputs = {
        'ops': a('Array', '        mainExecutor.submit(() -> {', 'Ordered ops: submit, open stages, length callback, read/cancel/progress/write loop, closes, done or error callback.'),
        'submitted': a('bool', '        mainExecutor.submit(() -> {', 'The body always runs via mainExecutor.submit; descriptor executes it inline.'),
        'size': a('Variant', '                long size = con.getContentLength();', 'size after getContentLength (int widened), or null when opening threw first.'),
        'length_value': a('Variant', '                length.get((int)size);', 'Value passed to length.get: (int)size, identical since getContentLength is already int; null when never reached.'),
        'counter': a('int', '                long counter = 0;', 'Counter after the loop: incremented before progressor/write, so progressor/write throws keep the chunk counted here but not written.'),
        'progress_values': a('Array', '                    progressor.get((float)counter / (float)size);', 'Float32 progress values reported before each write; size 0 yields Inf/NaN, size -1 yields negatives.'),
        'written_chunks': a('Array', '                    out.write(data, 0, x);', 'Chunk sizes successfully written, in order; cancel-dropped and throw chunks excluded.'),
        'total_written': a('int', '                    out.write(data, 0, x);', 'Sum of successfully written chunk sizes; a partial file remains on cancel/error.'),
        'reads_consumed': a('int', '                while((x = in.read(data, 0, data.length)) >= 0 && !canceled.get()){', 'Reads that returned a value, including the EOF read and cancel-dropped chunk.'),
        'canceled_checks': a('int', '                if(!canceled.get()) done.run();', 'Canceled evaluations: one per non-EOF read plus the final pre-done check; EOF short-circuits its check.'),
        'out_closed': a('bool', '                out.close();', 'Whether out.close() completed; false on any earlier throw or close throw.'),
        'in_closed': a('bool', '                in.close();', 'Whether in.close() completed; skipped when out.close throws.'),
        'done_called': a('bool', '                if(!canceled.get()) done.run();', 'Whether done.run() was invoked (only after both closes and a false final cancel check).'),
        'error_called': a('bool', '                error.get(e);', 'Whether the error callback was invoked with the caught throwable.'),
        'error': a('Variant', '            }catch(Throwable e){', 'Caught throwable name delivered to error, or null on done/cancel/blocked legs.'),
        'error_callback_error': a('Variant', '                error.get(e);', 'Throwable from the error callback itself (or NullPointerException when error is null), or null.'),
        'blocked': a('bool', '                while((x = in.read(data, 0, data.length)) >= 0 && !canceled.get()){', 'True when descriptor read_results exhaust without EOF/error/cancel: Java would block in read, streams stay open.'),
    }
    return method_inputs, method_outputs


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
        ('N2910', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2910', {})
    source_symbols.upsert_source_slice(GODOT, 'N2910', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), JAVA_CLASS),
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
