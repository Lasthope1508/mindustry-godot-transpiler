"""
ArcNetProvider.ArcConnection.sendStream(Streamable) register (N2900, C8-46 SLOT-C3, canonical-only).

Stream descriptor frame: InputStreamSender listener with 1024 chunk size, start() builds StreamBegin with total from stream.available() and type from Net.getPacketId, sendTCP(begin) before reading begin.id, next() wraps each byte array in a StreamChunk carrying that id. InputStreamSender/StreamBegin/StreamChunk bodies are callee descriptors, not ported here. Distinct from NetConnection.sendStream (SLOT-C4, other class).
FREE-check at HEAD ff84a02b: java_method exact/prefix 0-hit (bare sendStream/send only other classes N2694/N2897), body literals 0-hit in exact_exprs except owned generic lines not re-claimed, registry stem and GD symbol 0-hit, planned files absent, N2900 free, ledger 2363 / registry 23768 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127. GD home SourceNetState.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/ArcNetProvider.java'
PROOF = '/root/C08ArcNetProviderArcConnectionSendStreamProof'
OWNER = 'SourceNetState.source_arc_net_provider_arc_connection_send_stream_state'
PREFIX = 'source_arc_net_provider_arc_connection_send_stream_state'
TESTS = ['test_c08_arc_net_provider_arc_connection_send_stream_registration', 'test_all_c08_arc_net_provider_arc_connection_send_stream_input_evidence_is_exact', 'test_arc_net_provider_arc_connection_send_stream_state', 'test_reference_graph_and_actual_c08_arc_net_provider_arc_connection_send_stream']
SLICE_SOURCES = ['core/src/mindustry/net/ArcNetProvider.java']
EXACT_EXPRS = ['        public void sendStream(Streamable stream){', '            connection.addListener(new InputStreamSender(stream.stream, 1024){', '                int id;', '                protected void start(){', '                    StreamBegin begin = new StreamBegin();', '                    begin.total = stream.stream.available();', '                    begin.type = Net.getPacketId(stream);', '                    connection.sendTCP(begin);', '                    id = begin.id;', '                protected Object next(byte[] bytes){', '                    StreamChunk chunk = new StreamChunk();', '                    chunk.id = id;', '                    chunk.data = bytes;', '                    return chunk; //wrap the byte[] with an object so the receiving side knows how to handle it.']
JAVA_METHOD = 'ArcNetProvider.ArcConnection.sendStream(Streamable)'
JAVA_CLASS = 'mindustry.net.ArcNetProvider.ArcConnection'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['ArcNetProvider.ArcConnection.sendStream(Streamable) Windows Godot proof -- debt in GOAL.md section 5: the N2900 proof runs headless on Linux here and waits for a Windows Godot run.', 'Stream descriptor frame: InputStreamSender chunking and StreamBegin/StreamChunk packet bodies are callee descriptors, not ported here; begin.id is read only after sendTCP(begin), so chunks carry the id assigned during that send.', 'FREE-check at HEAD ff84a02b: java_method exact/prefix 0-hit (bare sendStream/send only other classes N2694/N2897), body literals 0-hit in exact_exprs except owned generic lines not re-claimed, registry stem and GD symbol 0-hit, planned files absent, N2900 free, ledger 2363 / registry 23768 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'stream': a('Variant', '        public void sendStream(Streamable stream){', 'Streamable descriptor.'),
        'available': a('int', '                    begin.total = stream.stream.available();', 'stream.available() result for begin.total.'),
        'packet_id': a('int', '                    begin.type = Net.getPacketId(stream);', 'Net.getPacketId(stream) result for begin.type.'),
        'begin_id': a('int', '                    id = begin.id;', 'begin.id assigned during sendTCP(begin).'),
        'chunks': a('Array', '                protected Object next(byte[] bytes){', 'Byte arrays handed to next() by the sender.'),
    }
    method_outputs = {
        'ops': a('Array', '            connection.addListener(new InputStreamSender(stream.stream, 1024){', 'Listener, begin and chunk ops in Java order.'),
        'listener_chunk_size': a('int', '            connection.addListener(new InputStreamSender(stream.stream, 1024){', 'InputStreamSender chunk size 1024.'),
        'begin_total': a('int', '                    begin.total = stream.stream.available();', 'StreamBegin.total.'),
        'begin_type': a('int', '                    begin.type = Net.getPacketId(stream);', 'StreamBegin.type.'),
        'stream_id': a('int', '                    id = begin.id;', 'Id read after sendTCP(begin), stamped on chunks.'),
        'chunk_count': a('int', '                    StreamChunk chunk = new StreamChunk();', 'StreamChunk count produced.'),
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
        ('N2900', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2900', {})
    source_symbols.upsert_source_slice(GODOT, 'N2900', dict(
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
