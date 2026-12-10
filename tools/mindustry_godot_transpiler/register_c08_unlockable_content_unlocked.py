"""Register UnlockableContent.unlocked() (N2678, bundled).

UnlockableContent.unlocked() (UnlockableContent.java:277-281) is one of the three bundled
methods of N2678 (batch C8-40, C8-32 SLOT-B13, Tier B, CANONICAL-ONLY):
    public boolean unlocked(){
        return net != null && net.client() ?
            alwaysUnlocked || unlocked || state.rules.researched.contains(this) :
            unlocked || alwaysUnlocked;
    }
on `public abstract class UnlockableContent extends MappableContent{`
(UnlockableContent.java:25). Frame (draft C8-32 SLOT-B13): net_is_client is the precomputed net != null && net.client() bool (net null reads false; the Net.client() callee body is NOT quoted or ported here -- it stays twin-pending via N804, call-line only); researched_contains is the precomputed state.rules.researched.contains(this) bool; unlocked and always_unlocked are the two content fields. Unlike unlockedHost (same slice), the client branch DOES read the unlocked field. The live UnlockableContent, Net, GameState and Rules are never carried into the frame.

NOT a twin-register: java_method `UnlockableContent.unlocked()` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs; the decl line `public boolean unlocked(){` substring-matches Sector.unlocked() in N2673 (different class), so the decl+body pair is clean. The registry has 0 `source_unlockable_content_unlocked_state` symbols before this slice. No twin-register needed.
The class line is decl-share, not a body twin. One slice source
for the method itself: core/src/mindustry/ctype/UnlockableContent.java.
unlockedNowHost() (Java 261) is NOT included -- its decl+return
pair is owned by N2124 (twin-pending); locked() stays F4 and
researchRequirements() stays twin-pending (N1311/N1312).

Bundled-slice note: this script registers ONLY UnlockableContent.unlocked(). The other
two methods of N2678 (UnlockableContent.unlockedHost(), UnlockableContent.unlockedNow()) have their own register scripts
and merge into the SAME N2678 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in Java order. CANONICAL-ONLY: java_source is under
ctype/, not /type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/ctype/UnlockableContent.java'
PROOF = '/root/C08UnlockableContentUnlockedProof'
OWNER = 'SourceContentRegistryRuntimeState.source_unlockable_content_unlocked_state'
TESTS = ['test_c08_unlockable_content_unlocked_registration', 'test_all_c08_unlockable_content_unlocked_input_evidence_is_exact', 'test_unlockable_content_unlocked_state', 'test_reference_graph_and_actual_c08_unlockable_content_unlocked']
SLICE_SOURCES = ['core/src/mindustry/ctype/UnlockableContent.java']
EXACT_EXPRS = ['    public boolean unlocked(){', '        return net != null && net.client() ?', '            alwaysUnlocked || unlocked || state.rules.researched.contains(this) :', '            unlocked || alwaysUnlocked;', 'public abstract class UnlockableContent extends MappableContent{']
JAVA_METHOD = 'UnlockableContent.unlocked()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['UnlockableContent.unlocked() Windows Godot proof -- debt in GOAL.md section 5: the N2678 proof runs headless on Linux here and waits for a Windows Godot run.', 'UnlockableContent.unlocked() is CLEAN, verified at HEAD b2ba4e81: java_method `UnlockableContent.unlocked()` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs; the decl line `public boolean unlocked(){` substring-matches Sector.unlocked() in N2673 (different class), so the decl+body pair is clean. The registry has 0 `source_unlockable_content_unlocked_state` symbols before this slice. No twin-register needed.', 'Frame (C8-32 SLOT-B13): net_is_client is the precomputed net != null && net.client() bool (net null reads false; the Net.client() callee body is NOT quoted or ported here -- it stays twin-pending via N804, call-line only); researched_contains is the precomputed state.rules.researched.contains(this) bool; unlocked and always_unlocked are the two content fields. Unlike unlockedHost (same slice), the client branch DOES read the unlocked field. The live UnlockableContent, Net, GameState and Rules are never carried into the frame.', 'UnlockableContent.unlocked() client branch reads alwaysUnlocked || unlocked || researched -- the unlocked field counts on a client (unlike unlockedHost, same slice); the proof pins this contrast.', 'UnlockableContent.unlockedNowHost() (UnlockableContent.java:261-263) is NOT ported in N2678 -- its decl+return pair is owned by N2124 as exact_expr (twin, awaiting group twin-register approval); its body is not quoted in this slice exact_exprs. locked() stays F4 frame-blocked and researchRequirements() stays twin-pending via N1311/N1312.', 'The other two methods of the N2678 bundle (UnlockableContent.unlockedHost(), UnlockableContent.unlockedNow()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY UnlockableContent.unlocked().', 'CANONICAL-ONLY bundle (java_source under ctype/, not /type/): no mirror contract is created in the type JSONs for N2678.']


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
        'net_is_client': a('bool', '        return net != null && net.client() ?', 'The precomputed net != null && net.client() bool (UnlockableContent.java:278): net null reads false. The Net.client() callee body is NOT quoted or ported here -- it stays twin-pending via N804; the frame passes the bool.'),
        'researched_contains': a('bool', '            alwaysUnlocked || unlocked || state.rules.researched.contains(this) :', 'The precomputed state.rules.researched.contains(this) bool (UnlockableContent.java:279): whether the host researched set contains this content. The live Rules are never carried into the frame.'),
        'unlocked': a('bool', '            unlocked || alwaysUnlocked;', 'The unlocked field bool (UnlockableContent.java:279-280): whether this content is unlocked locally. Read on both branches.'),
        'always_unlocked': a('bool', '            unlocked || alwaysUnlocked;', 'The alwaysUnlocked field bool (UnlockableContent.java:279-280): whether this content is always unlocked. Read on both branches.'),
    }
    method_outputs = {
        'unlocked': a('bool', '            unlocked || alwaysUnlocked;', 'The unlocked output (UnlockableContent.java:277-281).'),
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
        ('N2678', OWNER, 'source_unlockable_content_unlocked', JAVA_FILE, 'mindustry.ctype.UnlockableContent', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed UnlockableContent.unlocked() state from UnlockableContent.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed UnlockableContent.unlocked() state from UnlockableContent.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2678', {})
    source_symbols.upsert_source_slice(GODOT, 'N2678', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.ctype.UnlockableContent'),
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
