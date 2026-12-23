"""Administration.banPlayer(String) register (N2887, C8-44 SLOT-A1, canonical-only).

Delegate short-circuit frame: banPlayerID(uuid) runs first and a true result returns immediately without touching getInfo or banPlayerIP. Only on a false ID leg does getInfo(uuid).lastIP feed banPlayerIP; getInfo is getCreateInfo, so an absent PlayerInfo is created (and saved) with lastIP "<unknown>", which is then IP-banned literally. Frame supplies both callee results and the info presence/lastIP precomputed; ops pin evaluation order.
FREE-check at HEAD 1b83ebe7: ledger 2350 / registry 23392 before slice, N2887 free, planned files absent, GD symbol source_administration_ban_player_state 0-hit. Canonical-only: java_source is net/, no mirror contract touched. GD home SourceAdministrationState.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/Administration.java'
PROOF = '/root/C08AdministrationBanPlayerProof'
OWNER = 'SourceAdministrationState.source_administration_ban_player_state'
PREFIX = 'source_administration_ban_player_state'
TESTS = ['test_c08_administration_ban_player_registration', 'test_all_c08_administration_ban_player_input_evidence_is_exact', 'test_administration_ban_player_state', 'test_reference_graph_and_actual_c08_administration_ban_player']
SLICE_SOURCES = ['core/src/mindustry/net/Administration.java']
EXACT_EXPRS = ['    public boolean banPlayer(String uuid){', '        return banPlayerID(uuid) || banPlayerIP(getInfo(uuid).lastIP);']
JAVA_METHOD = 'Administration.banPlayer(String)'
JAVA_CLASS = 'mindustry.net.Administration'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Administration.banPlayer(String) Windows Godot proof -- debt in GOAL.md section 5: the N2887 proof runs headless on Linux here and waits for a Windows Godot run.', 'Short-circuit delegate: banPlayerID(uuid) true returns true with ops [ban_player_id] only -- getInfo/banPlayerIP never evaluate. False ID leg evaluates getInfo(uuid).lastIP then banPlayerIP(lastIP); getInfo delegates to getCreateInfo, so absent info is created with lastIP "<unknown>" and that literal is passed to banPlayerIP. Callee bodies are the N3024/N3025 adapters, not re-ported here.', 'FREE-check at HEAD 1b83ebe7: java_method Administration.banPlayer(String) 0-hit exact/prefix/bare (except twin evidence noted), body literals checked in exact_exprs, registry stem and GD symbol source_administration_ban_player_state 0-hit, planned files absent, N2887 free, ledger 2350 / registry 23392 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'uuid': a('String', '    public boolean banPlayer(String uuid){', 'Player UUID passed to banPlayerID and getInfo.'),
        'ban_id_result': a('bool', '        return banPlayerID(uuid) || banPlayerIP(getInfo(uuid).lastIP);', 'Precomputed banPlayerID(uuid) result; true short-circuits the IP leg.'),
        'info_present': a('bool', '        return banPlayerID(uuid) || banPlayerIP(getInfo(uuid).lastIP);', 'Whether getInfo(uuid) finds an existing PlayerInfo; absent info is created by getCreateInfo with lastIP "<unknown>".'),
        'last_ip': a('Variant', '        return banPlayerID(uuid) || banPlayerIP(getInfo(uuid).lastIP);', 'Precomputed getInfo(uuid).lastIP when info is present.'),
        'ban_ip_result': a('bool', '        return banPlayerID(uuid) || banPlayerIP(getInfo(uuid).lastIP);', 'Precomputed banPlayerIP(lastIP) result, only evaluated when the ID leg is false.')
    }
    method_outputs = {
        'banned': a('bool', '        return banPlayerID(uuid) || banPlayerIP(getInfo(uuid).lastIP);', 'banPlayerID(uuid) || banPlayerIP(getInfo(uuid).lastIP) with Java short-circuit.'),
        'ops': a('Array', '        return banPlayerID(uuid) || banPlayerIP(getInfo(uuid).lastIP);', 'Call order: ban_player_id first; get_info and ban_player_ip only when the ID leg is false.'),
        'ip_leg_evaluated': a('bool', '        return banPlayerID(uuid) || banPlayerIP(getInfo(uuid).lastIP);', 'False when banPlayerID already returned true (|| short-circuit).'),
        'info_created': a('bool', '        return banPlayerID(uuid) || banPlayerIP(getInfo(uuid).lastIP);', 'True when the IP leg runs and getInfo had to create the PlayerInfo (lastIP defaults to "<unknown>").')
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
        ('N2887', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2887', {})
    source_symbols.upsert_source_slice(GODOT, 'N2887', dict(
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
