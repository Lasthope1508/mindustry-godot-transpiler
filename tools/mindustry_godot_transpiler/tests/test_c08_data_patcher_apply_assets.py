import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataPatcherState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataPatcherApplyAssetsProof.gd'

PROOF_KEYS = ['apply_empty_early_return', 'apply_unapply_first', 'apply_patch_happy_ops', 'apply_patch_not_object_caught', 'apply_required_planets_headless_skip', 'apply_content_parse_and_icon_warn', 'apply_content_throw_removes_last_added', 'apply_after_callbacks_and_fix']

EXPECTED_EXPRS = ['    public void apply(Seq<PatchAsset> patches, Seq<ContentAsset> content, boolean reloadContentWorld){', '        if(applied){', '            unapply();', '        if(patches.isEmpty() && content.isEmpty()) return;', '        currentDataPatcher = this;', '        applied = true;', '        contentLoader = Vars.content.copy();', '        Attribute[] oldAttributes = Attribute.all.clone();', '        reset(() -> {', '        for(var set : patches){', '            set.warnings.clear();', '            set.error = false;', '                Object someValue = parser.getJson().fromJson(null, Jval.read(set.patch).toString(Jformat.plain));', '                if(!(someValue instanceof JsonValue value)) throw new SerializationException("Patch must be a JSON object.");', '                if(Vars.state.rules.planet != null && value.has("requiredPlanets")){', '                    value.remove("requiredPlanets");', '                    if(Vars.headless){', '                        String[] planets = req.isArray() ? req.asStringArray() : new String[]{req.asString()};', '                        if(!Structs.contains(planets, Vars.state.rules.planet.name)){', '                set.json = value;', '                currentlyApplyingPatch = set;', '                visitStack.clear();', '                set.name = value.getString("name", "");', '                value.remove("name"); //patchsets can have a name, ignore it if present', '                    assign(root, child.name, child, null, null, null);', '                set.error = true;', '                set.name = "";', '                set.warnings.add(Strings.getSimpleMessage(e));', '                Log.err("Failed to apply patch: " + set.patch, e);', '        if(!content.isEmpty()){', '            content.sort();', '            dpMod.erroredContent.clear();', '                asset.errored = false;', '                asset.content = null;', '                asset.warnings.clear();', '                currentlyApplyingContent = asset;', '                if(!Structs.contains(ContentAsset.loadableContent, asset.type)){', '                    warn("Content @ is of type \'@\', which is not supported. Skipping.", asset.path, asset.type);', '                Content current = Vars.content.getLastAdded();', '                Fi file = new Fi(asset.path);', '                if((asset.type == ContentType.item || asset.type == ContentType.liquid)){', '                    needsArrayFix = true;', '                    asset.content = parser.parse(dpMod, asset.name, asset.data, file, asset.type);', '                    asset.content.minfo.asset = asset;', '                    asset.warnings.add(Strings.getFinalMessage(e));', '                    asset.errored = true;', '                    var lastAdded = Vars.content.getLastAdded();', '                    if(current != lastAdded && lastAdded != null){', '                        Vars.content.remove(lastAdded);', '                        parser.markError(lastAdded, dpMod, file, e);', '                        Log.err("Error loading content: " + asset.path, e);', '            currentlyApplyingContent = null;', '            parser.finishParsing();', '            addedContent.clear();', '                all.addAll(arr.select(c -> c.minfo.mod == dpMod));', '                if(errored.minfo.error != null && errored.minfo.asset != null){', '                    errored.minfo.asset.warnings.add(errored.minfo.error);', '                Vars.content.remove(errored);', '                    cont.init();', '                    Vars.content.remove(cont);', '                    parser.markError(cont, dpMod, cont.minfo.sourceFile, t);', '                    cont.postInit();', '                if(!cont.hasErrored() && cont instanceof UnlockableContent u && Vars.logicVars.get("@" + u.name) == null){', '                    addedVars.add(Vars.logicVars.put("@" + u.name, u, false));', '            if(!Vars.headless){', '                        cont.loadIcon();', '                        cont.load();', '                        if(cont.minfo.asset != null && cont instanceof UnlockableContent u){', '                            if(!u.uiIcon.found() && u.getContentType() != ContentType.planet && u.getContentType() != ContentType.weather){', '                                cont.minfo.asset.warnings.add("[" + u.name.substring(u.minfo.mod.name.length() + 1) + "] Could not find an icon. Ensure that you have an image named \'" + u.name + "\' loaded. Remember that imported images always have the \'dp-\' prefix automatically applied.");', '                        parser.markError(cont, dpMod, cont.minfo.sourceFile, t);', '            if(reloadContentWorld) fixContentArrays();', '        afterCallbacks.each(Runnable::run);']

INPUT_SYMBOLS = ['source_data_patcher_apply_assets_state_input.applied', 'source_data_patcher_apply_assets_state_input.unapply_throws', 'source_data_patcher_apply_assets_state_input.patches', 'source_data_patcher_apply_assets_state_input.content', 'source_data_patcher_apply_assets_state_input.reload_content_world', 'source_data_patcher_apply_assets_state_input.planet_name', 'source_data_patcher_apply_assets_state_input.headless', 'source_data_patcher_apply_assets_state_input.mod_contents', 'source_data_patcher_apply_assets_state_input.errored_contents', 'source_data_patcher_apply_assets_state_input.after_callbacks', 'source_data_patcher_apply_assets_state_result.ops', 'source_data_patcher_apply_assets_state_result.applied_after', 'source_data_patcher_apply_assets_state_result.early_return', 'source_data_patcher_apply_assets_state_result.needs_array_fix', 'source_data_patcher_apply_assets_state_result.patches_after', 'source_data_patcher_apply_assets_state_result.content_after', 'source_data_patcher_apply_assets_state_result.added_vars', 'source_data_patcher_apply_assets_state_result.removed', 'source_data_patcher_apply_assets_state_result.error', 'source_data_patcher_apply_assets_state_result.fix_content_arrays_called', 'source_data_patcher_apply_assets_state_result.finish_parsing_called', 'source_data_patcher_apply_assets_state_result.currently_applying_patch', 'source_data_patcher_apply_assets_state_result.currently_applying_content', 'source_data_patcher_apply_assets_state_result.after_callbacks_run']


class C08DataPatcherApplyAssetsTests(unittest.TestCase):
    def test_c08_data_patcher_apply_assets_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataPatcher.apply(Seq<PatchAsset>,Seq<ContentAsset>,boolean)', ledger['N2823']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2823']['source_symbols'])
        self.assertIn('SourceDataPatcherState.source_data_patcher_apply_assets_state', ledger['N2823']['godot_owner'])
        self.assertIn('/root/C08DataPatcherApplyAssetsProof', ledger['N2823']['runtime_proof'])
        for name in ['test_c08_data_patcher_apply_assets_registration', 'test_all_c08_data_patcher_apply_assets_input_evidence_is_exact', 'test_data_patcher_apply_assets_state', 'test_reference_graph_and_actual_c08_data_patcher_apply_assets']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2823']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_apply_assets_state'))
        self.assertTrue(ledger['N2823']['deferred_exprs'])

    def test_all_c08_data_patcher_apply_assets_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_apply_assets_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataPatcher.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2823']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_patcher_apply_assets_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_patcher_apply_state('), state_text.index('static func source_data_patcher_apply_assets_state('))
        self.assertLess(state_text.index('static func source_data_patcher_apply_assets_state('), state_text.index('static func source_data_patcher_unapply_state('))
        self.assertIn('static func source_data_patcher_apply_assets_state(applied: bool, unapply_throws: bool, patches: Array, content: Array, reload_content_world: bool, planet_name: Variant, headless: bool, mod_contents: Array, errored_contents: Array, after_callbacks: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_patcher_apply_assets(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataPatcherApplyAssetsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_PATCHER_APPLY_ASSETS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
