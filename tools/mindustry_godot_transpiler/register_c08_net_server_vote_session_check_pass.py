"""NetServer.VoteSession.checkPass() register (N2753, bundled).

NetServer.VoteSession.checkPass() (core/src/mindustry/core/NetServer.java:1335-1344) is one of the two bundled methods of N2753 (batch C8-55, C8-36 SLOT-C2, Tier C, CANONICAL-ONLY), the last slot of research C8-36.
Frame (draft C8-36 SLOT-C2): threshold votes >= votesRequired delegated to the already-ported sibling GD function (its exact_exprs are not re-quoted); on pass the message is built in GD (kick_duration / 60 truncating), player uuid list descriptor emits kick ops for uuids equal to the target uuid, currentlyKicking clear and task cancel are flags; below threshold message is null with no ops.
NetServer Tier A/B stays on the VM line: this method was slotted in research C8-36 before the net Tier-C transfer and is NOT part of the 62-method net Tier-C cluster transferred to the Windows line.

NOT a twin-register: java_method is 0-hit in the ledger (exact inner-class, shorthand and raw-type forms) and every distinctive decl/body line is 0-hit in ledger exact_exprs; the VoteSession class line is decl-share only, so the decl+body pair is clean. No twin-register needed.
One slice source for the method itself: core/src/mindustry/core/NetServer.java.

Bundled-slice note: this script registers ONLY NetServer.VoteSession.checkPass(). The other method of N2753 (NetServer.VoteSession.vote(Player, int)) has its own register script and merges into the SAME N2753 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created in the type JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/NetServer.java'
PROOF = '/root/C08NetServerVoteSessionCheckPassProof'
OWNER = 'SourceNetState.source_net_server_vote_session_check_pass_state'
TESTS = ['test_c08_net_server_vote_session_check_pass_registration', 'test_all_c08_net_server_vote_session_check_pass_input_evidence_is_exact', 'test_net_server_vote_session_check_pass_state', 'test_reference_graph_and_actual_c08_net_server_vote_session_check_pass']
SLICE_SOURCES = ['core/src/mindustry/core/NetServer.java']
EXACT_EXPRS = ['    public class VoteSession{', '        boolean checkPass(){', '            if(votes >= votesRequired()){', '                Call.sendMessage(Strings.format("[orange]Vote passed.[scarlet] @[orange] will be banned from the server for @ minutes.", target.name, (kickDuration / 60)));', '                Groups.player.each(p -> p.uuid().equals(target.uuid()), p -> p.kick(KickReason.vote, kickDuration * 1000));', '                currentlyKicking = null;', '                task.cancel();', '                return true;', '            return false;']
JAVA_METHOD = 'NetServer.VoteSession.checkPass()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['NetServer.VoteSession.checkPass() Windows Godot proof -- debt in GOAL.md section 5: the N2753 proof runs headless on Linux here and waits for a Windows Godot run.', 'NetServer.VoteSession.checkPass() is CLEAN, verified at HEAD 41e9a0fa: java_method is 0-hit in the ledger (exact inner-class, shorthand and raw-type forms) and every distinctive decl/body line is 0-hit in ledger exact_exprs; the VoteSession class line is decl-share only. No twin-register needed.', 'Frame (C8-36 SLOT-C2): threshold via votesRequired sibling delegate; message built in GD; kick ops for matching uuids in list order; currentlyKicking/task-cancel flags; null message below threshold.', 'NetServer Tier A/B stays on the VM line: VoteSession.checkPass was slotted in research C8-36 and is not part of the net Tier-C transfer to the Windows line.', 'The other method of the N2753 bundle is a separate GD function in the same slice, with its own register script -- this script ports ONLY NetServer.VoteSession.checkPass().', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2753.']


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
        'votes': a('int', '        int votes;', 'Current vote total.'),
        'player_count': a('int', '            if(votes >= votesRequired()){', 'Groups.player.size() for the votesRequired sibling delegate.'),
        'target_name': a('String', '                Call.sendMessage(Strings.format("[orange]Vote passed.[scarlet] @[orange] will be banned from the server for @ minutes.", target.name, (kickDuration / 60)));', 'Target player name for the pass message.'),
        'target_uuid': a('String', '                Groups.player.each(p -> p.uuid().equals(target.uuid()), p -> p.kick(KickReason.vote, kickDuration * 1000));', 'Target uuid matched against the player list.'),
        'players': a('Array', '                Groups.player.each(p -> p.uuid().equals(target.uuid()), p -> p.kick(KickReason.vote, kickDuration * 1000));', 'Player uuid list in Groups.player order.'),
        'kick_duration': a('int', '                Groups.player.each(p -> p.uuid().equals(target.uuid()), p -> p.kick(KickReason.vote, kickDuration * 1000));', 'kickDuration seconds; message uses /60, kick uses *1000 ms.'),
    }
    method_outputs = {
        'passed': a('bool', '                return true;', 'True when votes reached the threshold.'),
        'message': a('Variant', '                Call.sendMessage(Strings.format("[orange]Vote passed.[scarlet] @[orange] will be banned from the server for @ minutes.", target.name, (kickDuration / 60)));', 'Pass message text built in GD, null below threshold.'),
        'ops': a('Array', '                Groups.player.each(p -> p.uuid().equals(target.uuid()), p -> p.kick(KickReason.vote, kickDuration * 1000));', 'Kick ops [kick, uuid, vote, duration_ms] in list order.'),
        'currently_kicking_cleared': a('bool', '                currentlyKicking = null;', 'currentlyKicking cleared on pass.'),
        'task_cancelled': a('bool', '                task.cancel();', 'Session task cancelled on pass.'),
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
        ('N2753', OWNER, 'source_net_server_vote_session_check_pass_state', JAVA_FILE, 'mindustry.core.NetServer.VoteSession', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed NetServer.VoteSession.checkPass() state from NetServer.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed NetServer.VoteSession.checkPass() state from NetServer.java.'))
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
