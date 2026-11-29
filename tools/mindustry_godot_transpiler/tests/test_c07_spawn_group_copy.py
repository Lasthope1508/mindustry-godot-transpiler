import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WAVE_SPAWN_STATE = ROOT / 'godot-mindustry/src/game/SourceWaveSpawnRuntimeState.gd'
COPY_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C07SpawnGroupCopyProof.gd'

PROOF_KEYS = [
    'copy_all_fourteen_fields',
    'copy_top_level_independent',
    'copy_shares_nested_items',
    'copy_shares_payloads',
    'copy_equals_original',
    'copy_hash_matches',
    'copy_to_string_matches',
    'copy_returns_only_one_key',
]


class C07SpawnGroupCopyTests(unittest.TestCase):
    def test_c07_spawn_group_copy_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2498']['godot_owner'], 'SourceWaveSpawnRuntimeState.source_spawn_group_copy_state')
        # SpawnGroup.copy() (SpawnGroup.java:173-179):
        #     public SpawnGroup copy(){
        #         try{
        #             return (SpawnGroup)clone();
        #         }catch(CloneNotSupportedException how){
        #             throw new RuntimeException("If you see this, what did you even do?", how);
        #         }
        #     }
        # Object.clone() on a class that implements Cloneable
        # is a SHALLOW copy: all 14 fields are copied, but
        # the reference fields (type, effect, items, payloads,
        # team) are SHARED with the original, not deep-copied.
        # GD Dictionary.duplicate(false) is exactly that --
        # a new top-level Dictionary whose nested Dictionaries
        # and Arrays are the same references -- so the GD
        # function builds a fresh Dictionary from the same
        # nested values. The catch branch is dead code in
        # practice (the class implements Cloneable, so
        # clone() never throws) -- it is recorded in
        # deferred, not ported as behavior. Copy is the only
        # slice that moves spawn (:44), payloads (:46) and
        # team (:52): toString (N2492) does not print them
        # and equals (N2457) / hashCode (N2496) do not
        # compare/hash them, but clone copies them.
        self.assertEqual(
            ledger['N2498']['java_method'],
            'SpawnGroup.copy()',
        )
        self.assertEqual(
            ledger['N2498']['source_symbols'],
            [
                'source_spawn_group_copy_state_input.group',
                'source_spawn_group_copy_state_result.copy',
            ],
        )
        for name in ledger['N2498']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/game/SpawnGroup.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceWaveSpawnRuntimeState.source_spawn_group_copy_state'))
        self.assertEqual(ledger['N2498']['runtime_proof'], '/root/C07SpawnGroupCopyProof')
        self.assertEqual(
            ledger['N2498']['tests'],
            [
                'test_c07_spawn_group_copy_registration',
                'test_all_c07_spawn_group_copy_input_evidence_is_exact',
                'test_spawn_group_copy_state',
                'test_reference_graph_and_actual_c07_spawn_group_copy',
            ],
        )
        self.assertTrue(ledger['N2498']['deferred_exprs'])

    def test_all_c07_spawn_group_copy_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2498']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWaveSpawnRuntimeState.source_spawn_group_copy_state'))
        slice_sources = {
            'core/src/mindustry/game/SpawnGroup.java',
        }
        upstream = {source: (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8') for source in slice_sources}
        for expr in ledger['N2498']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertTrue(any(expr in text for text in upstream.values()), expr)

    def test_spawn_group_copy_state(self):
        wave_spawn = WAVE_SPAWN_STATE.read_text(encoding='utf-8')
        # SpawnGroup.copy() (SpawnGroup.java:173-179) is a
        # shallow clone of all 14 fields: the copy is a fresh
        # top-level Dictionary, but the nested items Dictionary
        # and payloads Array are the same references as the
        # original's. Missing keys are filled from this file's
        # SPAWN_GROUP_*_DEFAULT constants (the N2457/N2496
        # missing-key model), so the copy always carries all
        # 14 fields, including spawn/payloads/team, which
        # equals/hashCode/toString ignore.
        self.assertIn('static func source_spawn_group_copy_state(group: Dictionary) -> Dictionary:', wave_spawn)
        self.assertIn('return {"copy": copy}', wave_spawn)
        # Function order follows Java order: copy()
        # (SpawnGroup.java:173-179) comes after toString()
        # (:159-172) and before equals(Object) (:181-190),
        # so source_spawn_group_copy_state sits between
        # source_spawn_group_to_string_state and
        # source_spawn_group_equals_state in this file.
        self.assertLess(
            wave_spawn.index('static func source_spawn_group_to_string_state('),
            wave_spawn.index('static func source_spawn_group_copy_state('),
        )
        self.assertLess(
            wave_spawn.index('static func source_spawn_group_copy_state('),
            wave_spawn.index('static func source_spawn_group_equals_state('),
        )
        # The proof drives the pure function with synthetic
        # inputs (no live tick, no wave state): the copy
        # carries all 14 fields, top-level scalars are
        # independent while nested items/payloads are shared
        # (shallow), the copy equals the original per N2457
        # and hashes identically per N2496 with the same
        # identity-hash inputs, toString matches per N2492,
        # and exactly one result key.
        proof = COPY_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c07_spawn_group_copy(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C07SpawnGroupCopyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_07_SPAWN_GROUP_COPY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
