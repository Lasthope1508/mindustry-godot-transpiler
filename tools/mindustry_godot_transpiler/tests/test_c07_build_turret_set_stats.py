import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BUILD_TURRET_STATE = ROOT / 'godot-mindustry/src/game/SourceBuildTurretBuildState.gd'
SET_STATS_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C07BuildTurretSetStatsProof.gd'

PROOF_KEYS = [
    'stat_row_is_build_speed_percent',
    'value_comes_from_block_field',
    'def_build_speed_1_5',
    'display_percent_is_int_value_times_100',
    'zero_build_speed_passes_through',
    'negative_build_speed_passes_through',
    'returns_only_one_key',
    'frame_carries_no_live_keys',
]


class C07BuildTurretSetStatsTests(unittest.TestCase):
    def test_c07_build_turret_set_stats_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2501']['godot_owner'], 'SourceBuildTurretBuildState.source_build_turret_set_stats_state')
        # BuildTurret.setStats() (BuildTurret.java:81-85):
        #     super.setStats();
        #     stats.addPercent(Stat.buildSpeed, buildSpeed);
        # on `public class BuildTurret extends BaseTurret{`
        # (BuildTurret.java:27) -- a BLOCK method (Java :81),
        # standing after afterPatch (:72-78, N2500) and before
        # the inner class BuildTurretBuild (Java :92), so the
        # GD function sits between source_build_turret_
        # after_patch_state and source_build_turret_
        # can_control_state in SourceBuildTurretBuildState.gd.
        # TWIN-REGISTER (main thread approved 2026-11-28
        # ~22:11): the `stats.addPercent(Stat.buildSpeed,
        # buildSpeed);` line is already an exact_expr of
        # N2184 (BuildTurretBuild.updateTile), which cites
        # the BuildTurret.java:81-85 rows only as
        # class-context evidence and ports NO setStats
        # function; N2184 is the original owner of the
        # literal. Precedent: N2482 (warmup, same owner),
        # N2500 (afterPatch, same owner). TRAP: the
        # super.setStats() leg is Block.setStats (N1696,
        # PortGame.source_block_set_stats_state) -- already
        # ported, so its rows arrive as NO input here: this
        # slice adds ONLY the one addPercent row. TRAP:
        # `buildSpeed` is the BuildTurret block field
        # (BuildTurret.java:33, 1f; build-tower def 1.5f,
        # Blocks.java:2003) -- NOT Rules.buildSpeed
        # (N2472) and NOT unitBuildSpeed (N2464). TRAP:
        # setStats is stat-display, NOT tick state -- the
        # N2309/N2224 precedent: GD takes `frame` as the
        # first param (per-def params), and there is NO
        # driver tick line. TRAP: Stats.addPercent renders
        # `(int)(value * 100)` with StatUnit.percent
        # (Stats.java:37-39) -- the row stores the RAW
        # build_speed; the percent conversion happens at
        # display time, not in this slice.
        self.assertEqual(
            ledger['N2501']['java_method'],
            'BuildTurret.setStats()',
        )
        self.assertEqual(
            ledger['N2501']['source_symbols'],
            [
                'source_build_turret_set_stats_state_input.frame',
                'source_build_turret_set_stats_state_input.build_speed',
                'source_build_turret_set_stats_state_result.stat_row',
            ],
        )
        for name in ledger['N2501']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/world/blocks/defense/BuildTurret.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceBuildTurretBuildState.source_build_turret_set_stats_state'))
        self.assertEqual(ledger['N2501']['runtime_proof'], '/root/C07BuildTurretSetStatsProof')
        self.assertEqual(
            ledger['N2501']['tests'],
            [
                'test_c07_build_turret_set_stats_registration',
                'test_all_c07_build_turret_set_stats_input_evidence_is_exact',
                'test_build_turret_set_stats_state',
                'test_reference_graph_and_actual_c07_build_turret_set_stats',
            ],
        )
        self.assertTrue(ledger['N2501']['deferred_exprs'])

    def test_all_c07_build_turret_set_stats_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2501']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceBuildTurretBuildState.source_build_turret_set_stats_state'))
        slice_sources = {
            'core/src/mindustry/world/blocks/defense/BuildTurret.java',
        }
        upstream = {source: (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8') for source in slice_sources}
        for expr in ledger['N2501']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertTrue(any(expr in text for text in upstream.values()), expr)

    def test_build_turret_set_stats_state(self):
        build_turret = BUILD_TURRET_STATE.read_text(encoding='utf-8')
        # BuildTurret.setStats() (BuildTurret.java:81-85):
        # only the one addPercent row is added here; the
        # super.setStats() leg (Block.setStats, N1696) is
        # NOT re-ported. The row stores the RAW build_speed
        # (Stats.addPercent renders (int)(value * 100) with
        # StatUnit.percent at display time, Stats.java:37-39).
        self.assertIn('static func source_build_turret_set_stats_state(frame: Dictionary, build_speed: float) -> Dictionary:', build_turret)
        self.assertIn('return {"stat_row": {"stat": "Stat.buildSpeed", "kind": "percent", "value": build_speed}}', build_turret)
        # Function order follows Java order: setStats()
        # (Java :81-85) stands after afterPatch (:72-78,
        # N2500) and before canControl (:103-105, N2480)
        # -- so the new function sits AFTER
        # source_build_turret_after_patch_state and BEFORE
        # source_build_turret_can_control_state.
        self.assertLess(
            build_turret.index('static func source_build_turret_after_patch_state('),
            build_turret.index('static func source_build_turret_set_stats_state('),
        )
        self.assertLess(
            build_turret.index('static func source_build_turret_set_stats_state('),
            build_turret.index('static func source_build_turret_can_control_state('),
        )
        # The proof drives the pure function with the
        # precomputed block field: the key trap cases are
        # the raw build_speed passing through whole (no
        # clamp, no rules multiplier), the build-tower def
        # value 1.5, and the frame carrying no live keys
        # for this block-level stat read.
        proof = SET_STATS_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c07_build_turret_set_stats(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C07BuildTurretSetStatsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_07_BUILD_TURRET_SET_STATS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
