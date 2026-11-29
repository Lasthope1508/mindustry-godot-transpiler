import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BUILD_TURRET_STATE = ROOT / 'godot-mindustry/src/game/SourceBuildTurretBuildState.gd'
AFTER_PATCH_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C07BuildTurretAfterPatchProof.gd'

PROOF_KEYS = [
    'syncs_all_four_fields',
    'preserves_unsynced_fields',
    'range_comes_from_block_range',
    'build_speed_comes_from_block_field',
    'super_after_patch_frame_passed_through',
    'returns_only_two_keys',
    'input_unit_type_not_mutated',
    'idempotent_second_call',
]


class C07BuildTurretAfterPatchTests(unittest.TestCase):
    def test_c07_build_turret_after_patch_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2500']['godot_owner'], 'SourceBuildTurretBuildState.source_build_turret_after_patch_state')
        # BuildTurret.afterPatch() (BuildTurret.java:72-78):
        #     super.afterPatch();
        #     unitType.rotateSpeed = rotateSpeed;
        #     unitType.buildBeamOffset = buildBeamOffset;
        #     unitType.buildRange = range;
        #     unitType.buildSpeed = buildSpeed;
        # on `public class BuildTurret extends BaseTurret{`
        # (BuildTurret.java:27) -- a BLOCK method (Java :72),
        # standing BEFORE the inner class BuildTurretBuild
        # (Java :92), so the GD function sits at the head of
        # SourceBuildTurretBuildState.gd, before every
        # BuildTurretBuild function. TWIN-REGISTER (main
        # thread approved 2026-11-28 ~22:11): every body
        # literal is already an exact_expr of N2184
        # (BuildTurretBuild.updateTile), which cites the
        # BuildTurret.java:72-78 rows only as class-context
        # evidence and ports NO afterPatch function; N2184
        # is the original owner of the literals. TRAP:
        # `unitType` is @Nullable (BuildTurret.java:37) with
        # NO null-guard in the body -- it is assigned in
        # init() (BuildTurret.java:50-58), so GD takes it as
        # a required input and invents no fallback. TRAP:
        # the 4 assignments OVERWRITE the anonymous UnitType
        # init values (BuildTurret.java:63-66) -- afterPatch
        # is a sync point, so the result carries the BLOCK
        # field values, not the stale unit-type values.
        # TRAP: `range` is the Block field, assigned
        # straight to unitType.buildRange -- no formula.
        # TRAP: `buildSpeed` is the BuildTurret block field
        # (BuildTurret.java:33, 1f) -- NOT Rules.buildSpeed
        # (N2472) and NOT unitBuildSpeed (N2464). The
        # super.afterPatch() leg is Block.afterPatch (N1703,
        # PortGame.source_block_after_patch_stats_bars_state)
        # -- already ported, so its result arrives as a
        # precomputed input frame and is passed through.
        self.assertEqual(
            ledger['N2500']['java_method'],
            'BuildTurret.afterPatch()',
        )
        self.assertEqual(
            ledger['N2500']['source_symbols'],
            [
                'source_build_turret_after_patch_state_input.rotate_speed',
                'source_build_turret_after_patch_state_input.build_beam_offset',
                'source_build_turret_after_patch_state_input.range_value',
                'source_build_turret_after_patch_state_input.build_speed',
                'source_build_turret_after_patch_state_input.unit_type',
                'source_build_turret_after_patch_state_input.super_after_patch',
                'source_build_turret_after_patch_state_result.unit_type',
            ],
        )
        for name in ledger['N2500']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/world/blocks/defense/BuildTurret.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceBuildTurretBuildState.source_build_turret_after_patch_state'))
        self.assertEqual(ledger['N2500']['runtime_proof'], '/root/C07BuildTurretAfterPatchProof')
        self.assertEqual(
            ledger['N2500']['tests'],
            [
                'test_c07_build_turret_after_patch_registration',
                'test_all_c07_build_turret_after_patch_input_evidence_is_exact',
                'test_build_turret_after_patch_state',
                'test_reference_graph_and_actual_c07_build_turret_after_patch',
            ],
        )
        self.assertTrue(ledger['N2500']['deferred_exprs'])

    def test_all_c07_build_turret_after_patch_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2500']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceBuildTurretBuildState.source_build_turret_after_patch_state'))
        slice_sources = {
            'core/src/mindustry/world/blocks/defense/BuildTurret.java',
        }
        upstream = {source: (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8') for source in slice_sources}
        for expr in ledger['N2500']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertTrue(any(expr in text for text in upstream.values()), expr)

    def test_build_turret_after_patch_state(self):
        build_turret = BUILD_TURRET_STATE.read_text(encoding='utf-8')
        # BuildTurret.afterPatch() (BuildTurret.java:72-78):
        # the 4 unitType fields are overwritten from the
        # live block fields; every other unit-type field
        # (the init constants of N2426) survives untouched.
        self.assertIn('static func source_build_turret_after_patch_state(rotate_speed: float, build_beam_offset: float, range_value: float, build_speed: float, unit_type: Dictionary, super_after_patch: Dictionary) -> Dictionary:', build_turret)
        self.assertIn('synced["rotate_speed"] = rotate_speed', build_turret)
        self.assertIn('synced["build_beam_offset"] = build_beam_offset', build_turret)
        self.assertIn('synced["build_range"] = range_value', build_turret)
        self.assertIn('synced["build_speed"] = build_speed', build_turret)
        self.assertIn('return {"unit_type": synced, "super_after_patch": super_after_patch}', build_turret)
        # Function order follows Java order: afterPatch()
        # is a method of the BLOCK class BuildTurret
        # (Java :72-78), standing before the inner class
        # BuildTurretBuild (Java :92) whose first ported
        # method in this file is canControl (:103-105,
        # N2480, source_build_turret_can_control_state) --
        # so the new function sits BEFORE can_control, at
        # the head of the file's ported methods.
        self.assertLess(
            build_turret.index('static func source_build_turret_after_patch_state('),
            build_turret.index('static func source_build_turret_can_control_state('),
        )
        # The proof drives the pure function with the
        # precomputed block fields, a stale unit-type dict
        # (the init values of N2426, drifted) and the
        # precomputed super.afterPatch() frame (N1703):
        # the key trap cases are the overwrite of all four
        # fields, the survival of the unsynced fields, the
        # range coming from the Block `range` field and the
        # build speed coming from the BuildTurret block
        # field -- never from the stale unit-type values.
        proof = AFTER_PATCH_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c07_build_turret_after_patch(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C07BuildTurretAfterPatchProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_07_BUILD_TURRET_AFTER_PATCH_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
