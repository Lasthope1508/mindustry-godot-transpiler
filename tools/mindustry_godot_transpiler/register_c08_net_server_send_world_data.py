"""NetServer.sendWorldData(Player) (N2770, bundled).

NetServer.sendWorldData(Player) is one of the six NetServer snapshot/world/open
methods of N2770 (research C8-37 SLOT-B13, Tier B,
canonical-only -- core/ has no /type/, nothing
mirrors into the type JSONs).

Frame: stream descriptor: writeWorld (NetworkIO Tier-C of the Windows line not ported or quoted, descriptor-result only) then sendStream WorldStream then debug with verbatim format and formatted size/name/address/uuid args; player identity.

GD home: stem convention -- all six in SourceNetState.gd in Java order (sendWorldAndAssets 319 before votesRequired 515; sendAssetRequirements 527 + sendWorldData 536 after assignTeam 523, before invalid; syncBuilding 671 + requestBlockSnapshot 683 before clientPlanSnapshot 698; openServer 1035 between buildHealthUpdate 1030 and kickAll 1048). Canonical-only: core/ has no /type/, no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD e34902e9 (2026-12-14) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
forms too), the decl+body pair 0-hit in every
slice's exact_exprs, the registry has 0
`source_net_server_send_world_data_state` symbols, planned files
absent, and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
NetServer.sendWorldData(Player). The other five methods of the
bundle have their own register scripts and merge
into the SAME N2770 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N2585 precedent); the merge
is idempotent and order preserving, so the scripts
run in bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/NetServer.java'
PROOF = '/root/C08NetServerSendWorldDataProof'
OWNER = 'SourceNetState.source_net_server_send_world_data_state'
TESTS = ['test_c08_net_server_send_world_data_registration', 'test_all_c08_net_server_send_world_data_input_evidence_is_exact', 'test_net_server_send_world_data_state', 'test_reference_graph_and_actual_c08_net_server_send_world_data']
SLICE_SOURCES = [
    'core/src/mindustry/core/NetServer.java',
]
EXACT_EXPRS = ['    public void sendWorldData(Player player){', '        var stream = new ByteArrayOutputStream();', '        NetworkIO.writeWorld(player, new FastDeflaterOutputStream(stream));', '        player.con.sendStream(new WorldStream(), stream);', '        debug("Packed @ of world data to @ (@ / @)", Strings.formatByteCount(stream.size()), player.name, player.con.address, player.uuid());']
JAVA_METHOD = 'NetServer.sendWorldData(Player)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['NetServer.sendWorldData(Player) Windows Godot proof -- debt in GOAL.md section 5: the N2770 proof runs headless on Linux here and waits for a Windows Godot run.', 'NetServer.sendWorldData(Player) is CLEAN, verified FREE-check 6 steps at HEAD e34902e9 (2026-12-14): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand forms too), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_net_server_send_world_data_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: stream descriptor: writeWorld (NetworkIO Tier-C of the Windows line not ported or quoted, descriptor-result only) then sendStream WorldStream then debug with verbatim format and formatted size/name/address/uuid args; player identity. (research C8-37 SLOT-B13)', 'Canonical-only slice: core/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2761-N2770 precedent). NetworkIO Tier-C bodies belong to the Windows line and are descriptor-results only here, never ported or quoted.', "Bundled-slice note: this script registers ONLY NetServer.sendWorldData(Player). The other five methods of the N2770 bundle (NetServer.syncBuilding(Building), NetServer.requestBlockSnapshot(Player, int), NetServer.sendAssetRequirements(Player), NetServer.sendWorldData(Player), NetServer.sendWorldAndAssets(Player), NetServer.openServer()) have their own register scripts and merge into the SAME N2770 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- all six in SourceNetState.gd in Java order (sendWorldAndAssets 319 before votesRequired 515; sendAssetRequirements 527 + sendWorldData 536 after assignTeam 523, before invalid; syncBuilding 671 + requestBlockSnapshot 683 before clientPlanSnapshot 698; openServer 1035 between buildHealthUpdate 1030 and kickAll 1048). Canonical-only: core/ has no /type/, no mirror.']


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
        'player': a('Variant', '    public void sendWorldData(Player player){', 'Player descriptor; identity preserved.'),
        'formatted_size': a('String', '        debug("Packed @ of world data to @ (@ / @)", Strings.formatByteCount(stream.size()), player.name, player.con.address, player.uuid());', 'formatByteCount(stream.size()) result precomputed.'),
        'player_name': a('String', '        debug("Packed @ of world data to @ (@ / @)", Strings.formatByteCount(stream.size()), player.name, player.con.address, player.uuid());', 'player.name.'),
        'address': a('String', '        debug("Packed @ of world data to @ (@ / @)", Strings.formatByteCount(stream.size()), player.name, player.con.address, player.uuid());', 'player.con.address.'),
        'uuid': a('String', '        debug("Packed @ of world data to @ (@ / @)", Strings.formatByteCount(stream.size()), player.name, player.con.address, player.uuid());', 'player.uuid() result.'),
    }
    method_outputs = {
        'ops': a('Array', '        NetworkIO.writeWorld(player, new FastDeflaterOutputStream(stream));', 'write_world, send_stream world_stream, debug descriptors in Java order.'),
        'player': a('Variant', '    public void sendWorldData(Player player){', 'The same player, identity preserved.'),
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
        ('N2770', OWNER, 'source_net_server_send_world_data_state', JAVA_FILE, 'mindustry.core.NetServer', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed NetServer.sendWorldData(Player) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed NetServer.sendWorldData(Player) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2770', {})
    source_symbols.upsert_source_slice(GODOT, 'N2770', dict(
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
