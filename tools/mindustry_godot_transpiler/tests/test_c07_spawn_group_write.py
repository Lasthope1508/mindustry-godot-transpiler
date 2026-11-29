import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WAVE_SPAWN_STATE = ROOT / 'godot-mindustry/src/game/SourceWaveSpawnRuntimeState.gd'
WRITE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C07SpawnGroupWriteProof.gd'

PROOF_KEYS = [
    'write_defaults_only_type',
    'write_null_type_mutates_to_dagger',
    'write_full_group_key_order',
    'write_sparse_omits_defaults',
    'write_scaling_amount_renamed_keys',
    'write_items_amount_zero_omitted',
    'write_payloads_empty_omitted',
    'write_team_id_effect_name',
]


class C07SpawnGroupWriteTests(unittest.TestCase):
    def test_c07_spawn_group_write_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2503']['godot_owner'], 'SourceWaveSpawnRuntimeState.source_spawn_group_write_state')
        # SpawnGroup.write(Json) (SpawnGroup.java:112-128) is a
        # SPARSE write: type is always written (null type is
        # first assigned UnitTypes.dagger, mutating the group),
        # and every other key is written only when its field
        # differs from the Java field default -- begin != 0,
        # end != never, spacing != 1, max != 40, unitScaling
        # != never (key "scaling"), shields != 0,
        # shieldScaling != 0, unitAmount != 1 (key "amount"),
        # effect != null, spawn != -1, payloads non-null AND
        # non-empty, items non-null AND amount > 0, team !=
        # null. The bare signature `public void write(Json
        # json){` is NOT registered: it is already an
        # exact_expr of N1783 (Attributes.write, a different
        # class with a different body) as a shared override
        # signature only -- the N2481 precedent -- so the
        # registered exact_exprs are the 15 body lines, all
        # 0-hit in the ledger at slice time.
        self.assertEqual(
            ledger['N2503']['java_method'],
            'SpawnGroup.write(Json)',
        )
        self.assertEqual(
            ledger['N2503']['source_symbols'],
            [
                'source_spawn_group_write_state_input.group',
                'source_spawn_group_write_state_result.write',
            ],
        )
        for name in ledger['N2503']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/game/SpawnGroup.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceWaveSpawnRuntimeState.source_spawn_group_write_state'))
        self.assertEqual(ledger['N2503']['runtime_proof'], '/root/C07SpawnGroupWriteProof')
        self.assertEqual(
            ledger['N2503']['tests'],
            [
                'test_c07_spawn_group_write_registration',
                'test_all_c07_spawn_group_write_input_evidence_is_exact',
                'test_spawn_group_write_state',
                'test_reference_graph_and_actual_c07_spawn_group_write',
            ],
        )
        self.assertTrue(ledger['N2503']['deferred_exprs'])

    def test_all_c07_spawn_group_write_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2503']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWaveSpawnRuntimeState.source_spawn_group_write_state'))
        slice_sources = {
            'core/src/mindustry/game/SpawnGroup.java',
        }
        upstream = {source: (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8') for source in slice_sources}
        for expr in ledger['N2503']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertTrue(any(expr in text for text in upstream.values()), expr)

    def test_spawn_group_write_state(self):
        wave_spawn = WAVE_SPAWN_STATE.read_text(encoding='utf-8')
        # SpawnGroup.write(Json) (SpawnGroup.java:112-128)
        # writes the group as a sparse JSON object: "type"
        # is always present (a null type is first assigned
        # dagger, mutating the group -- GD mutates the input
        # Dictionary's "type" key, pinned by the proof), and
        # every other key appears only when its field differs
        # from the Java field default. Two keys are RENAMED
        # relative to their fields: unitScaling -> "scaling"
        # and unitAmount -> "amount". The key order is fixed
        # by the Java body: type, begin, end, spacing, max,
        # scaling, shields, shieldScaling, amount, effect,
        # spawn, payloads, items, team (GD Dictionary keeps
        # insertion order). Missing keys fall back to the
        # Java FIELD defaults (end never, max 40, unitScaling
        # never) -- NOT this file's SPAWN_GROUP_*_DEFAULT
        # fill constants (end 999999999, max 60, unitScaling
        # 1.0), which are the getSpawned/equals/hashCode/copy
        # missing-key model; using them here would emit keys
        # Java never writes for a default group.
        self.assertIn('static func source_spawn_group_write_state(group: Dictionary) -> Dictionary:', wave_spawn)
        self.assertIn('return {"write": written}', wave_spawn)
        # Function order follows Java order: write(Json)
        # (SpawnGroup.java:112-128) comes after canSpawn()
        # (:62-64) and before toString() (:159-172), so
        # source_spawn_group_write_state sits between
        # source_wave_spawn_can_spawn_state and
        # source_spawn_group_to_string_state in this file.
        self.assertLess(
            wave_spawn.index('static func source_wave_spawn_can_spawn_state('),
            wave_spawn.index('static func source_spawn_group_write_state('),
        )
        self.assertLess(
            wave_spawn.index('static func source_spawn_group_write_state('),
            wave_spawn.index('static func source_spawn_group_to_string_state('),
        )
        # The proof drives the pure function with synthetic
        # inputs (no live tick, no wave state, no Json
        # object): a default group writes only "type", a
        # null type becomes "dagger" in the output AND in
        # the input dict, a full group writes all 14 keys
        # in Java order, sparse groups omit defaults, the
        # renamed keys are pinned, items with amount 0 and
        # empty payloads are omitted, and team writes its
        # id while effect writes its name.
        proof = WRITE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c07_spawn_group_write(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C07SpawnGroupWriteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_07_SPAWN_GROUP_WRITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
