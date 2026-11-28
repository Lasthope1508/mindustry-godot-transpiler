import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WAVE_SPAWN_STATE = ROOT / 'godot-mindustry/src/game/SourceWaveSpawnRuntimeState.gd'
HASH_CODE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C07SpawnGroupHashCodeProof.gd'

PROOF_KEYS = [
    'hash_code_full_group',
    'hash_code_all_null_objects',
    'hash_code_negative_zero_differs',
    'hash_code_nan_scaling',
    'hash_code_shields_included',
    'hash_code_identity_not_name',
    'hash_code_uncompared_fields_ignored',
    'hash_code_returns_only_one_key',
]


class C07SpawnGroupHashCodeTests(unittest.TestCase):
    def test_c07_spawn_group_hash_code_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2496']['godot_owner'], 'SourceWaveSpawnRuntimeState.source_spawn_group_hash_code_state')
        # SpawnGroup.hashCode() (SpawnGroup.java:193-195):
        #     @Override
        #     public int hashCode(){
        #         return Arrays.hashCode(new Object[]{type, end, begin,
        #             spacing, max, unitScaling, shields, shieldScaling,
        #             unitAmount, effect, items});
        #     }
        # Java Arrays.hashCode(Object[]): result = 1, then
        # result = 31 * result + (e == null ? 0 : e.hashCode())
        # per element, in exactly the 11-field order above,
        # with 32-bit signed wraparound. The 8 primitive
        # elements hash exactly (int is itself; float is
        # Float.hashCode = floatToIntBits, NaN canonicalized
        # to 0x7fc00000, -0.0f != 0.0f). The 3 object
        # elements (type, effect, items) have NO hashCode
        # override in Java -- their element hash is the JVM
        # identity hash, which cannot be recomputed from a
        # content name, so it arrives as a precomputed input
        # (null input = null object = 0 contribution).
        # shields/shieldScaling ARE hashed here although
        # toString (N2492) does not print them. Upstream
        # wart, kept as-is: equals (N2457) compares
        # type/effect by NAME while hashCode uses identity,
        # so two N2457-equal groups can have different
        # hashes -- GD must not "fix" that.
        self.assertEqual(
            ledger['N2496']['java_method'],
            'SpawnGroup.hashCode()',
        )
        self.assertEqual(
            ledger['N2496']['source_symbols'],
            [
                'source_spawn_group_hash_code_state_input.group',
                'source_spawn_group_hash_code_state_input.type_hash',
                'source_spawn_group_hash_code_state_input.effect_hash',
                'source_spawn_group_hash_code_state_input.items_hash',
                'source_spawn_group_hash_code_state_result.hash_code',
            ],
        )
        for name in ledger['N2496']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/game/SpawnGroup.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceWaveSpawnRuntimeState.source_spawn_group_hash_code_state'))
        self.assertEqual(ledger['N2496']['runtime_proof'], '/root/C07SpawnGroupHashCodeProof')
        self.assertEqual(
            ledger['N2496']['tests'],
            [
                'test_c07_spawn_group_hash_code_registration',
                'test_all_c07_spawn_group_hash_code_input_evidence_is_exact',
                'test_spawn_group_hash_code_state',
                'test_reference_graph_and_actual_c07_spawn_group_hash_code',
            ],
        )
        self.assertTrue(ledger['N2496']['deferred_exprs'])

    def test_all_c07_spawn_group_hash_code_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2496']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWaveSpawnRuntimeState.source_spawn_group_hash_code_state'))
        slice_sources = {
            'core/src/mindustry/game/SpawnGroup.java',
        }
        upstream = {source: (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8') for source in slice_sources}
        for expr in ledger['N2496']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertTrue(any(expr in text for text in upstream.values()), expr)

    def test_spawn_group_hash_code_state(self):
        wave_spawn = WAVE_SPAWN_STATE.read_text(encoding='utf-8')
        # SpawnGroup.hashCode() (SpawnGroup.java:193-195) is
        # Arrays.hashCode over exactly the 11 fields in Java
        # order, with int32 wraparound on every step and
        # floatToIntBits for the three floats; the three
        # identity hashes arrive as precomputed inputs.
        self.assertIn('static func source_spawn_group_hash_code_state(group: Dictionary, type_hash: Variant, effect_hash: Variant, items_hash: Variant) -> Dictionary:', wave_spawn)
        self.assertIn('return {"hash_code": result}', wave_spawn)
        self.assertIn('static func _java_int32(value: int) -> int:', wave_spawn)
        self.assertIn('static func _float32_bits(value: float) -> int:', wave_spawn)
        # Function order follows Java order: hashCode()
        # (SpawnGroup.java:193-195) comes after
        # equals(Object) (:181-190), so
        # source_spawn_group_hash_code_state sits after
        # source_spawn_group_equals_state in this file.
        self.assertLess(
            wave_spawn.index('static func source_spawn_group_equals_state('),
            wave_spawn.index('static func source_spawn_group_hash_code_state('),
        )
        # The proof drives the pure function with synthetic
        # inputs (no live tick, no game state): a full group
        # hashes to the exact Java int32 value, null objects
        # contribute 0, -0.0f hashes differently from 0.0f,
        # NaN canonicalizes to 0x7fc00000, shields and
        # shieldScaling are hashed (unlike toString), equal
        # names with different identity hashes give
        # different hashes while equals still says true,
        # spawn/payloads/team do not affect the hash, and
        # exactly one result key.
        proof = HASH_CODE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c07_spawn_group_hash_code(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C07SpawnGroupHashCodeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_07_SPAWN_GROUP_HASH_CODE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
