import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCHEMATIC_STATE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicFindCoreProof.gd'

PROOF_KEYS = ['find_core_first', 'find_core_first_tile', 'find_core_missing_error', 'find_core_empty', 'find_core_error_message_exact', 'find_core_envelope_two_keys', 'find_core_deterministic', 'find_core_stateless_across_calls']

EXPECTED_EXPRS = ['    public CoreBlock findCore(){', '        Stile tile = tiles.find(s -> s.block instanceof CoreBlock);', '        if(tile == null) throw new IllegalArgumentException("Schematic is missing a core!");', '        return (CoreBlock)tile.block;', 'public class Schematic implements Publishable, Comparable<Schematic>{']


class C08SchematicFindCoreTests(unittest.TestCase):
    def test_c08_schematic_find_core_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Schematic.findCore() (Schematic.java:57-61)
        # is one of the six bundled game/objectives
        # methods of N2658 (batch C8-36 SLOT-B7,
        # Tier B, canonical-only). tiles.find for
        # a CoreBlock tile; frame takes precomputed
        # per-tile block kinds. The Java throw
        # becomes an error envelope (the N2654
        # precedent), never a GD throw.
        self.assertIn(
            'Schematic.findCore()',
            ledger['N2658']['java_method'],
        )
        for symbol_name in ['source_schematic_find_core_state_input.is_core', 'source_schematic_find_core_state_input.block_names', 'source_schematic_find_core_state_result.core', 'source_schematic_find_core_state_result.error']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2658']['source_symbols'],
                )
        self.assertIn(
            'SourceSchematicState.source_schematic_find_core_state',
            ledger['N2658']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SchematicFindCoreProof',
            ledger['N2658']['runtime_proof'],
        )
        for name in ['test_c08_schematic_find_core_registration', 'test_all_c08_schematic_find_core_input_evidence_is_exact', 'test_schematic_find_core_state', 'test_reference_graph_and_actual_c08_schematic_find_core']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2658']['tests'])
        for symbol_name in ['source_schematic_find_core_state_input.is_core', 'source_schematic_find_core_state_input.block_names', 'source_schematic_find_core_state_result.core', 'source_schematic_find_core_state_result.error']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematic_find_core_state'))
        self.assertTrue(ledger['N2658']['deferred_exprs'])

    def test_all_c08_schematic_find_core_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_schematic_find_core_state_input.is_core', 'source_schematic_find_core_state_input.block_names', 'source_schematic_find_core_state_result.core', 'source_schematic_find_core_state_result.error']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematic_find_core_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematic.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2658']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematic_find_core_state(self):
        schematic_state = SCHEMATIC_STATE.read_text(encoding='utf-8')
        # Schematic.findCore() (Schematic.java:57-61):
        # the first CoreBlock tile wins; no core
        # throws in Java, which is an error envelope
        # here. After hasCore (Java 53) and before
        # name (Java 63) in Java order.
        for line in ['static func source_schematic_find_core_state(is_core: Array, block_names: Array) -> Dictionary:', 'return {"core": block_names[i], "error": null}', 'return {"core": null, "error": "Schematic is missing a core!"}']:
            with self.subTest(line=line):
                self.assertIn(line, schematic_state)
        # Placement: findCore sits after hasCore and
        # before name.
        self.assertLess(
            schematic_state.index('static func source_schematic_has_core_state('),
            schematic_state.index('static func source_schematic_find_core_state('),
        )
        self.assertLess(
            schematic_state.index('static func source_schematic_find_core_state('),
            schematic_state.index('static func source_schematic_name_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematic_find_core(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicFindCoreProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATIC_FIND_CORE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
