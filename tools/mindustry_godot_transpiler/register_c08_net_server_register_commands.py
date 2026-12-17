"""NetServer.registerCommands() (N2837, SLOT-C8).

NetServer.registerCommands() is one of two methods of N2837 (research C8-40 SLOT-C8, canonical-only -- no /type/ source, nothing mirrors). Net Tier A/B on the VM line; not in the 62-method net Tier-C transfer list for the Windows line (grep 0).

Frame: entity/stream-descriptor confirmed by main thread at numbering N2837; entities and callee results are descriptor values, no live entity/stream is ported; no F1-F6, no twin-register. Generic lines already owned by other slices are descriptor results here, not re-claimed as exact_exprs.

FREE-check 6 steps at HEAD 5560d0fd (2026-12-17): java_method full-form + prefix + bare shorthand 0-hit, distinctive body lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2837 free. No twin.

GD home per draft stem: SourceNetState.gd in Java order. Canonical-only: no /type/ source, no mirror. Pins: six commands in Java order, cooldown map before votekick, help paging 6/page with canParseInt MIN_VALUE trap, t/a audience filters, votekick/vote guard order, sync 5s strict boundary.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/NetServer.java'
PROOF = '/root/C08NetServerRegisterCommandsProof'
OWNER = 'SourceNetState.source_net_server_register_commands_state'
PREFIX = 'source_net_server_register_commands_state'
TESTS = ['test_c08_net_server_register_commands_registration', 'test_all_c08_net_server_register_commands_input_evidence_is_exact', 'test_net_server_register_commands_state', 'test_reference_graph_and_actual_c08_net_server_register_commands']
SLICE_SOURCES = ['core/src/mindustry/core/NetServer.java']
EXACT_EXPRS = ['    private void registerCommands(){', '        clientCommands.<Player>register("help", "[page]", "Lists all commands.", (args, player) -> {', '            if(args.length > 0 && !Strings.canParseInt(args[0])){', '                player.sendMessage("[scarlet]\'page\' must be a number.");', '            int commandsPerPage = 6;', '            int page = args.length > 0 ? Strings.parseInt(args[0]) : 1;', '            int pages = Mathf.ceil((float)clientCommands.getCommandList().size / commandsPerPage);', '            if(page >= pages || page < 0){', '                player.sendMessage("[scarlet]\'page\' must be a number between[orange] 1[] and[orange] " + pages + "[scarlet].");', '            StringBuilder result = new StringBuilder();', '            result.append(Strings.format("[orange]-- Commands Page[lightgray] @[gray]/[lightgray]@[orange] --\\n\\n", (page + 1), pages));', '            for(int i = commandsPerPage * page; i < Math.min(commandsPerPage * (page + 1), clientCommands.getCommandList().size); i++){', '                Command command = clientCommands.getCommandList().get(i);', '                result.append("[orange] /").append(command.text).append("[white] ").append(command.paramText).append("[lightgray] - ").append(command.description).append("\\n");', '            player.sendMessage(result.toString());', '        clientCommands.<Player>register("t", "<message...>", "Send a message only to your teammates.", (args, player) -> {', '            String message = admins.filterMessage(player, args[0]);', '            if(message != null){', '                String raw = "[#" + player.team().color.toString() + "]<T> " + chatFormatter.format(player, message);', '                Groups.player.each(p -> p.team() == player.team(), o -> o.sendMessage(raw, player, message));', '        clientCommands.<Player>register("a", "<message...>", "Send a message only to admins.", (args, player) -> {', '                player.sendMessage("[scarlet]You must be an admin to use this command.");', '            String raw = "[#" + Pal.adminChat.toString() + "]<A> " + chatFormatter.format(player, args[0]);', '            Groups.player.each(Player::admin, a -> a.sendMessage(raw, player, args[0]));', '        ObjectMap<String, Timekeeper> cooldowns = new ObjectMap<>();', '        clientCommands.<Player>register("votekick", "[player] [reason...]", "Vote to kick a player with a valid reason.", (args, player) -> {', '            if(!Config.enableVotekick.bool()){', '                player.sendMessage("[scarlet]Vote-kick is disabled on this server.");', '            if(Groups.player.size() < 3){', '                player.sendMessage("[scarlet]At least 3 players are needed to start a votekick.");', '            if(player.isLocal()){', '                player.sendMessage("[scarlet]Just kick them yourself if you\'re the host.");', '            if(currentlyKicking != null){', '                player.sendMessage("[scarlet]A vote is already in progress.");', '            if(args.length == 0){', '                StringBuilder builder = new StringBuilder();', '                builder.append("[orange]Players to kick: \\n");', '                Groups.player.each(p -> !p.admin && p.con != null && p != player, p -> {', '                    builder.append("[lightgray] ").append(p.name).append("[accent] (#").append(p.id()).append(")\\n");', '                player.sendMessage(builder.toString());', '            }else if(args.length == 1){', '                player.sendMessage("[orange]You need a valid reason to kick the player. Add a reason after the player name.");', '                if(args[0].length() > 1 && args[0].startsWith("#") && Strings.canParseInt(args[0].substring(1))){', '                    int id = Strings.parseInt(args[0].substring(1));', '                    found = Groups.player.find(p -> p.id() == id);', '                    found = Groups.player.find(p -> p.name.equalsIgnoreCase(args[0]));', '                    if(found == player){', '                        player.sendMessage("[scarlet]You can\'t vote to kick yourself.");', '                    }else if(found.admin){', '                        player.sendMessage("[scarlet]Did you really expect to be able to kick an admin?");', '                    }else if(found.isLocal()){', '                        player.sendMessage("[scarlet]Local players cannot be kicked.");', '                    }else if(found.team() != player.team()){', '                        player.sendMessage("[scarlet]Only players on your team can be kicked.");', '                        Timekeeper vtime = cooldowns.get(player.uuid(), () -> Timekeeper.ofSeconds(voteCooldown));', '                            player.sendMessage("[scarlet]You must wait " + voteCooldown/60 + " minutes between votekicks.");', '                        VoteSession session = new VoteSession(found);', '                        session.vote(player, 1);', '                        Call.sendMessage(Strings.format("[lightgray]Reason:[orange] @[lightgray].", args[1]));', '                        currentlyKicking = session;', '                    player.sendMessage("[scarlet]No player [orange]\'" + args[0] + "\'[scarlet] found.");', '        clientCommands.<Player>register("vote", "<y/n/c>", "Vote to kick the current player. Admins can cancel the voting with \'c\'.", (arg, player) -> {', '            if(currentlyKicking == null){', '                player.sendMessage("[scarlet]Nobody is being voted on.");', '                if(player.admin && arg[0].equalsIgnoreCase("c")){', '                    Call.sendMessage(Strings.format("[lightgray]Vote canceled by admin[orange] @[lightgray].", player.name));', '                    currentlyKicking.task.cancel();', '                    currentlyKicking = null;', '                if(player.isLocal()){', '                    player.sendMessage("[scarlet]Local players can\'t vote. Kick the player yourself instead.");', '                int sign = switch(arg[0].toLowerCase()){', '                    case "y", "yes" -> 1;', '                    case "n", "no" -> -1;', '                if((currentlyKicking.voted.get(player.uuid(), 2) == sign || currentlyKicking.voted.get(admins.getInfo(player.uuid()).lastIP, 2) == sign)){', '                    player.sendMessage(Strings.format("[scarlet]You\'ve already voted @. Sit down.", arg[0].toLowerCase()));', '                if(currentlyKicking.target == player){', '                    player.sendMessage("[scarlet]You can\'t vote on your own trial.");', '                if(currentlyKicking.target.team() != player.team()){', '                    player.sendMessage("[scarlet]You can\'t vote for other teams.");', '                    player.sendMessage("[scarlet]Vote either \'y\' (yes) or \'n\' (no).");', '                currentlyKicking.vote(player, sign);', '        clientCommands.<Player>register("sync", "Re-synchronize world state.", (args, player) -> {', '                player.sendMessage("[scarlet]Re-synchronizing as the host is pointless.");', '                if(Time.timeSinceMillis(player.getInfo().lastSyncTime) < 1000 * 5){', '                    player.sendMessage("[scarlet]You may only /sync every 5 seconds.");', '                player.getInfo().lastSyncTime = Time.millis();', '                Call.worldDataBegin(player.con);', '                netServer.sendWorldData(player);']
JAVA_METHOD = 'NetServer.registerCommands()'
JAVA_CLASS = 'mindustry.core.NetServer'
DEFERRED = ['NetServer.registerCommands() Windows Godot proof -- debt in GOAL.md section 5: the N2837 proof runs headless on Linux here and waits for a Windows Godot run.', 'NetServer.registerCommands() FREE-check: FREE-check 6 steps at HEAD 5560d0fd (2026-12-17): java_method full-form + prefix + bare shorthand 0-hit, distinctive body lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2837 free. No twin.', 'Frame: entity/stream-descriptor confirmed by main thread at numbering N2837; no F1-F6, no twin-register. Net Tier A/B VM line, not in the 62-method net Tier-C Windows transfer list.', 'Generic lines owned by other slices are descriptor results only here, not re-claimed as exact_exprs.', 'GD home per draft stem: SourceNetState.gd in Java order. Canonical-only: no /type/ source, no mirror.', 'NetServer.registerCommands() live side effects are descriptor values only; no live entity/stream object is ported, callee results precomputed.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'command': a('String', '        clientCommands.<Player>register("help", "[page]", "Lists all commands.", (args, player) -> {', 'Source-backed NetServer.registerCommands() field command.'),
        'args': a('Array', '            if(args.length > 0 && !Strings.canParseInt(args[0])){', 'Source-backed NetServer.registerCommands() field args.'),
        'player': a('Dictionary', '            if(args.length > 0 && !Strings.canParseInt(args[0])){', 'Source-backed NetServer.registerCommands() field player.'),
        'players': a('Array', '                Groups.player.each(p -> p.team() == player.team(), o -> o.sendMessage(raw, player, message));', 'Source-backed NetServer.registerCommands() field players.'),
        'commands': a('Array', '            int pages = Mathf.ceil((float)clientCommands.getCommandList().size / commandsPerPage);', 'Source-backed NetServer.registerCommands() field commands.'),
        'context': a('Dictionary', '            if(!Config.enableVotekick.bool()){', 'Source-backed NetServer.registerCommands() field context.'),
    }
    method_outputs = {
        'ops': a('Array', '        clientCommands.<Player>register("help", "[page]", "Lists all commands.", (args, player) -> {', 'Source-backed NetServer.registerCommands() field ops.'),
        'registrations': a('Array', '        clientCommands.<Player>register("help", "[page]", "Lists all commands.", (args, player) -> {', 'Source-backed NetServer.registerCommands() field registrations.'),
        'handled': a('bool', '        clientCommands.<Player>register("help", "[page]", "Lists all commands.", (args, player) -> {', 'Source-backed NetServer.registerCommands() field handled.'),
        'currently_kicking': a('Variant', '                        vtime.reset();', 'Source-backed NetServer.registerCommands() field currently_kicking.'),
        'last_sync_time': a('int', '                if(Time.timeSinceMillis(player.getInfo().lastSyncTime) < 1000 * 5){', 'Source-backed NetServer.registerCommands() field last_sync_time.'),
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
    entries = [('N2837', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2837', {})
    source_symbols.upsert_source_slice(GODOT, 'N2837', dict(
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
