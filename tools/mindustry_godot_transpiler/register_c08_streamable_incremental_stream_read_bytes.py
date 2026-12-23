"""Streamable.IncrementalStream.read(byte[],int,int) register (N2908, C8-48 SLOT-C2, canonical-only).

Stream descriptor frame (F1 precedent, add/finish/close N2902): bounds before closed, len==0 returns 0, signal requeued at tail with finished -1 / unfinished ClosedChannelException repeating, copy capped at chunk boundary, interrupted take wrapped, empty-queue take modeled blocked. Queue entries are chunks or the closed_signal token finish/close enqueue.
FREE-check at HEAD c70d1992: java_method exact/prefix 0-hit for both read overloads (IncrementalStream owners only N2902 add/finish/close, different names), characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (@Override owned by N2545/N2546/N2828/N2842/N2850; return 0; generic), registry stem boundary and GD symbol 0-hit, planned files absent, N2908 free in ledger/GOAL/registry/git log, ledger 2371 / registry 24043 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/Streamable.java'
PROOF = '/root/C08StreamableIncrementalStreamReadBytesProof'
OWNER = 'SourceNetState.source_streamable_incremental_stream_read_bytes_state'
PREFIX = 'source_streamable_incremental_stream_read_bytes_state'
TESTS = ['test_c08_streamable_incremental_stream_read_bytes_registration', 'test_all_c08_streamable_incremental_stream_read_bytes_input_evidence_is_exact', 'test_streamable_incremental_stream_read_bytes_state', 'test_reference_graph_and_actual_c08_streamable_incremental_stream_read_bytes']
SLICE_SOURCES = ['core/src/mindustry/net/Streamable.java']
EXACT_EXPRS = ['        public int read(byte[] b, int off, int len) throws IOException{', '            if(off < 0 || len < 0 || len > b.length - off){', '                throw new IndexOutOfBoundsException();', '            }else if(len == 0){', '            if(isClosed) throw new ClosedChannelException();', '            if(currentBuffer == null || currentOffset >= currentBuffer.length){', '                    currentBuffer = queue.take();', '                    currentOffset = 0;', '                    if(currentBuffer == closedSignal){', '                        queue.add(closedSignal);', '                        if(isFinished) return -1;', '                        throw new ClosedChannelException();', '                }catch(InterruptedException e){', '                    throw new IOException(e);', '            int available = currentBuffer.length - currentOffset;', '            int bytesToCopy = Math.min(len, available);', '            System.arraycopy(currentBuffer, currentOffset, b, off, bytesToCopy);', '            currentOffset += bytesToCopy;', '            return bytesToCopy;']
JAVA_METHOD = 'Streamable.IncrementalStream.read(byte[],int,int)'
JAVA_CLASS = 'mindustry.net.Streamable.IncrementalStream'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Streamable.IncrementalStream.read(byte[],int,int) Windows Godot proof -- debt in GOAL.md section 5: the N2908 proof runs headless on Linux here and waits for a Windows Godot run.', 'Stream descriptor frame: queue.take modeled by queue input (head is take result), take_interrupted models InterruptedException, empty queue on take is blocked (Java blocks, proof never blocks). Owned generic lines not re-claimed: @Override (owned by N2545 et al.), return 0; generic. Closes Streamable with read() in this slice.', 'FREE-check at HEAD c70d1992: java_method exact/prefix 0-hit for both read overloads (IncrementalStream owners only N2902 add/finish/close, different names), characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (@Override owned by N2545/N2546/N2828/N2842/N2850; return 0; generic), registry stem boundary and GD symbol 0-hit, planned files absent, N2908 free in ledger/GOAL/registry/git log, ledger 2371 / registry 24043 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'b': a('Variant', '        public int read(byte[] b, int off, int len) throws IOException{', 'Destination byte array or null; null with non-negative off/len throws NPE at b.length.'),
        'off': a('int', '        public int read(byte[] b, int off, int len) throws IOException{', 'Destination offset; negative short-circuits before b.length.'),
        'len': a('int', '        public int read(byte[] b, int off, int len) throws IOException{', 'Max bytes to copy; negative short-circuits, zero returns 0 even when closed unless off is past the end.'),
        'is_closed': a('bool', '            if(isClosed) throw new ClosedChannelException();', 'isClosed flag; checked after bounds and len==0, throws even with buffer left.'),
        'is_finished': a('bool', '                        if(isFinished) return -1;', 'isFinished flag; signal take returns -1 when finished, throws ClosedChannelException otherwise.'),
        'current_buffer': a('Variant', '            if(currentBuffer == null || currentOffset >= currentBuffer.length){', 'Current chunk, null, or the closed_signal token left by a signal take.'),
        'current_offset': a('int', '            if(currentBuffer == null || currentOffset >= currentBuffer.length){', 'Read offset into current_buffer; take only when null or offset >= length.'),
        'queue': a('Array', '                    currentBuffer = queue.take();', 'Blocking queue contents: PackedByteArray chunks or the closed_signal token; input never mutated.'),
        'take_interrupted': a('bool', '                }catch(InterruptedException e){', 'Models InterruptedException from queue.take, wrapped in IOException with state kept.'),
    }
    method_outputs = {
        'result': a('Variant', '            return bytesToCopy;', 'Bytes copied (never crosses a chunk boundary), 0 for len==0, -1 on finished signal, null on throw or blocked take.'),
        'error': a('Variant', '                    throw new IOException(e);', 'Thrown exception name (IndexOutOfBounds/NullPointer/ClosedChannel/IOException: InterruptedException) or null.'),
        'b': a('Variant', '            System.arraycopy(currentBuffer, currentOffset, b, off, bytesToCopy);', 'Destination copy with bytes written at off; input b never mutated, unchanged on throw.'),
        'current_buffer': a('Variant', '                    currentBuffer = queue.take();', 'Buffer after read: taken chunk, closed_signal token after a signal take, or passthrough.'),
        'current_offset': a('int', '            currentOffset += bytesToCopy;', 'Offset after copy; reset to 0 by a take, kept on interrupted/blocked take.'),
        'queue': a('Array', '                        queue.add(closedSignal);', 'Queue after read; signal requeued at the tail so later reads repeat EOF/throw.'),
        'ops': a('Array', '            System.arraycopy(currentBuffer, currentOffset, b, off, bytesToCopy);', 'Ordered ops: queue_take, requeue_closed_signal, arraycopy with source offset, destination offset, count.'),
        'blocked': a('bool', '                    currentBuffer = queue.take();', 'True when a take is needed but the queue is empty: Java blocks in queue.take, descriptor reports blocked with no result.'),
        'b_length_evaluated': a('bool', '            if(off < 0 || len < 0 || len > b.length - off){', 'Whether the b.length leg evaluated: false when off or len is negative (short-circuit), true otherwise including null b.'),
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
        ('N2908', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2908', {})
    source_symbols.upsert_source_slice(GODOT, 'N2908', dict(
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
