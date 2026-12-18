"""Mods.load() register (N2855).

Mods.load (core/src/mindustry/mod/Mods.java:502-571) is C8-41 SLOT-C4 part 1 (Tier C, split one method per slice, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-18 (descriptor file/class-map, precedent file/class-map descriptor slices): descriptor/callee-result only, no F1-F6 body, no twin-register.
Local/workshop files, findMeta and resolveDependencies results and loadMod outcomes arrive as descriptors; candidate/meta/load/state legs are emitted as ops in Java order, not executed against live files. Stem mods_load_all avoids the plain load symbol.

NOT a twin-register: CLEAN verified at HEAD 4cc2b7fe: java_method prefix Mods.load( 0-hit for the no-arg overload (only sibling loadAsync/loadSync/loadIcons owned by N2854/N2774/N2776), distinctive body literals 0-hit in ledger exact_exprs (generic decl/try/brace/Log.err lines owned by other slices are not re-claimed), registry stem and GD symbol 0-hit, N2855 free. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/Mods.java.
CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/Mods.java'
PROOF = '/root/C08ModsLoadAllProof'
OWNER = 'SourceModsState.source_mods_load_all_state'
TESTS = ['test_c08_mods_load_all_registration', 'test_all_c08_mods_load_all_input_evidence_is_exact', 'test_mods_load_all_state', 'test_reference_graph_and_actual_c08_mods_load_all']
SLICE_SOURCES = ['core/src/mindustry/mod/Mods.java']
EXACT_EXPRS = ['        var candidates = new Seq<Fi>();', '        // Add local mods', '        Seq.with(modDirectory.list())', '        .retainAll(f -> f.extEquals("jar") || f.extEquals("zip") || (f.isDirectory() && Structs.contains(metaFiles, meta -> resolveRoot(f).child(meta).exists())))', '        .each(candidates::add);', '        // Add Steam workshop mods', '        platform.getWorkshopContent(LoadedMod.class)', '        .each(candidates::add);', '        var mapping = new ObjectMap<String, Fi>();', '        var metas = new Seq<ModMeta>();', '        for(Fi file : candidates){', '            ModMeta meta = null;', '                meta = findMeta(resolveRoot(file.isDirectory() ? file : new ZipFi(file)));', '            }catch(Throwable ignored){', '            if(meta == null || meta.name == null) continue;', '            metas.add(meta);', '            mapping.put(meta.internalName, file);', '        var resolved = resolveDependencies(metas);', '        for(var entry : resolved){', '            var file = mapping.get(entry.key);', '            var steam = platform.getWorkshopContent(LoadedMod.class).contains(file);', '            Log.debug("[Mods] Loading mod @", file);', '                LoadedMod mod = loadMod(file, false, entry.value == ModState.enabled);', '                mod.state = entry.value;', '                mods.add(mod);', '                //invalidate ordered mods cache', '                lastOrderedMods = null;', '                if(steam) mod.addSteamID(file.name());', '                if(e instanceof ClassNotFoundException && e.getMessage().contains("mindustry.plugin.Plugin")){', '                    Log.warn("Plugin \'@\' is outdated and needs to be ported to v7! Update its main class to inherit from \'mindustry.mod.Plugin\'.", file.name());', '                }else if(steam){', '                    Log.err("Failed to load mod workshop file @. Skipping.", file);', '                    Log.err("Failed to load mod file @. Skipping.", file);', '        // Resolve the state', '        mods.each(this::updateDependencies);', '        for(var mod : mods){', '            // Skip mods where the state has already been resolved', '            if(mod.state != ModState.enabled) continue;', '            if(!mod.isSupported()){', '                mod.state = ModState.unsupported;', '            }else if(!mod.shouldBeEnabled()){', '                mod.state = ModState.disabled;', '        sortMods();', '        buildFiles();']
JAVA_METHOD = 'Mods.load()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Mods.load() Windows Godot proof -- debt in GOAL.md section 5: the N2855 proof runs headless on Linux here and waits for a Windows Godot run.', 'Mods.load is CLEAN, verified at HEAD 4cc2b7fe: java_method prefix Mods.load( 0-hit for the no-arg overload (siblings loadAsync/loadSync/loadIcons owned by N2854/N2774/N2776), distinctive body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2855 free. No twin-register needed; generic decl/try/brace/Log.err lines owned by other slices are not re-claimed.', 'Frame confirmed by main thread at numbering 2026-12-18 (descriptor file/class-map, precedent file/class-map descriptor slices): descriptor/callee-result only, no F1-F6 body, no twin-register.', 'Local/workshop files, findMeta/resolveDependencies results and loadMod outcomes are descriptors; candidate/meta/load/state legs are ops in Java order. Stem mods_load_all avoids the plain load symbol.', 'CANONICAL-ONLY slice (no java_source under /type/): no mirror contract is created in the type JSONs for N2855.']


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
        'local_files': a('Array', '        Seq.with(modDirectory.list())', 'modDirectory.list() file descriptors {path, name, ext, is_directory, meta_children, meta_throws, meta, load_throws, loaded_null, supported, should_be_enabled}.'),
        'workshop_files': a('Array', '        platform.getWorkshopContent(LoadedMod.class)', 'Workshop file descriptors in getWorkshopContent order, same shape as local_files.'),
        'resolved_entries': a('Array', '        var resolved = resolveDependencies(metas);', 'resolveDependencies(metas) ordered entries {key, state, missing_load_throws}.'),
        'initial_mods': a('Array', '        mods.each(this::updateDependencies);', 'Pre-existing mods descriptors {name, state, supported, should_be_enabled, steam_ids}.'),
    }
    method_outputs = {
        'ops': a('Array', '        var candidates = new Seq<Fi>();', 'Candidate, meta, load, log and state ops in Java evaluation order.'),
        'candidates': a('Array', '        .each(candidates::add);', 'Candidate file paths after local retainAll plus workshop append.'),
        'metas': a('Array', '            metas.add(meta);', 'Accepted meta internalNames in candidate order, duplicates kept.'),
        'mapping': a('Dictionary', '            mapping.put(meta.internalName, file);', 'internalName to file path, later duplicates overwrite.'),
        'mods': a('Array', '                mods.add(mod);', 'Final mods {name, state, steam_ids} in list order.'),
        'thrown': a('Variant', '                if(e instanceof ClassNotFoundException && e.getMessage().contains("mindustry.plugin.Plugin")){', 'Abort throw descriptor (null-message or null-mod NPE), null otherwise.'),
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
        ('N2855', OWNER, 'source_mods_load_all_state', JAVA_FILE, 'mindustry.mod.Mods', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Mods.load() state from Mods.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Mods.load() state from Mods.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2855', {})
    source_symbols.upsert_source_slice(GODOT, 'N2855', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.Mods'),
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
