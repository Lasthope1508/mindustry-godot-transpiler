"""NetClient.sendChatMessage(Player, String) (N2777, bundled).

NetClient.sendChatMessage(Player, String) is one of the eleven
NetClient/NetServer + Saves/Universe methods of
N2777 (research C8-38 SLOT-A4, Tier A,
canonical-only -- no /type/ source in this
bundle, nothing mirrors into the type JSONs).

Frame: player descriptor {present, con_present, connect_age_ms, has_connected, is_added, chat_rate_allow, address, plain_name} plus message/max/command-prefix/log/response/filtered/formatted/invalid descriptors; young-unregistered return, spam kick+blacklistDos, null return, over-limit ValidateException verbatim, newline strip in GD, PlayerChatEvent, command log, handleMessage, noCommand filter/suppress/headless send/log/Call.sendMessage, else invalid handler text.

GD home: stem convention -- net_client_*/net_server_* in SourceNetState.gd, saves_* in SourceSavesState.gd, file_tree_* in SourceFileTreeState.gd, universe_* in SourceUniverseState.gd; inserted in
Java order around existing siblings.
Canonical-only, no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 7c18c71b (2026-12-15) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator), the
decl+body pair 0-hit in every slice's exact_exprs,
the registry has 0 `source_net_client_send_chat_message_state` symbols,
planned files absent, and the GD symbol 0-hit
before this slice.

Bundled-slice note: this script registers ONLY
NetClient.sendChatMessage(Player, String). The other ten methods of the
bundle have their own register scripts and merge
into the SAME N2777 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N2585 precedent); the merge
is idempotent and order preserving, so the scripts
run in bundle order and any single run leaves the
entry coherent.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/NetClient.java'
PROOF = '/root/C08NetClientSendChatMessageProof'
OWNER = 'SourceNetState.source_net_client_send_chat_message_state'
TESTS = ['test_c08_net_client_send_chat_message_registration', 'test_all_c08_net_client_send_chat_message_input_evidence_is_exact', 'test_net_client_send_chat_message_state', 'test_reference_graph_and_actual_c08_net_client_send_chat_message']
SLICE_SOURCES = [
    'core/src/mindustry/core/NetClient.java',
]
EXACT_EXPRS = ['    public static void sendChatMessage(Player player, String message){', '        if(net.server() && player != null && player.con != null && (Time.timeSinceMillis(player.con.connectTime) < 500 || !player.con.hasConnected || !player.isAdded())) return;', '        if(player != null && player.con != null && !player.con.chatRate.allow(2000, Config.chatSpamLimit.num())){', '            player.con.kick(KickReason.kick);', '            netServer.admins.blacklistDos(player.con.address);', '        if(message == null) return;', '        if(message.length() > maxTextLength){', '            throw new ValidateException(player, "Player has sent a message above the text limit.");', '        message = message.replace("\\n", "");', '        Events.fire(new PlayerChatEvent(player, message));', '        if(message.startsWith(netServer.clientCommands.getPrefix()) && Config.logCommands.bool()){', '            Log.info("<&fi@: @&fr>", "&lk" + player.plainName(), "&lw" + message);', '        CommandResponse response = netServer.clientCommands.handleMessage(message, player);', '        if(response.type == ResponseType.noCommand){ //no command to handle', '            message = netServer.admins.filterMessage(player, message);', '            if(!headless){', '                sendMessage(netServer.chatFormatter.format(player, message), message, player);', '            Log.info("&fi@: @", "&lc" + player.plainName(), "&lw" + message);', '            Call.sendMessage(netServer.chatFormatter.format(player, message), message, player);', '            if(response.type != ResponseType.valid){', '                String text = netServer.invalidHandler.handle(player, response);', '                    player.sendMessage(text);']
JAVA_METHOD = 'NetClient.sendChatMessage(Player, String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['NetClient.sendChatMessage(Player, String) Windows Godot proof -- debt in GOAL.md section 5: the N2777 proof runs headless on Linux here and waits for a Windows Godot run.', 'NetClient.sendChatMessage(Player, String) is CLEAN, verified FREE-check 6 steps at HEAD 7c18c71b (2026-12-15): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand forms checked -- shorthand hits are other overloads), decl+body pair 0-hit in ledger exact_exprs (generic decl lines already owned are not re-quoted), registry 0 source_net_client_send_chat_message_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame (research C8-38 SLOT-A4): player descriptor {present, con_present, connect_age_ms, has_connected, is_added, chat_rate_allow, address, plain_name} plus message/max/command-prefix/log/response/filtered/formatted/invalid descriptors; young-unregistered return, spam kick+blacklistDos, null return, over-limit ValidateException verbatim, newline strip in GD, PlayerChatEvent, command log, handleMessage, noCommand filter/suppress/headless send/log/Call.sendMessage, else invalid handler text.', "Bundled-slice note: this script registers ONLY NetClient.sendChatMessage(Player, String). The eleven methods of the N2777 bundle (NetClient.sendChatMessage(Player, String), NetClient.kick(KickReason), NetClient.getUsid(String), NetServer.clientPlanSnapshotSend(Player, int, ClientBuildPlans), Saves.load(), Saves.SaveSlot.load(), Saves.SaveSlot.load(WorldContext), Saves.SaveSlot.previewTexture(), FileTree.getAudioPath(String), Universe.updateLoadout(CoreBlock, Schematic), Universe.load()) have their own register scripts and merge into the SAME N2777 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- net_client_*/net_server_* in SourceNetState.gd, saves_* in SourceSavesState.gd, file_tree_* in SourceFileTreeState.gd, universe_* in SourceUniverseState.gd; functions inserted in Java order around existing siblings. Canonical-only: no /type/ source in this bundle, no mirror.', 'NetClient.sendChatMessage(Player, String) live side effects are descriptor ops only; no live net/saves/file-tree/universe object is ported.']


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


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'player': a('Dictionary', '    public static void sendChatMessage(Player player, String message){', 'Player descriptor with con/age/rate/name fields.'),
        'message': a('Variant', '        if(message == null) return;', 'Message or null.'),
        'net_server': a('bool', '        if(net.server() && player != null && player.con != null && (Time.timeSinceMillis(player.con.connectTime) < 500 || !player.con.hasConnected || !player.isAdded())) return;', 'net.server() result.'),
        'max_text_length': a('int', '        if(message.length() > maxTextLength){', 'maxTextLength field.'),
        'command_prefix': a('String', '        if(message.startsWith(netServer.clientCommands.getPrefix()) && Config.logCommands.bool()){', 'clientCommands prefix.'),
        'log_commands': a('bool', '        if(message.startsWith(netServer.clientCommands.getPrefix()) && Config.logCommands.bool()){', 'Config.logCommands result.'),
        'response_type': a('String', '        if(response.type == ResponseType.noCommand){ //no command to handle', 'handleMessage response type name.'),
        'filtered_message': a('Variant', '            message = netServer.admins.filterMessage(player, message);', 'filterMessage result or null.'),
        'headless': a('bool', '            if(!headless){', 'headless flag.'),
        'formatted_message': a('String', '                sendMessage(netServer.chatFormatter.format(player, message), message, player);', 'chatFormatter.format result.'),
        'invalid_text': a('Variant', '                String text = netServer.invalidHandler.handle(player, response);', 'invalidHandler text or null.'),
    }
    method_outputs = {
        'ops': a('Array', '        Events.fire(new PlayerChatEvent(player, message));', 'Descriptor ops in Java order.'),
        'message': a('Variant', '        message = message.replace("\\n", "");', 'Message after strip/filter, or null.'),
        'throws': a('bool', '            throw new ValidateException(player, "Player has sent a message above the text limit.");', 'ValidateException thrown flag.'),
        'error': a('Variant', '            throw new ValidateException(player, "Player has sent a message above the text limit.");', 'Verbatim exception message or null.'),
    }
    return method_inputs, method_outputs


def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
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
        ('N2777', OWNER, 'source_net_client_send_chat_message_state', JAVA_FILE, 'mindustry.core.NetClient', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed NetClient.sendChatMessage(Player, String) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed NetClient.sendChatMessage(Player, String) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2777', {})
    source_symbols.upsert_source_slice(GODOT, 'N2777', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.NetClient'),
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
