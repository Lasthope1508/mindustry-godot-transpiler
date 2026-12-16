"""Scripts.ScriptModuleProvider.loadSource(LoadedMod,String,Fi,Object) register (N2823, bundled).

Scripts.ScriptModuleProvider.loadSource(LoadedMod,String,Fi,Object) (core/src/mindustry/mod/Scripts.java) is one of the six bundled methods of N2823 (batch C8-69, research C8-40 SLOT-B6, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-17 (descriptor file/eval-result, precedent descriptor slices): descriptor/callee-result only, no F1-F6 body, no twin-register.
Recursion is a callee-result descriptor; GD computes the directory regex groups itself. currentMod is set to the required mod but sourceMod stays the original in the recursive call and URI.

NOT a twin-register: CLEAN verified at HEAD 729ab1c5: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2823 free. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/Scripts.java.

Bundled-slice note: this script registers ONLY Scripts.ScriptModuleProvider.loadSource(LoadedMod,String,Fi,Object). The other five methods of N2823 have their own register scripts and merge into the SAME N2823 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/Scripts.java'
PROOF = '/root/C08ScriptsLoadSourceModProof'
OWNER = 'SourceScriptsState.source_scripts_load_source_mod_state'
TESTS = ['test_c08_scripts_load_source_mod_registration', 'test_all_c08_scripts_load_source_mod_input_evidence_is_exact', 'test_scripts_load_source_mod_state', 'test_reference_graph_and_actual_c08_scripts_load_source_mod']
SLICE_SOURCES = ['core/src/mindustry/mod/Scripts.java']
EXACT_EXPRS = ['        private ModuleSource loadSource(LoadedMod sourceMod, String moduleId, Fi root, Object validator) throws URISyntaxException{', '            Matcher matched = directory.matcher(moduleId);', '            if(matched.find()){', '                LoadedMod required = Vars.mods.locateMod(matched.group(1));', '                String script = matched.group(2);', '                if(required == null){ // Mod not found, treat it as a folder', '                    Fi dir = root.child(matched.group(1));', '                    if(!dir.exists()) return null; // Mod and folder not found', '                    return loadSource(sourceMod, script, dir, validator);', '                currentMod = required;', '                return loadSource(sourceMod, script, required.root.child("scripts"), validator);', '            Fi module = root.child(moduleId + ".js");', '            if(!module.exists() || module.isDirectory()) return null;', '            return new ModuleSource(module.reader(Vars.bufferSize), new URI(sourceMod.name + "/" + moduleId + ".js"), root.file().toURI(), validator);']
JAVA_METHOD = 'Scripts.ScriptModuleProvider.loadSource(LoadedMod,String,Fi,Object)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Scripts.ScriptModuleProvider.loadSource(LoadedMod,String,Fi,Object) Windows Godot proof -- debt in GOAL.md section 5: the N2823 proof runs headless on Linux here and waits for a Windows Godot run.', 'Scripts.ScriptModuleProvider.loadSource(LoadedMod,String,Fi,Object) is CLEAN, verified at HEAD 729ab1c5: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2823 free. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-17 (descriptor file/eval-result, precedent descriptor slices): descriptor/callee-result only, no F1-F6 body, no twin-register.', 'The other methods of the N2823 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Scripts.ScriptModuleProvider.loadSource(LoadedMod,String,Fi,Object).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2823.', 'Recursion is a callee-result descriptor; GD computes the directory regex groups itself. currentMod is set to the required mod but sourceMod stays the original in the recursive call and URI.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'source_mod_name': a('String', '            return new ModuleSource(module.reader(Vars.bufferSize), new URI(sourceMod.name + "/" + moduleId + ".js"), root.file().toURI(), validator);', 'sourceMod.name for the module URI.'),
        'module_id': a('String', '        private ModuleSource loadSource(LoadedMod sourceMod, String moduleId, Fi root, Object validator) throws URISyntaxException{', 'moduleId parameter.'),
        'root_path': a('String', '            Fi module = root.child(moduleId + ".js");', 'root Fi path descriptor.'),
        'root_uri': a('String', '            return new ModuleSource(module.reader(Vars.bufferSize), new URI(sourceMod.name + "/" + moduleId + ".js"), root.file().toURI(), validator);', 'root.file().toURI() descriptor.'),
        'validator': a('Variant', '        private ModuleSource loadSource(LoadedMod sourceMod, String moduleId, Fi root, Object validator) throws URISyntaxException{', 'validator token, identity preserved.'),
        'required_mod': a('Variant', '                LoadedMod required = Vars.mods.locateMod(matched.group(1));', 'locateMod callee-result descriptor, null allowed.'),
        'dir_exists': a('bool', '                    if(!dir.exists()) return null; // Mod and folder not found', 'Folder Fi exists() result.'),
        'recursive_result': a('Variant', '                    return loadSource(sourceMod, script, dir, validator);', 'Recursive loadSource callee-result descriptor.'),
        'module_exists': a('bool', '            if(!module.exists() || module.isDirectory()) return null;', 'module.exists() result.'),
        'module_is_directory': a('bool', '            if(!module.exists() || module.isDirectory()) return null;', 'module.isDirectory() result.')
    }
    method_outputs = {
        'result': a('Variant', '            if(!module.exists() || module.isDirectory()) return null;', 'ModuleSource descriptor or recursive result, null on miss.'),
        'ops': a('Array', '                LoadedMod required = Vars.mods.locateMod(matched.group(1));', 'Locate/recursive/construct ops in Java order.'),
        'matched': a('bool', '            if(matched.find()){', 'directory regex find() result, computed in GD.'),
        'group1': a('Variant', '                String script = matched.group(2);', 'Matcher group 1, null when unmatched.'),
        'group2': a('Variant', '                String script = matched.group(2);', 'Matcher group 2, null when unmatched.'),
        'locate_checked': a('bool', '                LoadedMod required = Vars.mods.locateMod(matched.group(1));', 'locateMod evaluated only when matched.'),
        'is_directory_checked': a('bool', '            if(!module.exists() || module.isDirectory()) return null;', 'Short-circuit pin: isDirectory only when module exists.'),
        'current_mod_changed': a('bool', '                currentMod = required;', 'currentMod set only when a required mod is found.'),
        'current_mod_after': a('Variant', '                currentMod = required;', 'Required mod name, null when unchanged.')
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
        ('N2823', OWNER, 'source_scripts_load_source_mod_state', JAVA_FILE, 'mindustry.mod.Scripts', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Scripts.ScriptModuleProvider.loadSource(LoadedMod,String,Fi,Object) state from Scripts.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Scripts.ScriptModuleProvider.loadSource(LoadedMod,String,Fi,Object) state from Scripts.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2823', {})
    source_symbols.upsert_source_slice(GODOT, 'N2823', dict(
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
