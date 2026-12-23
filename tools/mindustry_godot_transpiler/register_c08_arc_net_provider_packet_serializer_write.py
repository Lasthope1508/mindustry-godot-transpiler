"""ArcNetProvider.PacketSerializer.write(ByteBuffer,Object) register (N2891, C8-44 SLOT-C2, canonical-only).

Stream descriptor (F1 precedent): raw ByteBuffer passes through; FrameworkMessage gets -2 prefix then writeFramework (callee result, body deferred); non-Packet throws RuntimeException; unknown packet id ArcRuntimeException from getPacketId callee; packet writes id byte, body to temp, short length, direct bytes when length < 36 or StreamChunk, else compression byte 1 plus compressed data advancing by written. Short length wraps negative over 32767 body bytes and still takes the direct branch, throwing on the copy. debug=false branches dead.
FREE-check at HEAD fe6db27d: ledger 2354 / registry 23564 before slice, N2891 free in ledger/git log/GOAL.md/registry, planned files absent, GD symbol 0-hit, java_method exact/prefix/bare 0-hit, body literals 0-hit in exact_exprs except generic @Override (owned by many slices, not re-claimed). Canonical-only (net/ source, no /type/), mirror contracts untouched (127). GD home SourceNetState, inserted after getConnections in Java order (PacketSerializer at 423).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/ArcNetProvider.java'
PROOF = '/root/C08ArcNetProviderPacketSerializerWriteProof'
OWNER = 'SourceNetState.source_arc_net_provider_packet_serializer_write_state'
PREFIX = 'source_arc_net_provider_packet_serializer_write_state'
TESTS = ['test_c08_arc_net_provider_packet_serializer_write_registration', 'test_all_c08_arc_net_provider_packet_serializer_write_input_evidence_is_exact', 'test_arc_net_provider_packet_serializer_write_state', 'test_reference_graph_and_actual_c08_arc_net_provider_packet_serializer_write']
SLICE_SOURCES = ['core/src/mindustry/net/ArcNetProvider.java']
EXACT_EXPRS = ['        public void write(ByteBuffer byteBuffer, Object o){', '            //write raw buffer', '            if(o instanceof ByteBuffer raw){', '                byteBuffer.put(raw);', '            }else if(o instanceof FrameworkMessage msg){', '                byteBuffer.put((byte)-2); //code for framework message', '                writeFramework(byteBuffer, msg);', '                if(!(o instanceof Packet pack)) throw new RuntimeException("All sent objects must extend Packet! Class: " + o.getClass());', '                byte id = Net.getPacketId(pack);', '                byteBuffer.put(id);', '                var temp = decompressBuffer.get();', '                temp.limit(temp.capacity());', '                pack.write(writes.get());', '                short length = (short)temp.position();', '                //write length, uncompressed', '                byteBuffer.putShort(length);', "                //don't bother with small packets", '                if(length < 36 || pack instanceof StreamChunk){', '                    //write direct contents...', '                    byteBuffer.put((byte)0); //0 = no compression', '                    byteBuffer.put(temp.array(), 0, length);', '                    byteBuffer.put((byte)1); //1 = compression', '                    //write compressed data; this does not modify position!', '                    int written = compressor.compress(temp, 0, temp.position(), byteBuffer, byteBuffer.position(), byteBuffer.remaining());', '                    //skip to indicate the written, compressed data', '                    byteBuffer.position(byteBuffer.position() + written);']
JAVA_METHOD = 'ArcNetProvider.PacketSerializer.write(ByteBuffer,Object)'
JAVA_CLASS = 'mindustry.net.ArcNetProvider.PacketSerializer'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['ArcNetProvider.PacketSerializer.write(ByteBuffer,Object) Windows Godot proof -- debt in GOAL.md section 5: the N2891 proof runs headless on Linux here and waits for a Windows Godot run.', 'Stream descriptor (F1 precedent): raw passthrough; framework -2 prefix + writeFramework callee-result (body not ported here, later slice); non-Packet RuntimeException; unknown id ArcRuntimeException callee; id byte, pack.write temp, (short)length, direct when length < 36 or StreamChunk else compression byte 1 + compress advancing by written. Length wraps negative past 32767 and direct copy throws. debug=false compile-time constant branches dead. Generic @Override and temp.position(0) lines not re-claimed (latter claimed by read register of this slice).', 'FREE-check at HEAD fe6db27d: ledger 2354 / registry 23564 before slice, N2891 free in ledger/git log/GOAL.md/registry, planned files absent, GD symbol 0-hit, java_method exact/prefix/bare 0-hit, body literals 0-hit in exact_exprs except generic @Override (owned by many slices, not re-claimed). Canonical-only (net/ source, no /type/), mirror contracts untouched (127). GD home SourceNetState, inserted after getConnections in Java order (PacketSerializer at 423).']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'kind': a('String', '            if(o instanceof ByteBuffer raw){', 'Object kind: raw, framework, packet, or other.'),
        'raw': a('Variant', '                byteBuffer.put(raw);', 'Raw ByteBuffer descriptor passed through.'),
        'raw_remaining': a('int', '                byteBuffer.put(raw);', 'Raw buffer remaining bytes written.'),
        'msg': a('Variant', '                writeFramework(byteBuffer, msg);', 'FrameworkMessage descriptor for writeFramework callee.'),
        'framework_written': a('int', '                writeFramework(byteBuffer, msg);', 'Bytes writeFramework callee wrote.'),
        'pack': a('Variant', '                pack.write(writes.get());', 'Packet descriptor written into temp buffer.'),
        'pack_class': a('String', '                if(!(o instanceof Packet pack)) throw new RuntimeException("All sent objects must extend Packet! Class: " + o.getClass());', 'o.getClass() for error messages.'),
        'packet_id': a('int', '                byte id = Net.getPacketId(pack);', 'Precomputed Net.getPacketId(pack); -1 when unknown.'),
        'temp_position': a('int', '                short length = (short)temp.position();', 'Temp position after pack.write; cast to short for length.'),
        'is_stream_chunk': a('bool', '                if(length < 36 || pack instanceof StreamChunk){', 'pack instanceof StreamChunk forces direct write.'),
        'compressed_written': a('int', '                    int written = compressor.compress(temp, 0, temp.position(), byteBuffer, byteBuffer.position(), byteBuffer.remaining());', 'Bytes compressor callee wrote.'),
        'buffer_position': a('int', '                    byteBuffer.position(byteBuffer.position() + written);', 'byteBuffer position at entry.'),
        'throw_at': a('int', '                    int written = compressor.compress(temp, 0, temp.position(), byteBuffer, byteBuffer.position(), byteBuffer.remaining());', 'Descriptor throw leg index; -1 = no throw.'),
        'throw_error': a('String', '                    int written = compressor.compress(temp, 0, temp.position(), byteBuffer, byteBuffer.position(), byteBuffer.remaining());', 'Error name when throw_at leg throws.'),
    }
    method_outputs = {
        'ops': a('Array', '        public void write(ByteBuffer byteBuffer, Object o){', 'Write ops in exact Java order.'),
        'error': a('Variant', '                if(!(o instanceof Packet pack)) throw new RuntimeException("All sent objects must extend Packet! Class: " + o.getClass());', 'Thrown error descriptor, or null.'),
        'final_position': a('Variant', '                    byteBuffer.position(byteBuffer.position() + written);', 'byteBuffer position after the call, or null when thrown.'),
        'length': a('Variant', '                short length = (short)temp.position();', 'Short-wrapped length, or null for raw/framework/other.'),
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
        ('N2891', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2891', {})
    source_symbols.upsert_source_slice(GODOT, 'N2891', dict(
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
