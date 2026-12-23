"""ArcNetProvider.PacketSerializer.writeFramework(ByteBuffer,FrameworkMessage) register (N2894, C8-45 SLOT-C1, canonical-only).

Stream descriptor (F1 precedent, continuing N2891): type byte 0 ping with int id and reply byte 1/0, 1 discover host, 2 keep alive, 3 register UDP / 4 register TCP with int connectionID. The -2 framework prefix is written by the caller write(), not here. Asymmetry vs readFramework: an unrecognized FrameworkMessage subclass (or null) falls through every instanceof branch and writes nothing silently, while the reader throws on an unknown id.
FREE-check at HEAD 596a7456: ledger 2357 / registry 23648 before slice, N2894 free in ledger/git log/GOAL.md/registry, planned files absent, GD symbol 0-hit, java_method exact/prefix/bare 0-hit, body literals 0-hit in exact_exprs except generic closing-brace and else lines (owned by many slices, not re-claimed). Canonical-only (net/ source, no /type/), mirror contracts untouched (127). GD home SourceNetState, inserted after PacketSerializer.write in Java order (536/554 after 485).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/ArcNetProvider.java'
PROOF = '/root/C08ArcNetProviderPacketSerializerWriteFrameworkProof'
OWNER = 'SourceNetState.source_arc_net_provider_packet_serializer_write_framework_state'
PREFIX = 'source_arc_net_provider_packet_serializer_write_framework_state'
TESTS = ['test_c08_arc_net_provider_packet_serializer_write_framework_registration', 'test_all_c08_arc_net_provider_packet_serializer_write_framework_input_evidence_is_exact', 'test_arc_net_provider_packet_serializer_write_framework_state', 'test_reference_graph_and_actual_c08_arc_net_provider_packet_serializer_write_framework']
SLICE_SOURCES = ['core/src/mindustry/net/ArcNetProvider.java']
EXACT_EXPRS = ['        public void writeFramework(ByteBuffer buffer, FrameworkMessage message){', '            if(message instanceof Ping p){', '                buffer.put((byte)0);', '                buffer.putInt(p.id);', '                buffer.put(p.isReply ? 1 : (byte)0);', '            }else if(message instanceof DiscoverHost){', '                buffer.put((byte)1);', '            }else if(message instanceof KeepAlive){', '                buffer.put((byte)2);', '            }else if(message instanceof RegisterUDP p){', '                buffer.put((byte)3);', '                buffer.putInt(p.connectionID);', '            }else if(message instanceof RegisterTCP p){', '                buffer.put((byte)4);']
JAVA_METHOD = 'ArcNetProvider.PacketSerializer.writeFramework(ByteBuffer,FrameworkMessage)'
JAVA_CLASS = 'mindustry.net.ArcNetProvider.PacketSerializer'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['ArcNetProvider.PacketSerializer.writeFramework(ByteBuffer,FrameworkMessage) Windows Godot proof -- debt in GOAL.md section 5: the N2894 proof runs headless on Linux here and waits for a Windows Godot run.', 'Stream descriptor (F1 precedent): ping type 0 + putInt id + reply byte (1 if isReply else 0); discover host 1; keep alive 2; register UDP 3 / TCP 4 + putInt connectionID (the shared putInt connectionID line is claimed once for both legs). Unknown kind/null writes nothing and does not throw -- asymmetric with readFramework unknown-id RuntimeException. The -2 prefix belongs to caller write() (N2891), not re-claimed. Generic closing-brace lines already exact-owned elsewhere, not re-claimed.', 'FREE-check at HEAD 596a7456: ledger 2357 / registry 23648 before slice, N2894 free in ledger/git log/GOAL.md/registry, planned files absent, GD symbol 0-hit, java_method exact/prefix/bare 0-hit, body literals 0-hit in exact_exprs except generic closing-brace and else lines (owned by many slices, not re-claimed). Canonical-only (net/ source, no /type/), mirror contracts untouched (127). GD home SourceNetState, inserted after PacketSerializer.write in Java order (536/554 after 485).']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'kind': a('String', '            if(message instanceof Ping p){', 'Message kind: ping, discover_host, keep_alive, register_udp, register_tcp, other, or null.'),
        'ping_id': a('int', '                buffer.putInt(p.id);', 'Ping.id written as int.'),
        'is_reply': a('bool', '                buffer.put(p.isReply ? 1 : (byte)0);', 'Ping.isReply written as byte 1 or 0.'),
        'connection_id': a('int', '                buffer.putInt(p.connectionID);', 'RegisterUDP/RegisterTCP connectionID written as int.'),
        'buffer_position': a('int', '        public void writeFramework(ByteBuffer buffer, FrameworkMessage message){', 'Buffer position at entry.'),
        'throw_at': a('int', '                buffer.putInt(p.id);', 'Descriptor throw leg index; -1 = no throw.'),
        'throw_error': a('String', '                buffer.putInt(p.id);', 'Error name when throw_at leg throws (buffer overflow).'),
    }
    method_outputs = {
        'ops': a('Array', '        public void writeFramework(ByteBuffer buffer, FrameworkMessage message){', 'Write ops in exact Java order.'),
        'error': a('Variant', '                buffer.putInt(p.id);', 'Thrown error descriptor, or null.'),
        'written': a('Variant', '                buffer.put((byte)0);', 'Bytes written, or null when thrown.'),
        'final_position': a('Variant', '        public void writeFramework(ByteBuffer buffer, FrameworkMessage message){', 'Buffer position after the call, or null when thrown.'),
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
        ('N2894', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2894', {})
    source_symbols.upsert_source_slice(GODOT, 'N2894', dict(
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
