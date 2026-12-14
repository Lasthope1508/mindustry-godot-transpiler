"""Scripts.run(LoadedMod, Fi) (N2768, bundled).

Scripts.run(LoadedMod, Fi) is one of the six DataPatcher/Scripts/misc
methods of N2768 (research C8-37 SLOT-B11,
Tier B, canonical-only -- mod/ has no /type/,
nothing mirrors into the type JSONs).

Frame: currentMod set to mod, delegate run(readString, mod.name + "/" + file.name(), true), currentMod null -- no finally, so a readString throw leaves currentMod set (pinned); the fragment currentMod = null; also appears in N2745 exact_exprs, generic assignment, not a twin.

GD home: stem convention -- data_patcher_* in SourceDataPatcherState.gd (unapply 265 between isPatched 79 and getAddedContent 298; PatchRecord equals 862 / hashCode 871 after FieldData.toString 841 at file end), scripts_* in SourceScriptsState.gd (run 88/94 after getClass 84 at file end), class_loader_closer_* in SourceModsState.gd after ModClassLoader.addChild (mod classloader family; draft named no home for ClassLoaderCloser -- deviation recorded). Canonical-only: mod/ has no /type/, no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 88643542 (2026-12-14) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
forms too), the decl+body pair 0-hit in every
slice's exact_exprs, the registry has 0
`source_scripts_run_mod_file_state` symbols, planned files
absent, and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
Scripts.run(LoadedMod, Fi). The other five methods of the
bundle have their own register scripts and merge
into the SAME N2768 ledger entry (combined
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
JAVA_FILE = 'core/src/mindustry/mod/Scripts.java'
PROOF = '/root/C08ScriptsRunModFileProof'
OWNER = 'SourceScriptsState.source_scripts_run_mod_file_state'
TESTS = ['test_c08_scripts_run_mod_file_registration', 'test_all_c08_scripts_run_mod_file_input_evidence_is_exact', 'test_scripts_run_mod_file_state', 'test_reference_graph_and_actual_c08_scripts_run_mod_file']
SLICE_SOURCES = [
    'core/src/mindustry/mod/Scripts.java',
]
EXACT_EXPRS = ['    public void run(LoadedMod mod, Fi file){', '        currentMod = mod;', '        run(file.readString(), mod.name + "/" + file.name(), true);', '        currentMod = null;']
JAVA_METHOD = 'Scripts.run(LoadedMod, Fi)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['Scripts.run(LoadedMod, Fi) Windows Godot proof -- debt in GOAL.md section 5: the N2768 proof runs headless on Linux here and waits for a Windows Godot run.', 'Scripts.run(LoadedMod, Fi) is CLEAN, verified FREE-check 6 steps at HEAD 88643542 (2026-12-14): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand forms too), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_scripts_run_mod_file_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: currentMod set to mod, delegate run(readString, mod.name + "/" + file.name(), true), currentMod null -- no finally, so a readString throw leaves currentMod set (pinned); the fragment currentMod = null; also appears in N2745 exact_exprs, generic assignment, not a twin. (research C8-37 SLOT-B11)', 'Canonical-only slice: mod/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2761-N2767 precedent).', "Bundled-slice note: this script registers ONLY Scripts.run(LoadedMod, Fi). The other five methods of the N2768 bundle (DataPatcher.unapply(), DataPatcher.PatchRecord.equals(Object), DataPatcher.PatchRecord.hashCode(), Scripts.run(LoadedMod, Fi), Scripts.run(String, String, boolean), ClassLoaderCloser.close(ClassLoader)) have their own register scripts and merge into the SAME N2768 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- data_patcher_* in SourceDataPatcherState.gd (unapply 265 between isPatched 79 and getAddedContent 298; PatchRecord equals 862 / hashCode 871 after FieldData.toString 841 at file end), scripts_* in SourceScriptsState.gd (run 88/94 after getClass 84 at file end), class_loader_closer_* in SourceModsState.gd after ModClassLoader.addChild (mod classloader family; draft named no home for ClassLoaderCloser -- deviation recorded). Canonical-only: mod/ has no /type/, no mirror.']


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
        'mod': a('Dictionary', '    public void run(LoadedMod mod, Fi file){', 'LoadedMod descriptor {name}; identity preserved.'),
        'file': a('Dictionary', '        run(file.readString(), mod.name + "/" + file.name(), true);', 'Fi descriptor {name, read_string}.'),
        'read_throws': a('bool', '        run(file.readString(), mod.name + "/" + file.name(), true);', 'Whether file.readString() throws (no finally: currentMod stays set).')
    }
    method_outputs = {
        'ops': a('Array', '        currentMod = mod;', 'set_current_mod, run_script delegate, set_current_mod null ops in Java order.'),
        'current_mod_after': a('Variant', '        currentMod = null;', 'Null after success; the mod itself when readString throws.')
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
        ('N2768', OWNER, 'source_scripts_run_mod_file_state', JAVA_FILE, 'mindustry.mod.Scripts', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Scripts.run(LoadedMod, Fi) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Scripts.run(LoadedMod, Fi) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2768', {})
    source_symbols.upsert_source_slice(GODOT, 'N2768', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.Scripts'),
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
