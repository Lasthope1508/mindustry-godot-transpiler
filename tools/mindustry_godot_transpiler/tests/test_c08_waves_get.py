import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWavesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WavesGetProof.gd'

PROOF_KEYS = ['waves_get_builds_28_groups', 'waves_get_first_group_exact', 'waves_get_full_table_exact', 'waves_get_cached_returned_as_is', 'waves_get_build_caches_table', 'waves_get_no_dagger_empty_fresh', 'waves_get_defaults_applied', 'waves_get_items_and_effects']

EXPECTED_EXPRS = ['    public Seq<SpawnGroup> get(){', '        if(spawns == null && dagger != null){', '            spawns = Seq.with(', '        return spawns == null ? new Seq<>() : spawns;', 'public class Waves{']

INPUT_SYMBOLS = ['source_waves_get_input.cached_spawns', 'source_waves_get_input.dagger_present', 'source_waves_get_result.spawns', 'source_waves_get_result.cached_spawns']


class C08WavesGetTests(unittest.TestCase):
    def test_c08_waves_get_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2683']['java_method'], 'Waves.get()')
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2683']['source_symbols'])
        self.assertEqual(ledger['N2683']['godot_owner'], 'SourceWavesState.source_waves_get_state')
        self.assertEqual(ledger['N2683']['runtime_proof'], '/root/C08WavesGetProof')
        for name in ['test_c08_waves_get_registration', 'test_all_c08_waves_get_input_evidence_is_exact', 'test_waves_get_state', 'test_reference_graph_and_actual_c08_waves_get']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2683']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWavesState.source_waves_get_state'))
        self.assertTrue(ledger['N2683']['deferred_exprs'])

    def test_all_c08_waves_get_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWavesState.source_waves_get_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Waves.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2683']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        # The pinned get() body builds exactly 28 groups (draft said 27).
        body = upstream.split('public Seq<SpawnGroup> get(){', 1)[1].split('public static Seq<SpawnGroup> generate', 1)[0]
        self.assertEqual(body.count('new SpawnGroup('), 28)

    def test_waves_get_state(self):
        self.assertTrue(STATE_FILE.exists())
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertIn('extends RefCounted\nclass_name SourceWavesState', state_text)
        self.assertIn('static func source_waves_get_state(cached_spawns: Variant, dagger_present: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_waves_get(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WavesGetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WAVES_GET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
