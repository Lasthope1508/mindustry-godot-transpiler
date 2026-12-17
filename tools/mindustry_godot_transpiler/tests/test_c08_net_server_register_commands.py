import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerRegisterCommandsProof.gd'

PROOF_KEYS = ['registrations_order', 'help_paging', 'team_admin_chat', 'votekick_guards', 'votekick_success_cooldown', 'vote_guards', 'vote_cancel_and_cast', 'sync_command']

EXPECTED_EXPRS = ['    private void registerCommands(){', '        clientCommands.<Player>register("help", "[page]", "Lists all commands.", (args, player) -> {', '            if(args.length > 0 && !Strings.canParseInt(args[0])){', '                player.sendMessage("[scarlet]\'page\' must be a number.");', '            int commandsPerPage = 6;', '            int page = args.length > 0 ? Strings.parseInt(args[0]) : 1;', '            int pages = Mathf.ceil((float)clientCommands.getCommandList().size / commandsPerPage);', '            if(page >= pages || page < 0){', '                player.sendMessage("[scarlet]\'page\' must be a number between[orange] 1[] and[orange] " + pages + "[scarlet].");', '            StringBuilder result = new StringBuilder();', '            result.append(Strings.format("[orange]-- Commands Page[lightgray] @[gray]/[lightgray]@[orange] --\\n\\n", (page + 1), pages));', '            for(int i = commandsPerPage * page; i < Math.min(commandsPerPage * (page + 1), clientCommands.getCommandList().size); i++){', '                Command command = clientCommands.getCommandList().get(i);', '                result.append("[orange] /").append(command.text).append("[white] ").append(command.paramText).append("[lightgray] - ").append(command.description).append("\\n");', '            player.sendMessage(result.toString());', '        clientCommands.<Player>register("t", "<message...>", "Send a message only to your teammates.", (args, player) -> {', '            String message = admins.filterMessage(player, args[0]);', '            if(message != null){', '                String raw = "[#" + player.team().color.toString() + "]<T> " + chatFormatter.format(player, message);', '                Groups.player.each(p -> p.team() == player.team(), o -> o.sendMessage(raw, player, message));', '        clientCommands.<Player>register("a", "<message...>", "Send a message only to admins.", (args, player) -> {', '                player.sendMessage("[scarlet]You must be an admin to use this command.");', '            String raw = "[#" + Pal.adminChat.toString() + "]<A> " + chatFormatter.format(player, args[0]);', '            Groups.player.each(Player::admin, a -> a.sendMessage(raw, player, args[0]));', '        ObjectMap<String, Timekeeper> cooldowns = new ObjectMap<>();', '        clientCommands.<Player>register("votekick", "[player] [reason...]", "Vote to kick a player with a valid reason.", (args, player) -> {', '            if(!Config.enableVotekick.bool()){', '                player.sendMessage("[scarlet]Vote-kick is disabled on this server.");', '            if(Groups.player.size() < 3){', '                player.sendMessage("[scarlet]At least 3 players are needed to start a votekick.");', '            if(player.isLocal()){', '                player.sendMessage("[scarlet]Just kick them yourself if you\'re the host.");', '            if(currentlyKicking != null){', '                player.sendMessage("[scarlet]A vote is already in progress.");', '            if(args.length == 0){', '                StringBuilder builder = new StringBuilder();', '                builder.append("[orange]Players to kick: \\n");', '                Groups.player.each(p -> !p.admin && p.con != null && p != player, p -> {', '                    builder.append("[lightgray] ").append(p.name).append("[accent] (#").append(p.id()).append(")\\n");', '                player.sendMessage(builder.toString());', '            }else if(args.length == 1){', '                player.sendMessage("[orange]You need a valid reason to kick the player. Add a reason after the player name.");', '                if(args[0].length() > 1 && args[0].startsWith("#") && Strings.canParseInt(args[0].substring(1))){', '                    int id = Strings.parseInt(args[0].substring(1));', '                    found = Groups.player.find(p -> p.id() == id);', '                    found = Groups.player.find(p -> p.name.equalsIgnoreCase(args[0]));', '                    if(found == player){', '                        player.sendMessage("[scarlet]You can\'t vote to kick yourself.");', '                    }else if(found.admin){', '                        player.sendMessage("[scarlet]Did you really expect to be able to kick an admin?");', '                    }else if(found.isLocal()){', '                        player.sendMessage("[scarlet]Local players cannot be kicked.");', '                    }else if(found.team() != player.team()){', '                        player.sendMessage("[scarlet]Only players on your team can be kicked.");', '                        Timekeeper vtime = cooldowns.get(player.uuid(), () -> Timekeeper.ofSeconds(voteCooldown));', '                            player.sendMessage("[scarlet]You must wait " + voteCooldown/60 + " minutes between votekicks.");', '                        VoteSession session = new VoteSession(found);', '                        session.vote(player, 1);', '                        Call.sendMessage(Strings.format("[lightgray]Reason:[orange] @[lightgray].", args[1]));', '                        currentlyKicking = session;', '                    player.sendMessage("[scarlet]No player [orange]\'" + args[0] + "\'[scarlet] found.");', '        clientCommands.<Player>register("vote", "<y/n/c>", "Vote to kick the current player. Admins can cancel the voting with \'c\'.", (arg, player) -> {', '            if(currentlyKicking == null){', '                player.sendMessage("[scarlet]Nobody is being voted on.");', '                if(player.admin && arg[0].equalsIgnoreCase("c")){', '                    Call.sendMessage(Strings.format("[lightgray]Vote canceled by admin[orange] @[lightgray].", player.name));', '                    currentlyKicking.task.cancel();', '                    currentlyKicking = null;', '                if(player.isLocal()){', '                    player.sendMessage("[scarlet]Local players can\'t vote. Kick the player yourself instead.");', '                int sign = switch(arg[0].toLowerCase()){', '                    case "y", "yes" -> 1;', '                    case "n", "no" -> -1;', '                if((currentlyKicking.voted.get(player.uuid(), 2) == sign || currentlyKicking.voted.get(admins.getInfo(player.uuid()).lastIP, 2) == sign)){', '                    player.sendMessage(Strings.format("[scarlet]You\'ve already voted @. Sit down.", arg[0].toLowerCase()));', '                if(currentlyKicking.target == player){', '                    player.sendMessage("[scarlet]You can\'t vote on your own trial.");', '                if(currentlyKicking.target.team() != player.team()){', '                    player.sendMessage("[scarlet]You can\'t vote for other teams.");', '                    player.sendMessage("[scarlet]Vote either \'y\' (yes) or \'n\' (no).");', '                currentlyKicking.vote(player, sign);', '        clientCommands.<Player>register("sync", "Re-synchronize world state.", (args, player) -> {', '                player.sendMessage("[scarlet]Re-synchronizing as the host is pointless.");', '                if(Time.timeSinceMillis(player.getInfo().lastSyncTime) < 1000 * 5){', '                    player.sendMessage("[scarlet]You may only /sync every 5 seconds.");', '                player.getInfo().lastSyncTime = Time.millis();', '                Call.worldDataBegin(player.con);', '                netServer.sendWorldData(player);']

INPUT_SYMBOLS = ['source_net_server_register_commands_state_input.command', 'source_net_server_register_commands_state_input.args', 'source_net_server_register_commands_state_input.player', 'source_net_server_register_commands_state_input.players', 'source_net_server_register_commands_state_input.commands', 'source_net_server_register_commands_state_input.context', 'source_net_server_register_commands_state_result.ops', 'source_net_server_register_commands_state_result.registrations', 'source_net_server_register_commands_state_result.handled', 'source_net_server_register_commands_state_result.currently_kicking', 'source_net_server_register_commands_state_result.last_sync_time']


class C08NetServerRegisterCommandsTests(unittest.TestCase):
    def test_c08_net_server_register_commands_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.registerCommands()', ledger['N2837']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2837']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_register_commands_state', ledger['N2837']['godot_owner'])
        self.assertIn('/root/C08NetServerRegisterCommandsProof', ledger['N2837']['runtime_proof'])
        for name in ['test_c08_net_server_register_commands_registration', 'test_all_c08_net_server_register_commands_input_evidence_is_exact', 'test_net_server_register_commands_state', 'test_reference_graph_and_actual_c08_net_server_register_commands']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2837']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_server_register_commands_state'))
        self.assertTrue(ledger['N2837']['deferred_exprs'])

    def test_all_c08_net_server_register_commands_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_register_commands_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2837']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_register_commands_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_server_register_commands_state(command: String, args: Array, player: Dictionary, players: Array, commands: Array, context: Dictionary) -> Dictionary:', state)
        self.assertLess(state.index('static func source_net_server_init_state('), state.index('static func source_net_server_register_commands_state('))
        self.assertLess(state.index('static func source_net_server_register_commands_state('), state.index('static func source_net_server_votes_required_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_register_commands(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerRegisterCommandsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_REGISTER_COMMANDS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
