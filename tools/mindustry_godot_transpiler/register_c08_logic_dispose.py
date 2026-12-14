"""Logic.dispose() (N2764, bundled).

Logic.dispose() is one of the six NetClient
rule/worldData + dispose + FileTree load methods of
N2764 (research C8-37 SLOT-B7, Tier B,
canonical-only -- core/ has no /type/, nothing
mirrors into the type JSONs).

Frame: netServer-present flag precomputed; GD emits admins_force_save only when present, settings_manual_save unconditionally last; no live NetServer/Settings object ported. GD home SourceGameLoopRuntimeState (existing logic_* stem home), after logic_researched (443) in Java order.

GD home: stem convention -- net_client_* in
SourceNetState.gd, control_* in
SourceGameHeadlessState.gd, logic_* in
SourceGameLoopRuntimeState.gd, file_tree_* in
SourceFileTreeState.gd; inserted in Java order
around existing siblings. Canonical-only, no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 547230be (2026-12-14) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator), the
decl+body pair 0-hit in every slice's exact_exprs
(Groups.clear() generic fragment owned by N2755 not
re-quoted; Net.client twin via N804 not quoted),
the registry has 0 `source_logic_dispose_state` symbols,
planned files absent, and the GD symbol 0-hit
before this slice.

Bundled-slice note: this script registers ONLY
Logic.dispose(). The other five methods of the
bundle have their own register scripts and merge
into the SAME N2764 ledger entry (combined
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
JAVA_FILE = 'core/src/mindustry/core/Logic.java'
PROOF = '/root/C08LogicDisposeProof'
OWNER = 'SourceGameLoopRuntimeState.source_logic_dispose_state'
TESTS = ['test_c08_logic_dispose_registration', 'test_all_c08_logic_dispose_input_evidence_is_exact', 'test_logic_dispose_state', 'test_reference_graph_and_actual_c08_logic_dispose']
SLICE_SOURCES = [
    'core/src/mindustry/core/Logic.java',
]
EXACT_EXPRS = ['    public void dispose(){', '        if(netServer != null){', '            netServer.admins.forceSave();', '        Core.settings.manualSave();']
JAVA_METHOD = 'Logic.dispose()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['Logic.dispose() Windows Godot proof -- debt in GOAL.md section 5: the N2764 proof runs headless on Linux here and waits for a Windows Godot run.', 'Logic.dispose() is CLEAN, verified FREE-check 6 steps at HEAD 547230be (2026-12-14): java_method 0-hit (whitespace-normalized, `(` terminator; setRule distinguished from setRules), decl+body pair 0-hit in ledger exact_exprs (Groups.clear() fragment already owned by N2755 is generic and not re-quoted; Net.client twin body via N804 not quoted), registry 0 source_logic_dispose_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame (research C8-37 SLOT-B7): netServer-present flag precomputed; GD emits admins_force_save only when present, settings_manual_save unconditionally last; no live NetServer/Settings object ported. GD home SourceGameLoopRuntimeState (existing logic_* stem home), after logic_researched (443) in Java order.', "Bundled-slice note: this script registers ONLY Logic.dispose(). The other five methods of the N2764 bundle (NetClient.setRule(String, String), NetClient.worldDataBegin(), Control.dispose(), Logic.dispose(), FileTree.loadSound(String), FileTree.loadMusic(String)) have their own register scripts and merge into the SAME N2764 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- net_client_* in SourceNetState.gd, control_* in SourceGameHeadlessState.gd, logic_* in SourceGameLoopRuntimeState.gd (existing logic_researched sibling; draft named no Logic home), file_tree_* in SourceFileTreeState.gd; functions inserted in Java order around existing siblings. Canonical-only: core/ has no /type/, no mirror.', 'Logic.dispose() live side effects are descriptor ops only; no live NetClient/Control/Logic/FileTree object is ported.']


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
        'net_server_present': a('bool', '        if(netServer != null){', 'netServer non-null flag.'),
    }
    method_outputs = {
        'ops': a('Array', '        Core.settings.manualSave();', 'Descriptor ops: admins_force_save when present, settings_manual_save always last.'),
        'admins_saved': a('bool', '            netServer.admins.forceSave();', 'True when admins.forceSave ran.'),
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
        ('N2764', OWNER, 'source_logic_dispose_state', JAVA_FILE, 'mindustry.core.Logic', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Logic.dispose() state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Logic.dispose() state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2764', {})
    source_symbols.upsert_source_slice(GODOT, 'N2764', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.Logic'),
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
