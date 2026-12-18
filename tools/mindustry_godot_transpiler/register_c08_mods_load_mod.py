"""Mods.loadMod(Fi,boolean,boolean) register (N2857).

Mods.loadMod (core/src/mindustry/mod/Mods.java:1122-1252) is C8-41 SLOT-C5 part 1 (Tier C, split one method per slice, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-18 (descriptor file, precedent N2854/N2855): descriptor/callee-result only, no F1-F6 body, no twin-register.
Source file, meta, existing mods and platform/settings state arrive as descriptors; zip, duplicate-overwrite, classloader gate and settings/log legs are emitted as ops in Java order, not executed against live files. Stem mods_load_mod.

NOT a twin-register: CLEAN verified at HEAD 8e709e1e: java_method prefix Mods.loadMod( 0-hit, distinctive body literals 0-hit in ledger exact_exprs (generic try/brace/else/catch lines and if(android){ owned by N2776 are not re-claimed), registry stem and GD symbol 0-hit, N2857 free. No twin-register needed.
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
PROOF = '/root/C08ModsLoadModProof'
OWNER = 'SourceModsState.source_mods_load_mod_state'
TESTS = ['test_c08_mods_load_mod_registration', 'test_all_c08_mods_load_mod_input_evidence_is_exact', 'test_mods_load_mod_state', 'test_reference_graph_and_actual_c08_mods_load_mod']
SLICE_SOURCES = ['core/src/mindustry/mod/Mods.java']
EXACT_EXPRS = ['    private LoadedMod loadMod(Fi sourceFile, boolean overwrite, boolean initialize) throws Exception{', '        ZipFi rootZip = null;', '            Fi zip = resolveRoot(sourceFile.isDirectory() ? sourceFile : (rootZip = new ZipFi(sourceFile)));', '            ModMeta meta = findMeta(zip);', '            if(meta == null){', '                Log.warn("Mod @ doesn\'t have a \'[mod/plugin].[h]json\' file, skipping.", zip);', '                throw new ModLoadException("Invalid file: No mod.json found.");', '            String camelized = meta.name.replace(" ", "");', '            String mainClass = meta.main == null ? camelized.toLowerCase(Locale.ROOT) + "." + camelized + "Mod" : meta.main;', '            String baseName = meta.name.toLowerCase(Locale.ROOT).replace(" ", "-");', '            var other = mods.find(m -> m.name.equals(baseName));', '            if(other != null){', "                //steam mods can't really be deleted, they need to be unsubscribed", '                if(overwrite && !other.hasSteamID()){', '                    //close the classloader for jar mods', '                    if(!android){', '                        ClassLoaderCloser.close(other.loader);', '                    }else if(other.loader != null){', '                        //Try to remove cache for Android 14 security problem', '                        Fi cacheDir = new Fi(Core.files.getCachePath()).child("mods");', '                        Fi modCacheDir = cacheDir.child(other.file.nameWithoutExtension());', '                        modCacheDir.deleteDirectory();', '                    //close zip file', '                    if(other.root instanceof ZipFi){', '                        other.root.delete();', '                    //delete the old mod directory', '                    if(other.file.isDirectory()){', '                        other.file.deleteDirectory();', '                        other.file.delete();', '                    //unload', '                    mods.remove(other);', '                    throw new ModLoadException("A mod with the name \'" + baseName + "\' is already imported.");', '            ClassLoader loader = null;', '            Mod mainMod;', '            Fi mainFile = zip;', '                mainFile = mainFile.child("classes.dex");', '                String[] path = (mainClass.replace(\'.\', \'/\') + ".class").split("/");', '                for(String str : path){', '                    if(!str.isEmpty()){', '                        mainFile = mainFile.child(str);', "            //make sure the main class exists before loading it; if it doesn't just don't put it there", '            //if the mod is explicitly marked as java, try loading it anyway', '            if(', '                (mainFile.exists() || meta.java) &&', '                !skipModLoading() &&', '                Core.settings.getBool("mod-" + baseName + "-enabled", true) &&', '                Version.isAtLeast(meta.minGameVersion) &&', '                (meta.getMinMajor() >= minJavaModGameVersion || headless || meta.legacyCompatible) &&', '                !meta.isBlacklisted() &&', '                !skipModCode &&', '                initialize', '            ){', '                if(ios){', '                    throw new ModLoadException("Java class mods are not supported on iOS.");', '                loader = platform.loadJar(sourceFile, mainLoader);', '                mainLoader.addChild(loader);', '                Class<?> main = Class.forName(mainClass, true, loader);', '                //detect mods that incorrectly package mindustry in the jar', '                if((main.getSuperclass().getName().equals("mindustry.mod.Plugin") || main.getSuperclass().getName().equals("mindustry.mod.Mod")) &&', '                    main.getSuperclass().getClassLoader() != Mod.class.getClassLoader()){', '                    throw new ModLoadException(', '                        "This mod/plugin has loaded Mindustry dependencies from its own class loader. " +', '                        "You are incorrectly including Mindustry dependencies in the mod JAR - " +', '                        "make sure Mindustry is declared as `compileOnly` in Gradle, and that the JAR is created with `runtimeClasspath`!"', '                    );', '                metas.put(main, meta);', '                mainMod = (Mod)main.getDeclaredConstructor().newInstance();', '                mainMod = null;', '            //all plugins are hidden implicitly', '            if(mainMod instanceof Plugin){', '                meta.hidden = true;', '            //disallow putting a description after the version', '            if(meta.version != null){', "                int line = meta.version.indexOf('\\n');", '                if(line != -1){', '                    meta.version = meta.version.substring(0, line);', '            //skip mod loading if it failed', '            if(skipModLoading()){', '                Core.settings.put("mod-" + baseName + "-enabled", false);', '            if(!headless && Core.settings.getBool("mod-" + baseName + "-enabled", true)){', '                Log.info("Loading mod: @", meta.name);', '            return new LoadedMod(sourceFile, zip, mainMod, loader, meta);', '            //delete root zip file so it can be closed on windows', '            if(rootZip != null) rootZip.delete();', '            throw e;']
JAVA_METHOD = 'Mods.loadMod(Fi,boolean,boolean)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Mods.loadMod(Fi,boolean,boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2857 proof runs headless on Linux here and waits for a Windows Godot run.', 'Mods.loadMod is CLEAN, verified at HEAD 8e709e1e: java_method prefix Mods.loadMod( 0-hit, distinctive body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2857 free. No twin-register needed; generic try/brace/else/catch lines and if(android){ owned by N2776 are not re-claimed.', 'Frame confirmed by main thread at numbering 2026-12-18 (descriptor file, precedent N2854/N2855): descriptor/callee-result only, no F1-F6 body, no twin-register.', 'Source, meta, existing mods and env are descriptors; zip, overwrite, classloader-gate and settings/log legs are ops in Java order. Stem mods_load_mod.', 'CANONICAL-ONLY slice (no java_source under /type/): no mirror contract is created in the type JSONs for N2857.']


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
        'source': a('Dictionary', '            Fi zip = resolveRoot(sourceFile.isDirectory() ? sourceFile : (rootZip = new ZipFi(sourceFile)));', 'Source descriptor {path, is_directory, root_path, meta, resolve_throws, find_meta_throws}; meta is null or {name, main, hidden, version, java, min_major, legacy_compatible, blacklisted}.'),
        'overwrite': a('bool', '                if(overwrite && !other.hasSteamID()){', 'Overwrite flag; steam check only evaluated when true.'),
        'initialize': a('bool', '                initialize', 'Initialize flag, last classloader gate leg.'),
        'mods': a('Array', '            var other = mods.find(m -> m.name.equals(baseName));', 'Existing mod descriptors {name, has_steam_id, loader, root_is_zip, root_path, file_path, file_is_directory, file_name_without_extension}.'),
        'env': a('Dictionary', '            if(android){', 'Platform/settings descriptor {android, ios, headless, skip_mod_loading, skip_mod_code, settings, main_file_exists, version_at_least, min_java_mod_game_version, cache_path, loader, superclass_name, superclass_loader_same, main_is_plugin, load_jar_throws, class_for_name_throws, constructor_throws}.'),
    }
    method_outputs = {
        'ops': a('Array', '        ZipFi rootZip = null;', 'Zip, meta, overwrite, gate, classloader, settings and log ops in Java evaluation order.'),
        'thrown': a('Variant', '            throw e;', 'Rethrown exception descriptor after rootZip delete, null on success.'),
        'loaded_mod': a('Variant', '            return new LoadedMod(sourceFile, zip, mainMod, loader, meta);', 'LoadedMod descriptor {file, root, main, loader, meta_name, meta_hidden, meta_version, base_name, main_class}, null on throw.'),
        'mods_remaining': a('Array', '                    mods.remove(other);', 'Existing mod names after possible overwrite removal.'),
        'settings': a('Dictionary', '                Core.settings.put("mod-" + baseName + "-enabled", false);', 'Settings after possible skipModLoading put; log leg re-reads it.'),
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
        ('N2857', OWNER, 'source_mods_load_mod_state', JAVA_FILE, 'mindustry.mod.Mods', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Mods.loadMod(Fi,boolean,boolean) state from Mods.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Mods.loadMod(Fi,boolean,boolean) state from Mods.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2857', {})
    source_symbols.upsert_source_slice(GODOT, 'N2857', dict(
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
