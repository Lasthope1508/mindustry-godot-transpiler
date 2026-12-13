"""NetServer.VoteSession.vote(Player, int) register (N2753, bundled).

NetServer.VoteSession.vote(Player, int) (core/src/mindustry/core/NetServer.java:1321-1333) is one of the two bundled methods of N2753 (batch C8-55, C8-36 SLOT-C2, Tier C, CANONICAL-ONLY), the last slot of research C8-36.
Frame (draft C8-36 SLOT-C2): voted map descriptor keyed by uuid/lastIP strings; lastVote is the bitwise OR of both entries, votes -= lastVote then += d, both keys store d, updated copy returned (input not mutated); message built in GD with votesRequired delegated to the already-ported sibling GD function (its exact_exprs are not re-quoted); checkPass delegated to the same-slice sibling.
NetServer Tier A/B stays on the VM line: this method was slotted in research C8-36 before the net Tier-C transfer and is NOT part of the 62-method net Tier-C cluster transferred to the Windows line.

NOT a twin-register: java_method is 0-hit in the ledger (exact inner-class, shorthand and raw-type forms) and every distinctive decl/body line is 0-hit in ledger exact_exprs; the VoteSession class line is decl-share only, so the decl+body pair is clean. No twin-register needed.
One slice source for the method itself: core/src/mindustry/core/NetServer.java.

Bundled-slice note: this script registers ONLY NetServer.VoteSession.vote(Player, int). The other method of N2753 (NetServer.VoteSession.checkPass()) has its own register script and merges into the SAME N2753 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created in the type JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/NetServer.java'
PROOF = '/root/C08NetServerVoteSessionVoteProof'
OWNER = 'SourceNetState.source_net_server_vote_session_vote_state'
TESTS = ['test_c08_net_server_vote_session_vote_registration', 'test_all_c08_net_server_vote_session_vote_input_evidence_is_exact', 'test_net_server_vote_session_vote_state', 'test_reference_graph_and_actual_c08_net_server_vote_session_vote']
SLICE_SOURCES = ['core/src/mindustry/core/NetServer.java']
EXACT_EXPRS = ['    public class VoteSession{', '        void vote(Player player, int d){', '            int lastVote = voted.get(player.uuid(), 0) | voted.get(admins.getInfo(player.uuid()).lastIP, 0);', '            votes -= lastVote;', '            votes += d;', '            voted.put(player.uuid(), d);', '            voted.put(admins.getInfo(player.uuid()).lastIP, d);', '            Call.sendMessage(Strings.format("[lightgray]@[lightgray] has voted on kicking[orange] @[lightgray].[accent] (@/@)\\n[lightgray]Type[orange] /vote <y/n>[] to agree.",', '            player.name, target.name, votes, votesRequired()));', '            checkPass();']
JAVA_METHOD = 'NetServer.VoteSession.vote(Player, int)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['NetServer.VoteSession.vote(Player, int) Windows Godot proof -- debt in GOAL.md section 5: the N2753 proof runs headless on Linux here and waits for a Windows Godot run.', 'NetServer.VoteSession.vote(Player, int) is CLEAN, verified at HEAD 41e9a0fa: java_method is 0-hit in the ledger (exact inner-class, shorthand and raw-type forms) and every distinctive decl/body line is 0-hit in ledger exact_exprs; the VoteSession class line is decl-share only. No twin-register needed.', 'Frame (C8-36 SLOT-C2): voted map descriptor keyed by uuid/lastIP; lastVote bitwise OR of both entries; votes delta arithmetic in GD; message built in GD; votesRequired and checkPass delegated to sibling GD functions, exact_exprs not re-quoted.', 'NetServer Tier A/B stays on the VM line: VoteSession.vote was slotted in research C8-36 and is not part of the net Tier-C transfer to the Windows line.', 'The other method of the N2753 bundle is a separate GD function in the same slice, with its own register script -- this script ports ONLY NetServer.VoteSession.vote(Player, int).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2753.']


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
        'voted': a('Dictionary', '        ObjectIntMap<String> voted = new ObjectIntMap<>();', 'Session voted map keyed by uuid and lastIP strings.'),
        'votes': a('int', '        int votes;', 'Current vote total before this vote.'),
        'player_uuid': a('String', '            int lastVote = voted.get(player.uuid(), 0) | voted.get(admins.getInfo(player.uuid()).lastIP, 0);', 'Voting player uuid key.'),
        'player_last_ip': a('String', '            int lastVote = voted.get(player.uuid(), 0) | voted.get(admins.getInfo(player.uuid()).lastIP, 0);', 'Voting player lastIP key from admins.getInfo.'),
        'player_name': a('String', '            player.name, target.name, votes, votesRequired()));', 'Voting player name for the message.'),
        'target_name': a('String', '            player.name, target.name, votes, votesRequired()));', 'Target player name for the message.'),
        'target_uuid': a('String', '                Groups.player.each(p -> p.uuid().equals(target.uuid()), p -> p.kick(KickReason.vote, kickDuration * 1000));', 'Target uuid for the checkPass delegate kick matching.'),
        'd': a('int', '        void vote(Player player, int d){', 'Vote delta, typically 1 or -1.'),
        'player_count': a('int', '            player.name, target.name, votes, votesRequired()));', 'Groups.player.size() for the votesRequired sibling delegate.'),
        'players': a('Array', '                Groups.player.each(p -> p.uuid().equals(target.uuid()), p -> p.kick(KickReason.vote, kickDuration * 1000));', 'Player uuid list for the checkPass delegate.'),
        'kick_duration': a('int', '                Groups.player.each(p -> p.uuid().equals(target.uuid()), p -> p.kick(KickReason.vote, kickDuration * 1000));', 'kickDuration seconds for the checkPass delegate.'),
    }
    method_outputs = {
        'voted': a('Dictionary', '            voted.put(player.uuid(), d);', 'Updated voted map copy with both keys storing d.'),
        'votes': a('int', '            votes += d;', 'Vote total after subtracting lastVote and adding d.'),
        'message': a('String', '            Call.sendMessage(Strings.format("[lightgray]@[lightgray] has voted on kicking[orange] @[lightgray].[accent] (@/@)\\n[lightgray]Type[orange] /vote <y/n>[] to agree.",', 'Vote message text built in GD.'),
        'passed': a('bool', '            checkPass();', 'checkPass delegate result.'),
        'ops': a('Array', '            checkPass();', 'Kick ops from the checkPass delegate.'),
        'currently_kicking_cleared': a('bool', '            checkPass();', 'currentlyKicking cleared flag from the checkPass delegate.'),
        'task_cancelled': a('bool', '            checkPass();', 'Task cancel flag from the checkPass delegate.'),
    }
    return method_inputs, method_outputs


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
        ('N2753', OWNER, 'source_net_server_vote_session_vote_state', JAVA_FILE, 'mindustry.core.NetServer.VoteSession', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed NetServer.VoteSession.vote(Player, int) state from NetServer.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed NetServer.VoteSession.vote(Player, int) state from NetServer.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2753', {})
    source_symbols.upsert_source_slice(GODOT, 'N2753', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.NetServer.VoteSession'),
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
