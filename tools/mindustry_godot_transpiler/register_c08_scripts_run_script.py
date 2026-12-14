"""Scripts.run(String, String, boolean) (N2768, bundled).

Scripts.run(String, String, boolean) is one of the six DataPatcher/Scripts/misc
methods of N2768 (research C8-37 SLOT-B11,
Tier B, canonical-only -- mod/ has no /type/,
nothing mirrors into the type JSONs).

Frame: currentMod non-null injects modName/scriptName via initscript.js evaluate first; script evaluate wraps in strict IIFE when wrap; Throwable caught, log(LogLevel.err, file, getError(t, true)) descriptor, return false.

GD home: stem convention -- data_patcher_* in SourceDataPatcherState.gd (unapply 265 between isPatched 79 and getAddedContent 298; PatchRecord equals 862 / hashCode 871 after FieldData.toString 841 at file end), scripts_* in SourceScriptsState.gd (run 88/94 after getClass 84 at file end), class_loader_closer_* in SourceModsState.gd after ModClassLoader.addChild (mod classloader family; draft named no home for ClassLoaderCloser -- deviation recorded). Canonical-only: mod/ has no /type/, no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 88643542 (2026-12-14) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
forms too), the decl+body pair 0-hit in every
slice's exact_exprs, the registry has 0
`source_scripts_run_script_state` symbols, planned files
absent, and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
Scripts.run(String, String, boolean). The other five methods of the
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
PROOF = '/root/C08ScriptsRunScriptProof'
OWNER = 'SourceScriptsState.source_scripts_run_script_state'
TESTS = ['test_c08_scripts_run_script_registration', 'test_all_c08_scripts_run_script_input_evidence_is_exact', 'test_scripts_run_script_state', 'test_reference_graph_and_actual_c08_scripts_run_script']
SLICE_SOURCES = [
    'core/src/mindustry/mod/Scripts.java',
]
EXACT_EXPRS = ['    private boolean run(String script, String file, boolean wrap){', '        try{', '            if(currentMod != null){', '                context.evaluateString(scope, "modName = \\"" + currentMod.name + "\\"\\nscriptName = \\"" + file + "\\"", "initscript.js", 1);', '            context.evaluateString(scope, wrap ? "(function(){\'use strict\';\\n" + script + "\\n})();" : script, file, 0);', '            return true;', '        }catch(Throwable t){', '            log(LogLevel.err, file, getError(t, true));', '            return false;']
JAVA_METHOD = 'Scripts.run(String, String, boolean)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['Scripts.run(String, String, boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2768 proof runs headless on Linux here and waits for a Windows Godot run.', 'Scripts.run(String, String, boolean) is CLEAN, verified FREE-check 6 steps at HEAD 88643542 (2026-12-14): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand forms too), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_scripts_run_script_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: currentMod non-null injects modName/scriptName via initscript.js evaluate first; script evaluate wraps in strict IIFE when wrap; Throwable caught, log(LogLevel.err, file, getError(t, true)) descriptor, return false. (research C8-37 SLOT-B11)', 'Canonical-only slice: mod/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2761-N2767 precedent).', "Bundled-slice note: this script registers ONLY Scripts.run(String, String, boolean). The other five methods of the N2768 bundle (DataPatcher.unapply(), DataPatcher.PatchRecord.equals(Object), DataPatcher.PatchRecord.hashCode(), Scripts.run(LoadedMod, Fi), Scripts.run(String, String, boolean), ClassLoaderCloser.close(ClassLoader)) have their own register scripts and merge into the SAME N2768 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- data_patcher_* in SourceDataPatcherState.gd (unapply 265 between isPatched 79 and getAddedContent 298; PatchRecord equals 862 / hashCode 871 after FieldData.toString 841 at file end), scripts_* in SourceScriptsState.gd (run 88/94 after getClass 84 at file end), class_loader_closer_* in SourceModsState.gd after ModClassLoader.addChild (mod classloader family; draft named no home for ClassLoaderCloser -- deviation recorded). Canonical-only: mod/ has no /type/, no mirror.']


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
        'script': a('String', '    private boolean run(String script, String file, boolean wrap){', 'Script source text.'),
        'file': a('String', '    private boolean run(String script, String file, boolean wrap){', 'File label for evaluate/log.'),
        'wrap': a('bool', '            context.evaluateString(scope, wrap ? "(function(){\'use strict\';\\n" + script + "\\n})();" : script, file, 0);', 'Wrap in strict IIFE when true.'),
        'current_mod': a('Variant', '            if(currentMod != null){', 'Current mod descriptor {name} or null.'),
        'throw_stage': a('String', '        }catch(Throwable t){', 'Empty, init, or script: which evaluateString throws.'),
        'error_class': a('String', '            log(LogLevel.err, file, getError(t, true));', 'Throwable simple class name, precomputed.'),
        'error_message': a('Variant', '            log(LogLevel.err, file, getError(t, true));', 'Throwable message or null.')
    }
    method_outputs = {
        'ops': a('Array', '                context.evaluateString(scope, "modName = \\"" + currentMod.name + "\\"\\nscriptName = \\"" + file + "\\"", "initscript.js", 1);', 'evaluate_string ops (init then script) and the error log op on throw.'),
        'result': a('bool', '            return true;', 'True on success, false on caught Throwable.')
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
        ('N2768', OWNER, 'source_scripts_run_script_state', JAVA_FILE, 'mindustry.mod.Scripts', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Scripts.run(String, String, boolean) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Scripts.run(String, String, boolean) state.'))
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
