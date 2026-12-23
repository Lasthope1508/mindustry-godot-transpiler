"""SteamAdmin.fetchImpl(String) register (N2905, C8-47 SLOT-C3, canonical-only).

Descriptor frame: fetch(githubURL) runs first with a fail leg retrying steamBansURLs[1] then a no-op; only afterwards the repeating checkInterval (60f * 5f = 300s) Timer is scheduled, once only via the scheduled flag set before scheduling. A synchronous fetch failure leaves the timer unscheduled.
FREE-check at HEAD 75610630: ledger 2368 / registry 23915 before slice, N2905 free, planned files absent, GD symbol source_steam_admin_fetch_impl_state 0-hit, java_method exact/prefix 0-hit, body literals 0-hit. Canonical-only: java_source is net/, no mirror contract touched. GD home SourceNetState, after fetch(boolean) and before fetch(String,Runnable) in Java order. Draft lines 38-44 match upstream; checkInterval field line 15 claimed as the 300s evidence.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/SteamAdmin.java'
PROOF = '/root/C08SteamAdminFetchImplProof'
OWNER = 'SourceNetState.source_steam_admin_fetch_impl_state'
PREFIX = 'source_steam_admin_fetch_impl_state'
TESTS = ['test_c08_steam_admin_fetch_impl_registration', 'test_all_c08_steam_admin_fetch_impl_input_evidence_is_exact', 'test_steam_admin_fetch_impl_state', 'test_reference_graph_and_actual_c08_steam_admin_fetch_impl']
SLICE_SOURCES = ['core/src/mindustry/net/SteamAdmin.java']
EXACT_EXPRS = ['    private static final float checkInterval = 60f * 5f;', '    private static void fetchImpl(String githubURL){', '        fetch(githubURL, () -> fetch(Vars.steamBansURLs[1], () -> {}));', '        if(!scheduled){', '            scheduled = true;', '            Timer.schedule(SteamAdmin::fetch, checkInterval, checkInterval);']
JAVA_METHOD = 'SteamAdmin.fetchImpl(String)'
JAVA_CLASS = 'mindustry.net.SteamAdmin'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['SteamAdmin.fetchImpl(String) Windows Godot proof -- debt in GOAL.md section 5: the N2905 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: fetch/Timer are callee-result descriptors, bodies not ported here; the fail runnable is modeled as a nested fetch descriptor for steamBansURLs[1] with a no-op fail, checkInterval pins 300.0 for both delay and interval, and a Timer.schedule failure after scheduled=true is not modeled. SteamAdmin::fetch is the no-arg delegate owned by N2887.', 'FREE-check at HEAD 75610630: java_method exact/prefix 0-hit, body literals checked in exact_exprs (all unowned), registry stem and GD symbol 0-hit, planned files absent, N2905 free, ledger 2368 / registry 23915 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'github_url': a('String', '    private static void fetchImpl(String githubURL){', 'Primary bans URL handed to fetch first.'),
        'url1': a('String', '        fetch(githubURL, () -> fetch(Vars.steamBansURLs[1], () -> {}));', 'Vars.steamBansURLs[1], retried by the fail leg before giving up.'),
        'scheduled': a('bool', '        if(!scheduled){', 'Current scheduled flag gating the one-time Timer schedule.'),
        'fetch_error': a('Variant', '        fetch(githubURL, () -> fetch(Vars.steamBansURLs[1], () -> {}));', 'Synchronous fetch failure descriptor; leaves the timer unscheduled.')
    }
    method_outputs = {
        'ops': a('Array', '        fetch(githubURL, () -> fetch(Vars.steamBansURLs[1], () -> {}));', 'Fetch with nested fail chain, then the one-time timer schedule.'),
        'scheduled': a('bool', '            scheduled = true;', 'Scheduled flag after the call; set before Timer.schedule.'),
        'error': a('Variant', '    private static void fetchImpl(String githubURL){', 'Propagated synchronous fetch error descriptor, else null.')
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
