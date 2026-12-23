"""ArcNetProvider.PacketSerializer.readFramework(ByteBuffer) register (N2894, C8-45 SLOT-C1, canonical-only).

Stream descriptor (F1 precedent, continuing N2891): the -2 prefix was already consumed by caller read(). Id 0 ping (int id, isReply only when the byte is exactly 1), 1/2 return the FrameworkMessage.discoverHost / keepAlive singletons, 3/4 register UDP/TCP with int connectionID, any other id throws RuntimeException Unknown framework message after consuming that byte. Asymmetry vs writeFramework: unknown kinds write silently there but throw here.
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
PROOF = '/root/C08ArcNetProviderPacketSerializerReadFrameworkProof'
OWNER = 'SourceNetState.source_arc_net_provider_packet_serializer_read_framework_state'
PREFIX = 'source_arc_net_provider_packet_serializer_read_framework_state'
TESTS = ['test_c08_arc_net_provider_packet_serializer_read_framework_registration', 'test_all_c08_arc_net_provider_packet_serializer_read_framework_input_evidence_is_exact', 'test_arc_net_provider_packet_serializer_read_framework_state', 'test_reference_graph_and_actual_c08_arc_net_provider_packet_serializer_read_framework']
SLICE_SOURCES = ['core/src/mindustry/net/ArcNetProvider.java']
EXACT_EXPRS = ['        public FrameworkMessage readFramework(ByteBuffer buffer){', '            byte id = buffer.get();', '            if(id == 0){', '                Ping p = new Ping();', '                p.id = buffer.getInt();', '                p.isReply = buffer.get() == 1;', '                return p;', '            }else if(id == 1){', '                return FrameworkMessage.discoverHost;', '            }else if(id == 2){', '                return FrameworkMessage.keepAlive;', '            }else if(id == 3){', '                RegisterUDP p = new RegisterUDP();', '                p.connectionID = buffer.getInt();', '            }else if(id == 4){', '                RegisterTCP p = new RegisterTCP();', '                throw new RuntimeException("Unknown framework message!");']
JAVA_METHOD = 'ArcNetProvider.PacketSerializer.readFramework(ByteBuffer)'
JAVA_CLASS = 'mindustry.net.ArcNetProvider.PacketSerializer'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['ArcNetProvider.PacketSerializer.readFramework(ByteBuffer) Windows Godot proof -- debt in GOAL.md section 5: the N2894 proof runs headless on Linux here and waits for a Windows Godot run.', 'Stream descriptor (F1 precedent): id byte first; ping 0 getInt id + reply byte == 1 exactly (2/-1 are false); discover host 1 and keep alive 2 return shared singletons; register UDP 3 / TCP 4 getInt connectionID (shared getInt line claimed once, return p line claimed once for the three fresh-instance legs); unknown id throws RuntimeException after consuming the id byte. The -2 prefix belongs to caller read() (N2891), not re-claimed. Generic else/closing-brace lines already exact-owned elsewhere, not re-claimed.', 'FREE-check at HEAD 596a7456: ledger 2357 / registry 23648 before slice, N2894 free in ledger/git log/GOAL.md/registry, planned files absent, GD symbol 0-hit, java_method exact/prefix/bare 0-hit, body literals 0-hit in exact_exprs except generic closing-brace and else lines (owned by many slices, not re-claimed). Canonical-only (net/ source, no /type/), mirror contracts untouched (127). GD home SourceNetState, inserted after PacketSerializer.write in Java order (536/554 after 485).']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'framework_id': a('int', '            byte id = buffer.get();', 'Framework type byte read first.'),
        'ping_id': a('int', '                p.id = buffer.getInt();', 'Precomputed buffer.getInt() for Ping.id.'),
        'is_reply_byte': a('int', '                p.isReply = buffer.get() == 1;', 'Reply byte; isReply only when exactly 1.'),
        'connection_id': a('int', '                p.connectionID = buffer.getInt();', 'Precomputed buffer.getInt() for connectionID.'),
        'buffer_position': a('int', '        public FrameworkMessage readFramework(ByteBuffer buffer){', 'Buffer position at entry.'),
        'throw_at': a('int', '            byte id = buffer.get();', 'Descriptor throw leg index; -1 = no throw.'),
        'throw_error': a('String', '            byte id = buffer.get();', 'Error name when throw_at leg throws (buffer underflow).'),
    }
    method_outputs = {
        'ops': a('Array', '        public FrameworkMessage readFramework(ByteBuffer buffer){', 'Read ops in exact Java order.'),
        'result': a('Variant', '                return p;', 'FrameworkMessage descriptor, or null when thrown.'),
        'error': a('Variant', '                throw new RuntimeException("Unknown framework message!");', 'Thrown error descriptor, or null.'),
        'final_position': a('Variant', '        public FrameworkMessage readFramework(ByteBuffer buffer){', 'Buffer position after the call, or null on descriptor throw; unknown id still advances past the id byte.'),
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
