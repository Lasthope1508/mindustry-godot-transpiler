"""Packets.ConnectPacket.write(Writes) register (N2889, C8-44 SLOT-B2, canonical-only).

Stream descriptor (F1 precedent): Stream descriptor: i(Version.build) not the version field; writeString versionType/name/locale/usid; uuid base64-decoded twice (bytes written, CRC32 over second decode written as long -- read() never consumes that long, bug-faithful asymmetry); mobile byte 1/0; i(color); (byte)mods.size wraps past 127 while every mod is still written.
FREE-check at HEAD 39280860: ledger 2352 / registry 23470 before slice, N2889 free, planned files absent, GD symbol source_packets_connect_packet_write_state 0-hit, java_method/prefix/bare 0-hit, body literals 0-hit. Canonical-only: java_source is net/, no mirror contract touched. GD home SourceNetState.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/Packets.java'
PROOF = '/root/C08PacketsConnectPacketWriteProof'
OWNER = 'SourceNetState.source_packets_connect_packet_write_state'
PREFIX = 'source_packets_connect_packet_write_state'
TESTS = ['test_c08_packets_connect_packet_write_registration', 'test_all_c08_packets_connect_packet_write_input_evidence_is_exact', 'test_packets_connect_packet_write_state', 'test_reference_graph_and_actual_c08_packets_connect_packet_write']
SLICE_SOURCES = ['core/src/mindustry/net/Packets.java']
EXACT_EXPRS = ['            buffer.i(Version.build);', '            TypeIO.writeString(buffer, versionType);', '            TypeIO.writeString(buffer, name);', '            TypeIO.writeString(buffer, locale);', '            TypeIO.writeString(buffer, usid);', '            byte[] b = Base64Coder.decode(uuid);', '            buffer.b(b);', '            CRC32 crc = new CRC32();', '            crc.update(Base64Coder.decode(uuid), 0, b.length);', '            buffer.l(crc.getValue());', '            buffer.b(mobile ? (byte)1 : 0);', '            buffer.i(color);', '            buffer.b((byte)mods.size);', '            for(int i = 0; i < mods.size; i++){', '                TypeIO.writeString(buffer, mods.get(i));']
JAVA_METHOD = 'Packets.ConnectPacket.write(Writes)'
JAVA_CLASS = 'mindustry.net.Packets.ConnectPacket'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Packets.ConnectPacket.write(Writes) Windows Godot proof -- debt in GOAL.md section 5: the N2889 proof runs headless on Linux here and waits for a Windows Godot run.', 'Stream descriptor: i(Version.build) not the version field; writeString versionType/name/locale/usid; uuid base64-decoded twice (bytes written, CRC32 over second decode written as long -- read() never consumes that long, bug-faithful asymmetry); mobile byte 1/0; i(color); (byte)mods.size wraps past 127 while every mod is still written. Generic @Override lines already exact-owned elsewhere are not re-claimed.', 'FREE-check at HEAD 39280860: java_method Packets.ConnectPacket.write(Writes) 0-hit exact/prefix/bare, body literals 0-hit in exact_exprs (Packets family owners N2602/N2630/N2867 checked, no re-claim), registry stem and GD symbol source_packets_connect_packet_write_state 0-hit, planned files absent, N2889 free, ledger 2352 / registry 23470 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'version_build': a('int', '            buffer.i(Version.build);', 'Version.build written, NOT the version field.'),
        'version_type': a('Variant', '            TypeIO.writeString(buffer, versionType);', 'versionType via TypeIO.writeString.'),
        'name': a('Variant', '            TypeIO.writeString(buffer, name);', 'name via TypeIO.writeString.'),
        'locale': a('Variant', '            TypeIO.writeString(buffer, locale);', 'locale via TypeIO.writeString.'),
        'usid': a('Variant', '            TypeIO.writeString(buffer, usid);', 'usid via TypeIO.writeString.'),
        'uuid': a('Variant', '            byte[] b = Base64Coder.decode(uuid);', 'uuid base64-decoded (twice: bytes + CRC).'),
        'uuid_bytes': a('Array', '            buffer.b(b);', 'Precomputed Base64Coder.decode(uuid) bytes.'),
        'crc_value': a('int', '            buffer.l(crc.getValue());', 'Precomputed CRC32 of decoded uuid, written as long.'),
        'mobile': a('bool', '            buffer.b(mobile ? (byte)1 : 0);', 'mobile written as byte 1/0.'),
        'color': a('int', '            buffer.i(color);', 'color written as int.'),
        'mods': a('Array', '            buffer.b((byte)mods.size);', 'Mod names; count narrowed to signed byte, then each writeString.')
    }
    method_outputs = {
        'ops': a('Array', '            buffer.i(Version.build);', 'Write ops in exact Java order.'),
        'mods_count_byte': a('int', '            buffer.b((byte)mods.size);', '(byte)mods.size: wraps past 127.'),
        'crc_value': a('int', '            buffer.l(crc.getValue());', 'CRC long as written; read() never consumes it.')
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
        ('N2889', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2889', {})
    source_symbols.upsert_source_slice(GODOT, 'N2889', dict(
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
