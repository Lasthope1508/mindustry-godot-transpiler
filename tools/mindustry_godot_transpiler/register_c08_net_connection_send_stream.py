"""
NetConnection.sendStream(Streamable) register (N2901, C8-46 SLOT-C4, canonical-only).

Stream descriptor frame: the real sendStream body behind the sendStreamAsync/sendStream(Streamable,ByteArrayOutputStream) delegates ported in N2694 (N2694 owns the delegates; no owned line re-claimed). StreamBegin total from available(), type from Net.getPacketId, send(begin,true) before cid = begin.id, then chunks of at most maxTcpSize (1100) bytes until available() is 0; an empty stream still sends the begin. IOException is wrapped in RuntimeException after any chunks already sent. Distinct from ArcConnection.sendStream (N2900, other class).
FREE-check at HEAD e11a4451: java_method exact 0-hit for both methods (prefix NetConnection.kick(/sendStream( hits only the N2694 overload bundle, not shorthand-credit: the private kick body and sendStream(Streamable) body were never ported, GD symbols absent), characteristic body literals 0-hit in exact_exprs except owned generic try{/}else{ lines not re-claimed, registry stem boundary and GD symbol 0-hit, planned files absent, N2901 free, ledger 2364 / registry 23791 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/NetConnection.java'
PROOF = '/root/C08NetConnectionSendStreamProof'
OWNER = 'SourceNetState.source_net_connection_send_stream_state'
PREFIX = 'source_net_connection_send_stream_state'
TESTS = ['test_c08_net_connection_send_stream_registration', 'test_all_c08_net_connection_send_stream_input_evidence_is_exact', 'test_net_connection_send_stream_state', 'test_reference_graph_and_actual_c08_net_connection_send_stream']
SLICE_SOURCES = ['core/src/mindustry/net/NetConnection.java']
EXACT_EXPRS = ['    public void sendStream(Streamable stream){', '            int cid;', '            StreamBegin begin = new StreamBegin();', '            begin.total = stream.stream.available();', '            begin.type = Net.getPacketId(stream);', '            send(begin, true);', '            cid = begin.id;', '            while(stream.stream.available() > 0){', '                byte[] bytes = new byte[Math.min(maxTcpSize, stream.stream.available())];', '                stream.stream.read(bytes);', '                StreamChunk chunk = new StreamChunk();', '                chunk.id = cid;', '                chunk.data = bytes;', '                send(chunk, true);', '        }catch(IOException e){', '            throw new RuntimeException(e);']
JAVA_METHOD = 'NetConnection.sendStream(Streamable)'
JAVA_CLASS = 'mindustry.net.NetConnection'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['NetConnection.sendStream(Streamable) Windows Godot proof -- debt in GOAL.md section 5: the N2901 proof runs headless on Linux here and waits for a Windows Godot run.', 'Stream descriptor frame: N2694 owns the sendStreamAsync and sendStream(Streamable,ByteArrayOutputStream) delegates; this slice ports the body they delegate to. Descriptor assumes full reads (ByteArrayInputStream in practice); fail_after_chunks models an IOException on a later read, chunks already sent stay sent.', 'Generic owned line not re-claimed: try{ (owned by earlier slices).', 'FREE-check at HEAD e11a4451: java_method exact 0-hit for both methods (prefix NetConnection.kick(/sendStream( hits only the N2694 overload bundle, not shorthand-credit: the private kick body and sendStream(Streamable) body were never ported, GD symbols absent), characteristic body literals 0-hit in exact_exprs except owned generic try{/}else{ lines not re-claimed, registry stem boundary and GD symbol 0-hit, planned files absent, N2901 free, ledger 2364 / registry 23791 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'stream': a('Variant', '    public void sendStream(Streamable stream){', 'Streamable descriptor.'),
        'data': a('PackedByteArray', '                stream.stream.read(bytes);', 'Stream bytes read in maxTcpSize chunks.'),
        'packet_id': a('int', '            begin.type = Net.getPacketId(stream);', 'Net.getPacketId(stream) result for begin.type.'),
        'begin_id': a('int', '            cid = begin.id;', 'begin.id assigned during send(begin, true).'),
        'fail_after_chunks': a('int', '        }catch(IOException e){', 'Chunks sent before an IOException on read; -1 never.'),
    }
    method_outputs = {
        'ops': a('Array', '            send(begin, true);', 'Begin and chunk send ops in Java order.'),
        'begin_total': a('int', '            begin.total = stream.stream.available();', 'StreamBegin.total.'),
        'begin_type': a('int', '            begin.type = Net.getPacketId(stream);', 'StreamBegin.type.'),
        'stream_id': a('int', '            cid = begin.id;', 'Id read after send(begin), stamped on chunks.'),
        'chunk_count': a('int', '                StreamChunk chunk = new StreamChunk();', 'StreamChunk count actually sent.'),
        'error': a('Variant', '            throw new RuntimeException(e);', 'Wrapped IOException descriptor or null.'),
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
        ('N2901', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2901', {})
    source_symbols.upsert_source_slice(GODOT, 'N2901', dict(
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
