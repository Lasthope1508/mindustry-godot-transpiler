"""SteamAdmin.fetch(String,Runnable) register (N2905, C8-47 SLOT-C3, canonical-only).

Descriptor frame: Http.get(url).error(...).submit(...) chain; the error leg logs and runs fail keeping old SteamAdminData, the submit leg posts to Core.app where JsonIO.read replaces data and newly banned online players are kicked immediately in player order. A parse throw keeps old data; a null parse result still assigns data=null and then fails on the ban check, leaving data null. Prefix owner N2887 owns the fetch() no-arg delegate only; this body was never ported.
FREE-check at HEAD 75610630: ledger 2368 / registry 23915 before slice, N2905 free, planned files absent, GD symbol source_steam_admin_fetch_url_state 0-hit, java_method exact 0-hit (prefix only N2887 delegate), body literals 0-hit except generic try/catch/brace and the Core.app.post line owned by N2800. Canonical-only: java_source is net/, no mirror contract touched. GD home SourceNetState, after fetchImpl and before isBanned in Java order. Draft lines 46-63 match upstream.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/SteamAdmin.java'
PROOF = '/root/C08SteamAdminFetchUrlProof'
OWNER = 'SourceNetState.source_steam_admin_fetch_url_state'
PREFIX = 'source_steam_admin_fetch_url_state'
TESTS = ['test_c08_steam_admin_fetch_url_registration', 'test_all_c08_steam_admin_fetch_url_input_evidence_is_exact', 'test_steam_admin_fetch_url_state', 'test_reference_graph_and_actual_c08_steam_admin_fetch_url']
SLICE_SOURCES = ['core/src/mindustry/net/SteamAdmin.java']
EXACT_EXPRS = ['    private static void fetch(String url, Runnable fail){', '        Http.get(url)', '        .error(t -> {', '            Log.err("Failed to fetch Steam bans", t);', '            fail.run();', '        }).submit(result -> {', '            String text = result.getResultAsString();', '                    data = JsonIO.read(SteamAdminData.class, text);', '                    //kick newly banned people immediately', '                    Groups.player.each(p -> data.bans.contains(p.uuid()), p -> p.kick(Packets.KickReason.banned));', '                    Log.err("Failed to parse Steam ban data", e);']
JAVA_METHOD = 'SteamAdmin.fetch(String,Runnable)'
JAVA_CLASS = 'mindustry.net.SteamAdmin'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['SteamAdmin.fetch(String,Runnable) Windows Godot proof -- debt in GOAL.md section 5: the N2905 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: Http/JsonIO/Groups.player are callee-result descriptors, bodies not ported here; players are uuid descriptors in iteration order, parsed_is_null models JsonIO.read returning null so data is assigned null before the ban check throws into the same catch, and a fail.run() or getResultAsString() throw is not modeled. Core.app.post line already owned by N2800 and generic try/catch/brace lines owned elsewhere, not re-claimed. Prefix owner N2887 owns only the fetch() delegate overload.', 'FREE-check at HEAD 75610630: java_method exact 0-hit, prefix SteamAdmin.fetch( only N2887 delegate, body literals checked in exact_exprs (Core.app.post owned N2800, generic try/catch/brace owned), registry stem and GD symbol 0-hit, planned files absent, N2905 free, ledger 2368 / registry 23915 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'url': a('String', '    private static void fetch(String url, Runnable fail){', 'Bans URL fetched over Http.'),
        'fail': a('Variant', '            fail.run();', 'Fail callback token run after the error log.'),
        'outcome': a('String', '        Http.get(url)', 'Http outcome descriptor: error leg or submit leg.'),
        'http_error': a('Variant', '            Log.err("Failed to fetch Steam bans", t);', 'Http error descriptor logged before fail runs.'),
        'result_text': a('String', '            String text = result.getResultAsString();', 'Response body text handed to JsonIO.read in the post.'),
        'parse_ok': a('bool', '                    data = JsonIO.read(SteamAdminData.class, text);', 'Whether JsonIO.read returned instead of throwing.'),
        'parsed_is_null': a('bool', '                    data = JsonIO.read(SteamAdminData.class, text);', 'Whether JsonIO.read returned null, assigning data=null before the ban check throws.'),
        'parsed_bans': a('Array', '                    Groups.player.each(p -> data.bans.contains(p.uuid()), p -> p.kick(Packets.KickReason.banned));', 'Ban uuid set from the parsed SteamAdminData.'),
        'parsed_admins': a('Array', '                    data = JsonIO.read(SteamAdminData.class, text);', 'Admin uuid set from the parsed SteamAdminData.'),
        'parse_error': a('Variant', '                    Log.err("Failed to parse Steam ban data", e);', 'Parse or null-data exception descriptor logged in the catch.'),
        'players': a('Array', '                    Groups.player.each(p -> data.bans.contains(p.uuid()), p -> p.kick(Packets.KickReason.banned));', 'Online player uuid descriptors in iteration order.'),
        'old_bans': a('Array', '                    Groups.player.each(p -> data.bans.contains(p.uuid()), p -> p.kick(Packets.KickReason.banned));', 'Ban set of the previous data, kept on error or parse throw.'),
        'old_admins': a('Array', '                    data = JsonIO.read(SteamAdminData.class, text);', 'Admin set of the previous data, kept on error or parse throw.')
    }
    method_outputs = {
        'ops': a('Array', '        Http.get(url)', 'Http chain ops, then error log plus fail, or the app post.'),
        'callback_ops': a('Array', '                    data = JsonIO.read(SteamAdminData.class, text);', 'Posted parse ops: json read, then kicks or the parse error log.'),
        'bans': a('Variant', '                    Groups.player.each(p -> data.bans.contains(p.uuid()), p -> p.kick(Packets.KickReason.banned));', 'Ban set after the call: parsed, old, or null after a null parse.'),
        'admins': a('Variant', '                    data = JsonIO.read(SteamAdminData.class, text);', 'Admin set after the call: parsed, old, or null after a null parse.'),
        'kicked': a('Array', '                    Groups.player.each(p -> data.bans.contains(p.uuid()), p -> p.kick(Packets.KickReason.banned));', 'Online uuids kicked as banned, in player order.')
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
        ('N2905', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2905', {})
    source_symbols.upsert_source_slice(GODOT, 'N2905', dict(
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
