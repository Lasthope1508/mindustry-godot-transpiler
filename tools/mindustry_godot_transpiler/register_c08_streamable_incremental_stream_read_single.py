"""Streamable.IncrementalStream.read() register (N2908, C8-48 SLOT-C2, canonical-only).

Delegate frame: read(singleByte,0,1) via the read_bytes state function registered in this slice; -1 stays -1 with singleByte untouched, otherwise unsigned & 0xFF and singleByte overwritten; exceptions and blocked take propagate.
FREE-check at HEAD c70d1992: java_method exact/prefix 0-hit for both read overloads (IncrementalStream owners only N2902 add/finish/close, different names), characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (@Override owned by N2545/N2546/N2828/N2842/N2850; return 0; generic), registry stem boundary and GD symbol 0-hit, planned files absent, N2908 free in ledger/GOAL/registry/git log, ledger 2371 / registry 24043 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/Streamable.java'
PROOF = '/root/C08StreamableIncrementalStreamReadSingleProof'
OWNER = 'SourceNetState.source_streamable_incremental_stream_read_single_state'
PREFIX = 'source_streamable_incremental_stream_read_single_state'
TESTS = ['test_c08_streamable_incremental_stream_read_single_registration', 'test_all_c08_streamable_incremental_stream_read_single_input_evidence_is_exact', 'test_streamable_incremental_stream_read_single_state', 'test_reference_graph_and_actual_c08_streamable_incremental_stream_read_single']
SLICE_SOURCES = ['core/src/mindustry/net/Streamable.java']
EXACT_EXPRS = ['        public int read() throws IOException{', '            int result = read(singleByte, 0, 1);', '            return result == -1 ? -1 : (singleByte[0] & 0xFF);']
JAVA_METHOD = 'Streamable.IncrementalStream.read()'
JAVA_CLASS = 'mindustry.net.Streamable.IncrementalStream'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Streamable.IncrementalStream.read() Windows Godot proof -- debt in GOAL.md section 5: the N2908 proof runs headless on Linux here and waits for a Windows Godot run.', 'Delegate descriptor frame over read(byte[],int,int) in this slice; single_byte is the shared field contents. Owned generic line not re-claimed: @Override (owned by N2545 et al.). Closes Streamable: getPriority/allow/incremental, StreamBuilder and IncrementalStream add/finish/close were ported earlier (N2867/N2902).', 'FREE-check at HEAD c70d1992: java_method exact/prefix 0-hit for both read overloads (IncrementalStream owners only N2902 add/finish/close, different names), characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (@Override owned by N2545/N2546/N2828/N2842/N2850; return 0; generic), registry stem boundary and GD symbol 0-hit, planned files absent, N2908 free in ledger/GOAL/registry/git log, ledger 2371 / registry 24043 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'is_closed': a('bool', '            if(isClosed) throw new ClosedChannelException();', 'isClosed flag passed to the delegate read; closed throws before any copy.'),
        'is_finished': a('bool', '                        if(isFinished) return -1;', 'isFinished flag passed to the delegate; finished signal is EOF -1.'),
        'current_buffer': a('Variant', '            if(currentBuffer == null || currentOffset >= currentBuffer.length){', 'Current chunk, null, or the closed_signal token, as in the delegate frame.'),
        'current_offset': a('int', '            if(currentBuffer == null || currentOffset >= currentBuffer.length){', 'Read offset into current_buffer.'),
        'queue': a('Array', '                    currentBuffer = queue.take();', 'Blocking queue contents: chunks or the closed_signal token; input never mutated.'),
        'take_interrupted': a('bool', '                }catch(InterruptedException e){', 'Models InterruptedException from the delegate queue.take, wrapped in IOException.'),
        'single_byte': a('PackedByteArray', '            int result = read(singleByte, 0, 1);', 'Shared one-byte field contents before the read; overwritten on success, kept on EOF/throw/blocked.'),
    }
    method_outputs = {
        'result': a('Variant', '            return result == -1 ? -1 : (singleByte[0] & 0xFF);', 'Unsigned byte 0-255 via & 0xFF, -1 on finished EOF, null on throw or blocked take.'),
        'error': a('Variant', '                        throw new ClosedChannelException();', 'Delegate exception name propagated unchanged, or null.'),
        'single_byte': a('PackedByteArray', '            int result = read(singleByte, 0, 1);', 'singleByte after the read: overwritten with the byte read, unchanged otherwise.'),
        'current_buffer': a('Variant', '                    currentBuffer = queue.take();', 'Buffer after the delegate read.'),
        'current_offset': a('int', '            currentOffset += bytesToCopy;', 'Offset after the delegate copy; reset by a take, kept on interrupted/blocked.'),
        'queue': a('Array', '                        queue.add(closedSignal);', 'Queue after the delegate read; signal requeued at the tail.'),
        'ops': a('Array', '            System.arraycopy(currentBuffer, currentOffset, b, off, bytesToCopy);', 'Delegate ops in order: queue_take, requeue_closed_signal, arraycopy.'),
        'blocked': a('bool', '                    currentBuffer = queue.take();', 'True when the delegate take would block on an empty queue.'),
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
