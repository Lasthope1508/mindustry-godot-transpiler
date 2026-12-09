import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TimerObjectiveTextProof.gd'

PROOF_KEYS = ['text_value', 'text_locale', 'text_bundle', 'text_minutes', 'text_null', 'text_is_string', 'text_idempotent', 'text_result_has_key']

EXPECTED_EXPRS = ['        public String text(){', '                return Core.bundle.formatString(text, timeString.toString());', '    public static class TimerObjective extends MapObjective{']

INPUT_SYMBOLS = ['source_map_objectives_timer_objective_text_input.text', 'source_map_objectives_timer_objective_text_input.duration', 'source_map_objectives_timer_objective_text_input.multiplier', 'source_map_objectives_timer_objective_text_input.countup', 'source_map_objectives_timer_objective_text_input.is_bundle_key', 'source_map_objectives_timer_objective_text_input.has_locale', 'source_map_objectives_timer_objective_text_input.locale_formatted', 'source_map_objectives_timer_objective_text_input.bundle_formatted', 'source_map_objectives_timer_objective_text_input.bundle_format_string', 'source_map_objectives_timer_objective_text_result.text']


class C08TimerObjectiveTextTests(unittest.TestCase):
    def test_c08_timer_objective_text_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapObjectives.TimerObjective.text() (core/src/mindustry/game/MapObjectives.java) is one of the five
        # bundled methods of N2647 (batch C8-34,
        # C8-29 SLOT-B14, Tier B,
        # the SectorInfo + objectives x5 bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2647 ports SectorInfo.exportRates(), SectorInfo.anyExports(), SectorInfo.importStats(Planet), MapObjectives.DestroyBlocksObjective.progress(), MapObjectives.TimerObjective.text()):
        #         public String text(){
        #             if(text != null){
        #                 int i = (int)((duration * state.rules.objectiveTimerMultiplier - countup) / 60f);
        #                 ...
        #                 if(text.startsWith("@")){
        #                     if(state.mapLocales.containsProperty(text.substring(1))){
        #                         try{
        #                             return state.mapLocales.getFormatted(text.substring(1), timeString.toString());
        #                         }catch(IllegalArgumentException e){
        #                             text = "";
        #                         }
        #                     }
        #                     return Core.bundle.format(text.substring(1), timeString.toString());
        #                 }else{
        #                     try{
        #                         return Core.bundle.formatString(text, timeString.toString());
        #                     }catch(IllegalArgumentException e){
        #                         text = "";
        #                     }
        #                 }
        #             }
        #             return null;
        #         }
        # The N2647 ledger entry is shared by all five bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/N2637/N2638/N2639/N2640/N2641/N2642/N2643/N2644/N2645/N2646).
        self.assertIn(
            'MapObjectives.TimerObjective.text()',
            ledger['N2647']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2647']['source_symbols'])
        self.assertIn(
            'SourceMapObjectivesState.source_map_objectives_timer_objective_text_state',
            ledger['N2647']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TimerObjectiveTextProof',
            ledger['N2647']['runtime_proof'],
        )
        for name in ['test_c08_timer_objective_text_registration', 'test_all_c08_timer_objective_text_input_evidence_is_exact', 'test_timer_objective_text_state', 'test_reference_graph_and_actual_c08_timer_objective_text']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2647']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_timer_objective_text_state'))
        self.assertTrue(ledger['N2647']['deferred_exprs'])

    def test_all_c08_timer_objective_text_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_timer_objective_text_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2647']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_timer_objective_text_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # MapObjectives.TimerObjective.text() (MapObjectives.java:542-580):
        #     public String text(){
        #         if(text != null){
        #             int i = (int)((duration * state.rules.objectiveTimerMultiplier - countup) / 60f);
        #             StringBuilder timeString = new StringBuilder();
        #             int m = i / 60;
        #             int s = i % 60;
        #             if(m > 0){
        #                 timeString.append(m);
        #                 timeString.append(":");
        #                 if(s < 10){
        #                     timeString.append("0");
        #                 }
        #             }
        #             timeString.append(s);
        #             if(text.startsWith("@")){
        #                 if(state.mapLocales.containsProperty(text.substring(1))){
        #                     try{
        #                         return state.mapLocales.getFormatted(text.substring(1), timeString.toString());
        #                     }catch(IllegalArgumentException e){
        #                         text = "";
        #                     }
        #                 }
        #                 return Core.bundle.format(text.substring(1), timeString.toString());
        #             }else{
        #                 try{
        #                     return Core.bundle.formatString(text, timeString.toString());
        #                 }catch(IllegalArgumentException e){
        #                     text = "";
        #                 }
        #             }
        #         }
        #         return null;
        #     }
        # Frame: duration / multiplier / countup arrive
        # precomputed; GD builds the m:ss time string
        # itself (int cast truncates, Java % keeps the
        # dividend sign, same in GD). The three formatted
        # results (locale getFormatted, bundle format,
        # bundle formatString) arrive precomputed for the
        # same time string; GD only picks the branch.
        # The catch-mutation `text = ""` is NOT modeled --
        # proof only uses valid format strings. A null text
        # returns null (GD returns null directly, never
        # str(null) which would be "<null>").
        for line in [
'static func source_map_objectives_timer_objective_text_state(text: Variant, duration: float, multiplier: float, countup: float, is_bundle_key: bool, has_locale: bool, locale_formatted: String, bundle_formatted: String, bundle_format_string: String) -> Dictionary:',
'\tif text == null:',
'\t\treturn {"text": null}',
'\tvar i: int = int((duration * multiplier - countup) / 60.0)',
'\tvar m: int = i / 60',
'\tvar s: int = i % 60',
'\tvar time_string := ""',
'\tif m > 0:',
'\t\ttime_string += str(m)',
'\t\ttime_string += ":"',
'\t\tif s < 10:',
'\t\t\ttime_string += "0"',
'\ttime_string += str(s)',
'\tif is_bundle_key:',
'\t\tif has_locale:',
'\t\t\treturn {"text": locale_formatted}',
'\t\treturn {"text": bundle_formatted}',
'\treturn {"text": bundle_format_string}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_map_objectives_timer_objective_text_state("),
            state.index("static func source_map_objectives_destroy_block_objective_text_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_timer_objective_text(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TimerObjectiveTextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TIMER_OBJECTIVE_TEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
