"""
NetworkIO.writeServerData() register (N2903, C8-47 SLOT-C1, canonical-only).

writeServerData: name/description selection by headless, fixed 500-byte buffer never flipped, writeString maxlens 100/64/32/100/50, mode ordinal byte, port short; settings fallbacks for totalPlayers/port.
FREE-check at HEAD 613bcde6: java_method exact 0-hit for all three methods (writeString prefix hits only the N2887 2-arg overload, body of the 3-arg overload unported, no shorthand-credit), characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (closing braces; string.getBytes(charset) owned by N2796, deferred), registry stem boundary and GD symbol 0-hit, planned files absent, N2903 free, ledger 2366 / registry 23851 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/NetworkIO.java'
PROOF = '/root/C08NetworkIoWriteServerDataProof'
OWNER = 'SourceNetState.source_network_io_write_server_data_state'
PREFIX = 'source_network_io_write_server_data_state'
TESTS = ['test_c08_network_io_write_server_data_registration', 'test_all_c08_network_io_write_server_data_input_evidence_is_exact', 'test_network_io_write_server_data_state', 'test_reference_graph_and_actual_c08_network_io_write_server_data']
SLICE_SOURCES = ['core/src/mindustry/net/NetworkIO.java']
EXACT_EXPRS = ['    public static ByteBuffer writeServerData(){', '        String name = (headless ? Config.serverName.string() : player.name);', '        String description = headless && !Config.desc.string().equals("off") ? Config.desc.string() : "";', '        String map = state.map.name();', '        ByteBuffer buffer = ByteBuffer.allocate(500);', '        writeString(buffer, name, 100);', '        writeString(buffer, map, 64);', '        buffer.putInt(Core.settings.getInt("totalPlayers", Groups.player.size()));', '        buffer.putInt(state.wave);', '        buffer.putInt(Version.build);', '        writeString(buffer, Version.type);', '        buffer.put((byte)state.rules.mode().ordinal());', '        buffer.putInt(netServer.admins.getPlayerLimit());', '        writeString(buffer, description, 100);', '        writeString(buffer, state.rules.modeName == null ? "" : state.rules.modeName, 50);', '        buffer.putShort((short)Core.settings.getInt("port", port));', '        return buffer;']
JAVA_METHOD = 'NetworkIO.writeServerData()'
JAVA_CLASS = 'mindustry.net.NetworkIO'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['NetworkIO.writeServerData() Windows Godot proof -- debt in GOAL.md section 5: the N2903 proof runs headless on Linux here and waits for a Windows Godot run.', 'Stream descriptor frame: frame supplies headless/config/player/map/settings/version/rules values; GD builds the exact written bytes (capacity 500, position = bytes written, no flip). Null desc with headless throws at the description line before map evaluation; null name/map/version type throw at their writeString legs with partial bytes kept; null modeName writes empty.', 'FREE-check at HEAD 613bcde6: java_method exact 0-hit for all three methods (writeString prefix hits only the N2887 2-arg overload, body of the 3-arg overload unported, no shorthand-credit), characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (closing braces; string.getBytes(charset) owned by N2796, deferred), registry stem boundary and GD symbol 0-hit, planned files absent, N2903 free, ledger 2366 / registry 23851 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'headless': a('bool', '        String name = (headless ? Config.serverName.string() : player.name);', 'Vars.headless selecting server name/description legs.'),
        'server_name': a('Variant', '        String name = (headless ? Config.serverName.string() : player.name);', 'Config.serverName.string() or null.'),
        'player_name': a('Variant', '        String name = (headless ? Config.serverName.string() : player.name);', 'player.name or null.'),
        'desc': a('Variant', '        String name = (headless ? Config.serverName.string() : player.name);', 'Config.desc.string() or null; equals(off) evaluated only when headless.'),
        'map_name': a('Variant', '        String description = headless && !Config.desc.string().equals("off") ? Config.desc.string() : "";', 'state.map.name() or null.'),
        'total_players_setting': a('Variant', '        buffer.putInt(Core.settings.getInt("totalPlayers", Groups.player.size()));', 'Core.settings totalPlayers value or null when absent.'),
        'player_count': a('int', '        buffer.putInt(Core.settings.getInt("totalPlayers", Groups.player.size()));', 'Groups.player.size() fallback.'),
        'wave': a('int', '        buffer.putInt(state.wave);', 'state.wave.'),
        'version_build': a('int', '        buffer.putInt(Version.build);', 'Version.build.'),
        'version_type': a('Variant', '        writeString(buffer, Version.type);', 'Version.type or null.'),
        'mode_ordinal': a('int', '        buffer.put((byte)state.rules.mode().ordinal());', 'state.rules.mode().ordinal() before byte cast.'),
        'player_limit': a('int', '        buffer.putInt(netServer.admins.getPlayerLimit());', 'netServer.admins.getPlayerLimit().'),
        'mode_name': a('Variant', '        writeString(buffer, state.rules.modeName == null ? "" : state.rules.modeName, 50);', 'state.rules.modeName or null writes empty.'),
        'port_setting': a('Variant', '        buffer.putShort((short)Core.settings.getInt("port", port));', 'Core.settings port value or null when absent.'),
        'default_port': a('int', '        buffer.putShort((short)Core.settings.getInt("port", port));', 'Vars.port fallback for the port setting.'),
    }
    method_outputs = {
        'bytes': a('PackedByteArray', '        return buffer;', 'Exact bytes written into the 500-byte buffer, in Java order.'),
        'capacity': a('int', '        ByteBuffer buffer = ByteBuffer.allocate(500);', 'ByteBuffer.allocate(500) capacity; buffer never flipped.'),
        'position': a('int', '        return buffer;', 'Buffer position after writes (partial on throw).'),
        'name': a('Variant', '        String name = (headless ? Config.serverName.string() : player.name);', 'Selected name leg.'),
        'description': a('Variant', '        String description = headless && !Config.desc.string().equals("off") ? Config.desc.string() : "";', 'Selected description leg, empty unless headless and not off.'),
        'error': a('Variant', '        String description = headless && !Config.desc.string().equals("off") ? Config.desc.string() : "";', 'NullPointerException descriptor or null.'),
        'stage': a('Variant', '        String description = headless && !Config.desc.string().equals("off") ? Config.desc.string() : "";', 'Throwing leg name or null on success.'),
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
        ('N2903', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2903', {})
    source_symbols.upsert_source_slice(GODOT, 'N2903', dict(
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
