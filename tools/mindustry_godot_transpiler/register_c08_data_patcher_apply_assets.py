"""DataPatcher.apply(Seq<PatchAsset>,Seq<ContentAsset>,boolean) register (N2823, bundled).

DataPatcher.apply(Seq<PatchAsset>,Seq<ContentAsset>,boolean) (core/src/mindustry/mod/DataPatcher.java) is one of the six bundled methods of N2823 (batch C8-69, research C8-40 SLOT-B6, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-17 (descriptor file/eval-result, precedent descriptor slices): descriptor/callee-result only, no F1-F6 body, no twin-register.
The two-arg apply delegate is N2789; this three-arg body is distinct and its decl/body literals are 0-hit. assign/fixContentArrays/unapply bodies are callee-result descriptors (assign is slot C3, not ported here).

NOT a twin-register: CLEAN verified at HEAD 729ab1c5: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2823 free. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/DataPatcher.java.

Bundled-slice note: this script registers ONLY DataPatcher.apply(Seq<PatchAsset>,Seq<ContentAsset>,boolean). The other five methods of N2823 have their own register scripts and merge into the SAME N2823 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/DataPatcher.java'
PROOF = '/root/C08DataPatcherApplyAssetsProof'
OWNER = 'SourceDataPatcherState.source_data_patcher_apply_assets_state'
TESTS = ['test_c08_data_patcher_apply_assets_registration', 'test_all_c08_data_patcher_apply_assets_input_evidence_is_exact', 'test_data_patcher_apply_assets_state', 'test_reference_graph_and_actual_c08_data_patcher_apply_assets']
SLICE_SOURCES = ['core/src/mindustry/mod/DataPatcher.java']
EXACT_EXPRS = ['    public void apply(Seq<PatchAsset> patches, Seq<ContentAsset> content, boolean reloadContentWorld){', '        if(applied){', '            unapply();', '        if(patches.isEmpty() && content.isEmpty()) return;', '        currentDataPatcher = this;', '        applied = true;', '        contentLoader = Vars.content.copy();', '        Attribute[] oldAttributes = Attribute.all.clone();', '        reset(() -> {', '        for(var set : patches){', '            set.warnings.clear();', '            set.error = false;', '                Object someValue = parser.getJson().fromJson(null, Jval.read(set.patch).toString(Jformat.plain));', '                if(!(someValue instanceof JsonValue value)) throw new SerializationException("Patch must be a JSON object.");', '                if(Vars.state.rules.planet != null && value.has("requiredPlanets")){', '                    value.remove("requiredPlanets");', '                    if(Vars.headless){', '                        String[] planets = req.isArray() ? req.asStringArray() : new String[]{req.asString()};', '                        if(!Structs.contains(planets, Vars.state.rules.planet.name)){', '                set.json = value;', '                currentlyApplyingPatch = set;', '                visitStack.clear();', '                set.name = value.getString("name", "");', '                value.remove("name"); //patchsets can have a name, ignore it if present', '                    assign(root, child.name, child, null, null, null);', '                set.error = true;', '                set.name = "";', '                set.warnings.add(Strings.getSimpleMessage(e));', '                Log.err("Failed to apply patch: " + set.patch, e);', '        if(!content.isEmpty()){', '            content.sort();', '            dpMod.erroredContent.clear();', '                asset.errored = false;', '                asset.content = null;', '                asset.warnings.clear();', '                currentlyApplyingContent = asset;', '                if(!Structs.contains(ContentAsset.loadableContent, asset.type)){', '                    warn("Content @ is of type \'@\', which is not supported. Skipping.", asset.path, asset.type);', '                Content current = Vars.content.getLastAdded();', '                Fi file = new Fi(asset.path);', '                if((asset.type == ContentType.item || asset.type == ContentType.liquid)){', '                    needsArrayFix = true;', '                    asset.content = parser.parse(dpMod, asset.name, asset.data, file, asset.type);', '                    asset.content.minfo.asset = asset;', '                    asset.warnings.add(Strings.getFinalMessage(e));', '                    asset.errored = true;', '                    var lastAdded = Vars.content.getLastAdded();', '                    if(current != lastAdded && lastAdded != null){', '                        Vars.content.remove(lastAdded);', '                        parser.markError(lastAdded, dpMod, file, e);', '                        Log.err("Error loading content: " + asset.path, e);', '            currentlyApplyingContent = null;', '            parser.finishParsing();', '            addedContent.clear();', '                all.addAll(arr.select(c -> c.minfo.mod == dpMod));', '                if(errored.minfo.error != null && errored.minfo.asset != null){', '                    errored.minfo.asset.warnings.add(errored.minfo.error);', '                Vars.content.remove(errored);', '                    cont.init();', '                    Vars.content.remove(cont);', '                    parser.markError(cont, dpMod, cont.minfo.sourceFile, t);', '                    cont.postInit();', '                if(!cont.hasErrored() && cont instanceof UnlockableContent u && Vars.logicVars.get("@" + u.name) == null){', '                    addedVars.add(Vars.logicVars.put("@" + u.name, u, false));', '            if(!Vars.headless){', '                        cont.loadIcon();', '                        cont.load();', '                        if(cont.minfo.asset != null && cont instanceof UnlockableContent u){', '                            if(!u.uiIcon.found() && u.getContentType() != ContentType.planet && u.getContentType() != ContentType.weather){', '                                cont.minfo.asset.warnings.add("[" + u.name.substring(u.minfo.mod.name.length() + 1) + "] Could not find an icon. Ensure that you have an image named \'" + u.name + "\' loaded. Remember that imported images always have the \'dp-\' prefix automatically applied.");', '                        parser.markError(cont, dpMod, cont.minfo.sourceFile, t);', '            if(reloadContentWorld) fixContentArrays();', '        afterCallbacks.each(Runnable::run);']
JAVA_METHOD = 'DataPatcher.apply(Seq<PatchAsset>,Seq<ContentAsset>,boolean)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['DataPatcher.apply(Seq<PatchAsset>,Seq<ContentAsset>,boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2823 proof runs headless on Linux here and waits for a Windows Godot run.', 'DataPatcher.apply(Seq<PatchAsset>,Seq<ContentAsset>,boolean) is CLEAN, verified at HEAD 729ab1c5: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2823 free. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-17 (descriptor file/eval-result, precedent descriptor slices): descriptor/callee-result only, no F1-F6 body, no twin-register.', 'The other methods of the N2823 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY DataPatcher.apply(Seq<PatchAsset>,Seq<ContentAsset>,boolean).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2823.', 'The two-arg apply delegate is N2789; this three-arg body is distinct and its decl/body literals are 0-hit. assign/fixContentArrays/unapply bodies are callee-result descriptors (assign is slot C3, not ported here).']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'applied': a('bool', '        if(applied){', 'applied field before the call.'),
        'unapply_throws': a('bool', '            unapply();', 'unapply() callee-result throw descriptor.'),
        'patches': a('Array', '        //patches are read first.', 'PatchAsset descriptors in visited order.'),
        'content': a('Array', '        if(!content.isEmpty()){', 'ContentAsset descriptors in visited order.'),
        'reload_content_world': a('bool', '            if(reloadContentWorld) fixContentArrays();', 'reloadContentWorld parameter.'),
        'planet_name': a('Variant', '                if(Vars.state.rules.planet != null && value.has("requiredPlanets")){', 'rules.planet name, null when no planet.'),
        'headless': a('bool', '                    if(Vars.headless){', 'Vars.headless value.'),
        'mod_contents': a('Array', '                all.addAll(arr.select(c -> c.minfo.mod == dpMod));', 'Content descriptors selected by minfo.mod == dpMod, callee-result.'),
        'errored_contents': a('Array', '            for(var errored : dpMod.erroredContent){', 'dpMod.erroredContent descriptors.'),
        'after_callbacks': a('Array', '        afterCallbacks.each(Runnable::run);', 'afterCallbacks runnable descriptors.')
    }
    method_outputs = {
        'ops': a('Array', '            unapply();', 'Unapply through after-callback ops in exact Java order.'),
        'applied_after': a('bool', '        applied = true;', 'applied field after the call.'),
        'early_return': a('bool', '        if(patches.isEmpty() && content.isEmpty()) return;', 'True when both sequences empty.'),
        'needs_array_fix': a('bool', '                    needsArrayFix = true;', 'needsArrayFix set by item/liquid content.'),
        'patches_after': a('Array', '        for(var set : patches){', 'Per-patch warnings/error/name/json state.'),
        'content_after': a('Array', '                asset.errored = false;', 'Per-asset errored/warnings/content state.'),
        'added_vars': a('Array', '                    addedVars.add(Vars.logicVars.put("@" + u.name, u, false));', 'logicVars put results added to addedVars.'),
        'removed': a('Array', '                        Vars.content.remove(lastAdded);', 'Content tokens removed from Vars.content in order.'),
        'error': a('Variant', '            unapply();', 'Propagating throw descriptor, null normally.'),
        'fix_content_arrays_called': a('bool', '            if(reloadContentWorld) fixContentArrays();', 'fixContentArrays only when reloadContentWorld and content non-empty.'),
        'finish_parsing_called': a('bool', '            parser.finishParsing();', 'parser.finishParsing only inside the content block.'),
        'currently_applying_patch': a('Variant', '                currentlyApplyingPatch = null;', 'Null after each patch, success or catch.'),
        'currently_applying_content': a('Variant', '            currentlyApplyingContent = null;', 'Null after the content loop.'),
        'after_callbacks_run': a('Array', '        afterCallbacks.each(Runnable::run);', 'Callback tokens run before any throw.')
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
        ('N2823', OWNER, 'source_data_patcher_apply_assets_state', JAVA_FILE, 'mindustry.mod.DataPatcher', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed DataPatcher.apply(Seq<PatchAsset>,Seq<ContentAsset>,boolean) state from DataPatcher.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed DataPatcher.apply(Seq<PatchAsset>,Seq<ContentAsset>,boolean) state from DataPatcher.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2823', {})
    source_symbols.upsert_source_slice(GODOT, 'N2823', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.DataPatcher'),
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
