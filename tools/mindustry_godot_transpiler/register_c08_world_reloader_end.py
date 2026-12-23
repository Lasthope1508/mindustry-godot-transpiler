"""WorldReloader.end() register (N2906, C8-47 SLOT-C4, canonical-only).

Descriptor frame: a non-server instance does nothing; otherwise each stored player with a connection is reset, gets the saved admin flag back, in pvp is team-assigned with a SeqIterable over the whole stored players list, then receives world and assets in list order. Null-connection players are skipped before the pvp flag is read. began, wasServer and players are never reset.
FREE-check at HEAD 7b27ce36: ledger 2369 / registry 23951 before slice, N2906 free, planned files absent, GD symbol source_world_reloader_end_state 0-hit, java_method exact/prefix 0-hit, distinctive body literals 0-hit (generic decl/brace lines owned by N2737/N2756 and others, deferred not re-claimed). Canonical-only: java_source is net/, no mirror contract touched. GD home SourceNetState, after begin in Java order at the end of the file. Draft lines 46-60 match upstream.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/WorldReloader.java'
PROOF = '/root/C08WorldReloaderEndProof'
OWNER = 'SourceNetState.source_world_reloader_end_state'
PREFIX = 'source_world_reloader_end_state'
TESTS = ['test_c08_world_reloader_end_registration', 'test_all_c08_world_reloader_end_input_evidence_is_exact', 'test_world_reloader_end_state', 'test_reference_graph_and_actual_c08_world_reloader_end']
SLICE_SOURCES = ['core/src/mindustry/net/WorldReloader.java']
EXACT_EXPRS = ['        if(wasServer){', '            for(Player p : players){', '                if(p.con == null) continue;', '                boolean wasAdmin = p.admin;', '                p.reset();', '                p.admin = wasAdmin;', '                if(state.rules.pvp){', '                    p.team(netServer.assignTeam(p, new SeqIterable<>(players)));', '                netServer.sendWorldAndAssets(p);']
JAVA_METHOD = 'WorldReloader.end()'
JAVA_CLASS = 'mindustry.net.WorldReloader'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['WorldReloader.end() Windows Godot proof -- debt in GOAL.md section 5: the N2906 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: Player/netServer/state are callee-result descriptors, bodies not ported here; stored players are identity, con, admin and assigned_team descriptors in list order, assigned_team being the assignTeam callee result. The SeqIterable argument is the whole stored identity list including skipped and duplicate players. pvp is read only after the null-con skip, so an all-skipped or non-server call never evaluates it. began, wasServer and the stored list are never reset or cleared here. Decl and brace lines are generic lines already owned elsewhere (N2737/N2756), not re-claimed.', 'FREE-check at HEAD 7b27ce36: java_method exact/prefix 0-hit, body literals checked in exact_exprs (distinctive lines unowned; generic decl/brace lines owned), registry stem and GD symbol 0-hit, planned files absent, N2906 free, ledger 2369 / registry 23951 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'was_server': a('bool', '        if(wasServer){', 'Stored wasServer flag; false makes the whole call a no-op.'),
        'began': a('bool', '    public void end(){', 'Stored began flag, passed through untouched.'),
        'players': a('Array', '            for(Player p : players){', 'Stored player identity, con, admin and assigned_team descriptors in list order.'),
        'pvp': a('bool', '                if(state.rules.pvp){', 'state.rules.pvp flag, read only for a player with a connection.'),
    }
    method_outputs = {
        'ops': a('Array', '                netServer.sendWorldAndAssets(p);', 'Ordered per-player ops: reset, admin restore, optional team assign, send world and assets.'),
        'processed': a('Array', '                netServer.sendWorldAndAssets(p);', 'Player identities sent world data, in list order, duplicates kept.'),
        'skipped': a('Array', '                if(p.con == null) continue;', 'Player identities skipped for a null connection.'),
        'admin_after': a('Array', '                p.admin = wasAdmin;', 'Identity plus restored admin flag per processed player.'),
        'teams': a('Array', '                    p.team(netServer.assignTeam(p, new SeqIterable<>(players)));', 'Identity plus assigned team per processed player, pvp only.'),
        'pvp_evaluated': a('bool', '                if(state.rules.pvp){', 'Whether the pvp flag was read; only past a null-con skip on a server.'),
        'began': a('bool', '    public void end(){', 'began after the call, never reset.'),
        'was_server': a('bool', '        if(wasServer){', 'wasServer after the call, never reset.'),
        'players': a('Array', '            for(Player p : players){', 'Stored player identities after the call, never cleared.'),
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
        ('N2906', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2906', {})
    source_symbols.upsert_source_slice(GODOT, 'N2906', dict(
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
