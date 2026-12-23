"""ArcNetProvider.PacketSerializer.read(ByteBuffer) register (N2891, C8-44 SLOT-C2, canonical-only).

Stream descriptor (F1 precedent): zero limit returns null; id -2 delegates to readFramework (callee result, body deferred to its own slice); otherwise Net.newPacket(id) (unknown id NPEs), endpoint allow check throws RuntimeException, unsigned-masked short length, compression byte 0 copies raw and advances only by bytes packet.read consumed, any nonzero byte decompresses and advances to limit. debug is a compile-time false constant: its branches are dead, no ops.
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
PROOF = '/root/C08ArcNetProviderPacketSerializerReadProof'
OWNER = 'SourceNetState.source_arc_net_provider_packet_serializer_read_state'
PREFIX = 'source_arc_net_provider_packet_serializer_read_state'
TESTS = ['test_c08_arc_net_provider_packet_serializer_read_registration', 'test_all_c08_arc_net_provider_packet_serializer_read_input_evidence_is_exact', 'test_arc_net_provider_packet_serializer_read_state', 'test_reference_graph_and_actual_c08_arc_net_provider_packet_serializer_read']
SLICE_SOURCES = ['core/src/mindustry/net/ArcNetProvider.java']
EXACT_EXPRS = ['        public Object read(ByteBuffer byteBuffer){', '            //fixes invalid 0-length packets on some servers', '            if(byteBuffer.limit() == 0) return null;', '            byte id = byteBuffer.get();', '            if(id == -2){', '                return readFramework(byteBuffer);', '                //read length int, followed by compressed lz4 data', '                Packet packet = Net.newPacket(id);', '                if(!packet.allow(net.server())) throw new RuntimeException("Invalid packet type for endpoint: " + packet.getClass());', '                var buffer = decompressBuffer.get();', '                int length = byteBuffer.getShort() & 0xffff;', '                byte compression = byteBuffer.get();', '                //no compression, copy over buffer', '                if(compression == 0){', '                    buffer.position(0).limit(length);', '                    buffer.put(byteBuffer.array(), byteBuffer.position(), length);', '                    buffer.position(0);', '                    packet.read(reads.get(), length);', '                    //move read packets forward', '                    byteBuffer.position(byteBuffer.position() + buffer.position());', '                    //decompress otherwise', '                    int compressedLength = byteBuffer.limit() - byteBuffer.position();', '                    decompressor.decompress(byteBuffer, byteBuffer.position(), compressedLength, buffer, 0, length);', '                    buffer.limit(length);', '                    //move buffer forward based on bytes read by decompressor', '                    byteBuffer.position(byteBuffer.position() + compressedLength);', '                return packet;']
JAVA_METHOD = 'ArcNetProvider.PacketSerializer.read(ByteBuffer)'
JAVA_CLASS = 'mindustry.net.ArcNetProvider.PacketSerializer'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['ArcNetProvider.PacketSerializer.read(ByteBuffer) Windows Godot proof -- debt in GOAL.md section 5: the N2891 proof runs headless on Linux here and waits for a Windows Godot run.', 'Stream descriptor (F1 precedent): zero limit null; id -2 readFramework callee-result (readFramework body not ported here, later slice); newPacket unknown-id NPE; allow endpoint throw; length getShort & 0xffff unsigned; compression 0 raw copy advancing by packet-read position only (short read leaves leftover bytes), nonzero decompress advancing to limit. debug=false compile-time constant branches dead. Generic @Override line already exact-owned elsewhere, not re-claimed.', 'FREE-check at HEAD fe6db27d: ledger 2354 / registry 23564 before slice, N2891 free in ledger/git log/GOAL.md/registry, planned files absent, GD symbol 0-hit, java_method exact/prefix/bare 0-hit, body literals 0-hit in exact_exprs except generic @Override (owned by many slices, not re-claimed). Canonical-only (net/ source, no /type/), mirror contracts untouched (127). GD home SourceNetState, inserted after getConnections in Java order (PacketSerializer at 423).']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'buffer_limit': a('int', '            if(byteBuffer.limit() == 0) return null;', 'byteBuffer.limit(); zero returns null.'),
        'buffer_position': a('int', '                    byteBuffer.position(byteBuffer.position() + buffer.position());', 'byteBuffer position at entry.'),
        'packet_id': a('int', '            byte id = byteBuffer.get();', 'Signed id byte; -2 is framework.'),
        'framework_result': a('Variant', '                return readFramework(byteBuffer);', 'Precomputed readFramework callee result.'),
        'packet': a('Variant', '                Packet packet = Net.newPacket(id);', 'Packet descriptor from Net.newPacket(id); null when id unknown.'),
        'packet_class': a('String', '                if(!packet.allow(net.server())) throw new RuntimeException("Invalid packet type for endpoint: " + packet.getClass());', 'packet.getClass() for the endpoint error.'),
        'allow': a('bool', '                if(!packet.allow(net.server())) throw new RuntimeException("Invalid packet type for endpoint: " + packet.getClass());', 'Precomputed packet.allow(net.server()).'),
        'is_server': a('bool', '                if(!packet.allow(net.server())) throw new RuntimeException("Invalid packet type for endpoint: " + packet.getClass());', 'net.server() passed to allow.'),
        'length_short': a('int', '                int length = byteBuffer.getShort() & 0xffff;', 'Signed short length before unsigned mask.'),
        'compression': a('int', '                byte compression = byteBuffer.get();', 'Compression byte; 0 raw, nonzero decompress.'),
        'packet_read_position': a('int', '                    byteBuffer.position(byteBuffer.position() + buffer.position());', 'Temp buffer position after packet.read.'),
        'throw_at': a('int', '                    decompressor.decompress(byteBuffer, byteBuffer.position(), compressedLength, buffer, 0, length);', 'Descriptor throw leg index; -1 = no throw.'),
        'throw_error': a('String', '                    decompressor.decompress(byteBuffer, byteBuffer.position(), compressedLength, buffer, 0, length);', 'Error name when throw_at leg throws.'),
    }
    method_outputs = {
        'ops': a('Array', '        public Object read(ByteBuffer byteBuffer){', 'Read ops in exact Java order.'),
        'result': a('Variant', '                return packet;', 'Packet, framework result, or null.'),
        'error': a('Variant', '                if(!packet.allow(net.server())) throw new RuntimeException("Invalid packet type for endpoint: " + packet.getClass());', 'Thrown error descriptor, or null.'),
        'final_position': a('Variant', '                    byteBuffer.position(byteBuffer.position() + compressedLength);', 'byteBuffer position after the call, or null when unknown/thrown.'),
        'length': a('Variant', '                int length = byteBuffer.getShort() & 0xffff;', 'Unsigned-masked length, or null before it is read.'),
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
