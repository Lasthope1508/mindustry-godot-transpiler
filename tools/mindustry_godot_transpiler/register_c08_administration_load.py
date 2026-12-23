"""Administration.load() register (N2888, C8-44 SLOT-B1, canonical-only).

Settings-load descriptor (settings-frame precedent): loaded=true first, then playerInfo/kickedIPs/bannedIPs/whitelist/subnetBans are overwritten wholesale from Core.settings getJson with empty supplier defaults, and each banned-names regex is compiled CASE_INSENSITIVE and appended to the existing bannedNames list -- compile failures are swallowed per-regex and the list is never cleared first (bug-faithful).
FREE-check at HEAD 27529db8: ledger 2351 / registry 23420 before slice, N2888 free, planned files absent, GD symbol source_administration_load_state 0-hit, java_method/prefix/bare 0-hit. Canonical-only: java_source is net/, no mirror contract touched. GD home SourceAdministrationState.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/Administration.java'
PROOF = '/root/C08AdministrationLoadProof'
OWNER = 'SourceAdministrationState.source_administration_load_state'
PREFIX = 'source_administration_load_state'
TESTS = ['test_c08_administration_load_registration', 'test_all_c08_administration_load_input_evidence_is_exact', 'test_administration_load_state', 'test_reference_graph_and_actual_c08_administration_load']
SLICE_SOURCES = ['core/src/mindustry/net/Administration.java']
EXACT_EXPRS = ['    @SuppressWarnings("unchecked")', '        loaded = true;', '        playerInfo = Core.settings.getJson("player-data", ObjectMap.class, ObjectMap::new);', '        kickedIPs = Core.settings.getJson("ip-kicks", ObjectMap.class, ObjectMap::new);', '        bannedIPs = Core.settings.getJson("ip-bans", Seq.class, Seq::new);', '        whitelist = Core.settings.getJson("whitelist-ids", Seq.class, Seq::new);', '        subnetBans = Core.settings.getJson("banned-subnets", Seq.class, Seq::new);', '        Seq<String> nameRegexes = Core.settings.getJson("banned-names", Seq.class, String.class, Seq::new);', '        for(var regex : nameRegexes){', '                bannedNames.add(Pattern.compile(regex, Pattern.CASE_INSENSITIVE));']
JAVA_METHOD = 'Administration.load()'
JAVA_CLASS = 'mindustry.net.Administration'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Administration.load() Windows Godot proof -- debt in GOAL.md section 5: the N2888 proof runs headless on Linux here and waits for a Windows Godot run.', 'Settings-load descriptor: loaded=true before reads; five fields overwritten in Java order with empty defaults; banned-names regexes compile with CASE_INSENSITIVE (flags 2) and append to the pre-existing bannedNames without clearing, catch(Exception ignored) swallows each bad regex and the loop continues. Generic decl private void load(){ (N2777) and try/catch/brace lines are already exact-owned elsewhere and are not re-claimed. The five zero-credit Administration adapters N3023-N3027 are not touched by this slice.', 'FREE-check at HEAD 27529db8: java_method Administration.load() 0-hit exact/prefix/bare, body literals checked in exact_exprs (generic already-owned lines not re-claimed), registry stem and GD symbol source_administration_load_state 0-hit, planned files absent, N2888 free, ledger 2351 / registry 23420 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'state': a('Dictionary', '        loaded = true;', 'Administration field state mutated in place; banned_names entries append to the existing list.'),
        'settings': a('Dictionary', '        playerInfo = Core.settings.getJson("player-data", ObjectMap.class, ObjectMap::new);', 'Precomputed Core.settings JSON values by settings key; absent keys take the Java supplier defaults (empty ObjectMap/Seq).'),
        'compile_results': a('Array', '                bannedNames.add(Pattern.compile(regex, Pattern.CASE_INSENSITIVE));', 'Precomputed Pattern.compile success per banned-names regex, in order; a failure is swallowed by catch(Exception ignored).')
    }
    method_outputs = {
        'state': a('Dictionary', '        loaded = true;', 'The same Administration state after load.'),
        'loaded': a('bool', '        loaded = true;', 'loaded is set true first, before any settings read.'),
        'player_info': a('Dictionary', '        playerInfo = Core.settings.getJson("player-data", ObjectMap.class, ObjectMap::new);', 'playerInfo overwritten from player-data (default empty map).'),
        'kicked_ips': a('Dictionary', '        kickedIPs = Core.settings.getJson("ip-kicks", ObjectMap.class, ObjectMap::new);', 'kickedIPs overwritten from ip-kicks (default empty map).'),
        'banned_ips': a('Array', '        bannedIPs = Core.settings.getJson("ip-bans", Seq.class, Seq::new);', 'bannedIPs overwritten from ip-bans (default empty Seq).'),
        'whitelist': a('Array', '        whitelist = Core.settings.getJson("whitelist-ids", Seq.class, Seq::new);', 'whitelist overwritten from whitelist-ids (default empty Seq).'),
        'subnet_bans': a('Array', '        subnetBans = Core.settings.getJson("banned-subnets", Seq.class, Seq::new);', 'subnetBans overwritten from banned-subnets (default empty Seq).'),
        'banned_names': a('Array', '                bannedNames.add(Pattern.compile(regex, Pattern.CASE_INSENSITIVE));', 'Compiled banned-names patterns appended (flags 2 = CASE_INSENSITIVE) to the existing bannedNames list, which is never cleared first.'),
        'ops': a('Array', '        loaded = true;', 'Settings read order: player-data, ip-kicks, ip-bans, whitelist-ids, banned-subnets, banned-names.'),
        'modified': a('bool', '        loaded = true;', 'modified is not touched by load().')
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
        ('N2888', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2888', {})
    source_symbols.upsert_source_slice(GODOT, 'N2888', dict(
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
