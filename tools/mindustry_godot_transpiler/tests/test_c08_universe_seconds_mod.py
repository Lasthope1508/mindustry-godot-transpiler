import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUniverseState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UniverseSecondsModProof.gd'

PROOF_KEYS = ['universe_seconds_mod_basic', 'universe_seconds_mod_zero_seconds', 'universe_seconds_mod_is_float', 'universe_seconds_mod_idempotent', 'universe_seconds_mod_returns_float', 'universe_seconds_mod_result_has_key', 'universe_seconds_mod_result_size_one', 'universe_seconds_mod_scale_two']

EXPECTED_EXPRS = [
    '    public float secondsMod(float mod, float scale){',
    '        return (seconds() / scale) % mod;',
    'public class Universe{',
]

INPUT_SYMBOLS = ['source_universe_seconds_mod_input.seconds', 'source_universe_seconds_mod_input.mod', 'source_universe_seconds_mod_input.scale', 'source_universe_seconds_mod_result.seconds_mod']


class C08UniverseSecondsModTests(unittest.TestCase):
    def test_c08_universe_seconds_mod_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Universe.secondsMod(float, float) (core/src/mindustry/game/Universe.java) is one of the twelve
        # bundled methods of N2633 (batch C8-31,
        # C8-29 SLOT-A15, Tier A,
        # draft section 1 -- the whole Saves/Universe singles bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2633 ports Saves.getLastSector(), Saves.getCurrent(), Saves.getTotalPlaytime(), Saves.isSaving(), Saves.getSectorFile(Sector), Saves.getSaveSlots(), Saves.SaveSlot.isAutosave(), Saves.SaveSlot.isBeingPlayed(), Saves.SaveSlot.hasExternalAssets(), Universe.turn(), Universe.secondsMod(float, float), Universe.secondsf()):
        #         public float secondsMod(float mod, float scale){
        #                 return (seconds() / scale) % mod;
        # The N2633 ledger entry is shared by all twelve bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632).
        self.assertIn(
            'Universe.secondsMod(float, float)',
            ledger['N2633']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2633']['source_symbols'])
        self.assertIn(
            'SourceUniverseState.source_universe_seconds_mod_state',
            ledger['N2633']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UniverseSecondsModProof',
            ledger['N2633']['runtime_proof'],
        )
        for name in ['test_c08_universe_seconds_mod_registration', 'test_all_c08_universe_seconds_mod_input_evidence_is_exact', 'test_universe_seconds_mod_state', 'test_reference_graph_and_actual_c08_universe_seconds_mod']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2633']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUniverseState.source_universe_seconds_mod_state'))
        self.assertTrue(ledger['N2633']['deferred_exprs'])

    def test_all_c08_universe_seconds_mod_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUniverseState.source_universe_seconds_mod_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Universe.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2633']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_universe_seconds_mod_state(self):
        state = STATE_FILE.read_text(encoding='utf-8')
        # Universe.secondsMod(float, float) (core/src/mindustry/game/Universe.java)
        # Frame: seconds() is NOT called live: it calls net.client() (Universe.java:278), twin-pending via N804 -- the frame hands the precomputed seconds value.
        for line in [
        'static func source_universe_seconds_mod_state(seconds: int, mod: float, scale: float) -> Dictionary:',
'\treturn {"seconds_mod": fmod(float(seconds) / scale, mod)}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_universe_seconds_mod_state("),
            state.index("static func source_universe_secondsf_state("),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_universe_seconds_mod(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UniverseSecondsModProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIVERSE_SECONDS_MOD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
