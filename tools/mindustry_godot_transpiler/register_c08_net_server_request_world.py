"""NetServer.requestWorld(Player) register (N2756, bundled).

NetServer.requestWorld(Player) (core/src/mindustry/core/NetServer.java) is one of the eleven bundled
methods of N2756 (batch C8-56 slice 1/5, research C8-37 SLOT-A3, Tier A,
CANONICAL-ONLY). Frame: 4-flag guard verbatim (!begun || determining || !receiving || connected returns); send leg clears receiving_assets then send_world_data descriptor, player identity.

NOT a twin-register: java_method `NetServer.requestWorld(Player)` is 0-hit in the ledger (exact,
shorthand and raw-type forms) and every distinctive body line is 0-hit as a
full exact_expr line, so the decl+body pair is clean. Generic shared lines
(decl/brace shapes also quoted by earlier slices) are not twins. The registry
has 0 `source_net_server_request_world` symbols before this slice. No twin-register needed.
NetServer/GameService/PerfCounter Tier A stays on the VM line; this method is
not part of the net Tier-C transfer to the Windows line.
One slice source for the method itself: core/src/mindustry/core/NetServer.java.

Bundled-slice note: this script registers ONLY NetServer.requestWorld(Player). The other
methods of N2756 have their own register scripts
and merge into the SAME N2756 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/NetServer.java'
PROOF = '/root/C08NetServerRequestWorldProof'
OWNER = 'SourceNetState.source_net_server_request_world_state'
TESTS = ['test_c08_net_server_request_world_registration', 'test_all_c08_net_server_request_world_input_evidence_is_exact', 'test_net_server_request_world_state', 'test_reference_graph_and_actual_c08_net_server_request_world']
SLICE_SOURCES = ['core/src/mindustry/core/NetServer.java']
EXACT_EXPRS = ['    @Remote(targets = Loc.client, priority = PacketPriority.high)', '    public static void requestWorld(Player player){', '        if(!player.con.hasBegunConnecting || player.con.determiningAssets || !player.con.receivingAssets || player.con.hasConnected) return;', '        player.con.receivingAssets = false;', '        netServer.sendWorldData(player);', '    }']
JAVA_METHOD = 'NetServer.requestWorld(Player)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['NetServer.requestWorld(Player) Windows Godot proof -- debt in GOAL.md section 5: the N2756 proof runs headless on Linux here and waits for a Windows Godot run.', 'NetServer.requestWorld(Player) is CLEAN, verified at HEAD d31bf3f2: java_method exact/shorthand/raw-type 0-hit in the ledger and every distinctive body line 0-hit as a full exact_expr line, so the decl+body pair is clean. Generic shared decl/brace lines quoted by earlier slices are not twins (PerfCounter begin/end decls share the generic shape with World.Context begin/end in N2737 -- decl-share only). Registry stem source_net_server_request_world 0-hit before this slice. No twin-register needed.', 'Frame: 4-flag guard verbatim (!begun || determining || !receiving || connected returns); send leg clears receiving_assets then send_world_data descriptor, player identity. (research C8-37 SLOT-A3 descriptor-frame).', 'NetServer/GameService/PerfCounter Tier A stays on the VM line; NetServer.requestWorld(Player) is not part of the net Tier-C transfer to the Windows line.', 'The other methods of the N2756 bundle (GameService.completeAchievement(String), GameService.clearAchievement(String), GameService.setStat(String, int), GameService.storeStats(), PerfCounter.begin(), PerfCounter.end(), PerfCounter.valueMs(), NetServer.requestDebugStatus(Player), NetServer.requestWorld(Player), NetServer.buildHealthUpdate(Building), NetServer.kickAll(KickReason)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY NetServer.requestWorld(Player).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2756.']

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
        'player': a('Variant', '    public static void requestWorld(Player player){', 'Player descriptor; identity passthrough into the send op.'),
        'has_begun_connecting': a('bool', '        if(!player.con.hasBegunConnecting || player.con.determiningAssets || !player.con.receivingAssets || player.con.hasConnected) return;', 'player.con.hasBegunConnecting; false trips the guard.'),
        'determining_assets': a('bool', '        if(!player.con.hasBegunConnecting || player.con.determiningAssets || !player.con.receivingAssets || player.con.hasConnected) return;', 'player.con.determiningAssets; true trips the guard.'),
        'receiving_assets': a('bool', '        player.con.receivingAssets = false;', 'player.con.receivingAssets; false trips the guard, cleared on the send leg.'),
        'has_connected': a('bool', '        if(!player.con.hasBegunConnecting || player.con.determiningAssets || !player.con.receivingAssets || player.con.hasConnected) return;', 'player.con.hasConnected; true trips the guard.'),
    }
    method_outputs = {
        'requested': a('bool', '        netServer.sendWorldData(player);', 'Whether the guard passed and sendWorldData fired.'),
        'receiving_assets': a('bool', '        player.con.receivingAssets = false;', 'receivingAssets after the call: false on the send leg, unchanged on the guard leg.'),
        'ops': a('Array', '        netServer.sendWorldData(player);', 'send_world_data descriptor on the send leg, empty on the guard leg.'),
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
        ('N2756', OWNER, 'source_net_server_request_world', JAVA_FILE, 'mindustry.core.NetServer', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed NetServer.requestWorld(Player) state from NetServer.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed NetServer.requestWorld(Player) state from NetServer.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2756', {})
    source_symbols.upsert_source_slice(GODOT, 'N2756', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.NetServer'),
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
