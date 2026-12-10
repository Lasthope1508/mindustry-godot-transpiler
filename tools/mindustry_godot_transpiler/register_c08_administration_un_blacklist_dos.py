"""Register Administration.unBlacklistDos(String) (N2684, bundled).

Administration.unBlacklistDos(String) (core/src/mindustry/net/Administration.java) is one of the fourteen bundled
methods of N2684 (batch C8-41, C8-33 SLOT-A1, Tier A, CANONICAL-ONLY):
public synchronized void unBlacklistDos(String address){
dosBlacklist.remove(address);
on `public class Administration{`
(Administration.java). Frame (draft C8-33 SLOT-A1): dos_blacklist is the precomputed ObjectSet as an Array; address is the argument. GD duplicates and erases; the synchronized qualifier is not modeled.

NOT a twin-register: java_method `Administration.unBlacklistDos(String)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_administration_un_blacklist_dos_state` symbols before this slice. No twin-register needed.
The class line is decl-share, not a body twin. One slice source
for the method itself: core/src/mindustry/net/Administration.java.

Bundled-slice note: this script registers ONLY Administration.unBlacklistDos(String). The other
thirteen methods of N2684 (SaveVersion.addCustomChunk(String, CustomChunk); Mods.getMod(Class); Mods.addParseListener(ParseListener); DataManager.getMissingAssets(); DataManager.clearGeneratedImages(); DataAssetCache.addOverride(String, Fi); ModClassLoader.addChild(ClassLoader); Net.setClientConnected(); Net.getCurrentStream(); Net.setConnectFilter(ServerConnectFilter); Administration.blacklistDos(String); Administration.addChatFilter(ChatFilter); Administration.addActionFilter(ActionFilter)) have their own register scripts
and merge into the SAME N2684 ledger entry (combined java_method /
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
JAVA_FILE = 'core/src/mindustry/net/Administration.java'
PROOF = '/root/C08AdministrationUnBlacklistDosProof'
OWNER = 'SourceAdministrationState.source_administration_un_blacklist_dos_state'
TESTS = ['test_c08_administration_un_blacklist_dos_registration', 'test_all_c08_administration_un_blacklist_dos_input_evidence_is_exact', 'test_administration_un_blacklist_dos_state', 'test_reference_graph_and_actual_c08_administration_un_blacklist_dos']
SLICE_SOURCES = ['core/src/mindustry/net/Administration.java']
EXACT_EXPRS = ['    public synchronized void unBlacklistDos(String address){', '        dosBlacklist.remove(address);', 'public class Administration{']
JAVA_METHOD = 'Administration.unBlacklistDos(String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Administration.unBlacklistDos(String) Windows Godot proof -- debt in GOAL.md section 5: the N2684 proof runs headless on Linux here and waits for a Windows Godot run.', 'Administration.unBlacklistDos(String) is CLEAN, verified at HEAD d3720595: java_method `Administration.unBlacklistDos(String)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs (children.add(child) substring in N2680 is MapObjective.child, a different receiver and method), so the decl+body pair is clean. The registry has 0 `source_administration_un_blacklist_dos_state` symbols before this slice. No twin-register needed.', 'Frame (C8-33 SLOT-A1): dos_blacklist is the precomputed ObjectSet as an Array; address is the argument. GD duplicates and erases; the synchronized qualifier is not modeled.', 'Removing an absent address is a no-op; membership is case-sensitive.', 'The other thirteen methods of the N2684 bundle (SaveVersion.addCustomChunk(String, CustomChunk); Mods.getMod(Class); Mods.addParseListener(ParseListener); DataManager.getMissingAssets(); DataManager.clearGeneratedImages(); DataAssetCache.addOverride(String, Fi); ModClassLoader.addChild(ClassLoader); Net.setClientConnected(); Net.getCurrentStream(); Net.setConnectFilter(ServerConnectFilter); Administration.blacklistDos(String); Administration.addChatFilter(ChatFilter); Administration.addActionFilter(ActionFilter)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Administration.unBlacklistDos(String).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2684.']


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
        'dos_blacklist': a('Array', '        dosBlacklist.remove(address);', 'The precomputed dosBlacklist ObjectSet as an Array of addresses, no duplicates.'),
        'address': a('String', '    public synchronized void unBlacklistDos(String address){', 'The address argument (Administration.java:99).'),
    }
    method_outputs = {
        'dos_blacklist': a('Array', '        dosBlacklist.remove(address);', 'The blacklist after the remove (Administration.java:100): a fresh Array, the input unmutated.'),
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
        ('N2684', OWNER, 'source_administration_un_blacklist_dos', JAVA_FILE, 'mindustry.net.Administration', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Administration.unBlacklistDos(String) state from Administration.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Administration.unBlacklistDos(String) state from Administration.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2684', {})
    source_symbols.upsert_source_slice(GODOT, 'N2684', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.net.Administration'),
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
