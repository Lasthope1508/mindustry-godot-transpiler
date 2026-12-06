import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WORLD_STATE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
IS_INVALID_MAP_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldIsInvalidMapProof.gd'

PROOF_KEYS = [
    'is_invalid_map_invalid_is_true',
    'is_invalid_map_valid_is_false',
    'is_invalid_map_result_is_bool',
    'is_invalid_map_returns_one_key_envelope',
    'is_invalid_map_envelope_true_value',
    'is_invalid_map_envelope_false_value',
    'is_invalid_map_true_deterministic',
    'is_invalid_map_false_deterministic',
]

EXPECTED_EXPRS = [
    '    public boolean isInvalidMap(){',
    '        return invalidMap;',
    '    }',
]


class C08WorldIsInvalidMapTests(unittest.TestCase):
    def test_c08_world_is_invalid_map_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # World.isInvalidMap() (World.java:60-62) is
        # the third of the three bundled methods of
        # N2600 (C8-24 BACKUP-E, the PerfCounter +
        # World trio): a pure field read, `return
        # invalidMap;` -- the frame passes only the
        # precomputed bool presence of the field
        # invalidMap (World.java:37, `private boolean
        # generating, invalidMap;`), never a live
        # World object. This slice is CLEAN -- its
        # body is 0-hit in the ledger, no
        # twin-register, no deferred reserves it.
        # The N2600 ledger entry is shared by all
        # three bundled methods, so this test asserts
        # its own method/symbols/proof are present in
        # the combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587/N2589/N2590/N2591/N2592/
        # N2593/N2594/N2595/N2596/N2597/N2598/
        # N2599).
        self.assertIn(
            'World.isInvalidMap()',
            ledger['N2600']['java_method'],
        )
        self.assertIn(
            'source_world_is_invalid_map_state_input.invalid_map',
            ledger['N2600']['source_symbols'],
        )
        self.assertIn(
            'source_world_is_invalid_map_state_result.is_invalid_map',
            ledger['N2600']['source_symbols'],
        )
        self.assertIn(
            'SourceWorldState.source_world_is_invalid_map_state',
            ledger['N2600']['godot_owner'],
        )
        self.assertIn(
            '/root/C08WorldIsInvalidMapProof',
            ledger['N2600']['runtime_proof'],
        )
        for name in [
            'test_c08_world_is_invalid_map_registration',
            'test_all_c08_world_is_invalid_map_input_evidence_is_exact',
            'test_world_is_invalid_map_state',
            'test_reference_graph_and_actual_c08_world_is_invalid_map',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2600']['tests'])
        for symbol_name in [
            'source_world_is_invalid_map_state_input.invalid_map',
            'source_world_is_invalid_map_state_result.is_invalid_map',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/World.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_is_invalid_map_state'))
        self.assertTrue(ledger['N2600']['deferred_exprs'])

    def test_all_c08_world_is_invalid_map_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_world_is_invalid_map_state_input.invalid_map',
            'source_world_is_invalid_map_state_result.is_invalid_map',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_is_invalid_map_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2600']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_is_invalid_map_state(self):
        world_state = WORLD_STATE.read_text(encoding='utf-8')
        # World.isInvalidMap() (World.java:60-62):
        # a pure field read -- `return invalidMap;`
        # -- the GD function takes the precomputed
        # bool `invalid_map` and returns it unchanged
        # in the one-key envelope {"is_invalid_map":
        # ...}. TRAP: invalidMap is a FIELD of World
        # (World.java:37, `private boolean generating,
        # invalidMap;`) -- no World object is ever
        # passed. TRAP (the N2583 lesson): bool !=
        # int is a script error in GDScript 4.6, so
        # proofs compare bools with typeof, never
        # `!=`. This is a DIFFERENT field from
        # World.isGenerating() (N2580, the
        # `generating` field on the same line) --
        # the two methods must not be confused.
        self.assertIn('static func source_world_is_invalid_map_state(invalid_map: bool) -> Dictionary:', world_state)
        self.assertIn('return {"is_invalid_map": invalid_map}', world_state)
        # Java order in World.java: isInvalidMap()
        # (60) comes BEFORE width() (90), so the GD
        # function lives before
        # source_world_width_state (N2565, the first
        # function in the file), pinned by assertLess.
        self.assertLess(
            world_state.index('static func source_world_is_invalid_map_state('),
            world_state.index('static func source_world_width_state('),
        )
        proof = IS_INVALID_MAP_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_is_invalid_map(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldIsInvalidMapProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_IS_INVALID_MAP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
