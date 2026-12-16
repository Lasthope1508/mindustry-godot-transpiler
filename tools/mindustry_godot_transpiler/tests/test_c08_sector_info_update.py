import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSectorInfoState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorInfoUpdateProof.gd'

PROOF_KEYS = ['upd_client_early_return', 'upd_no_refresh_no_ops', 'upd_refresh_stats_order', 'upd_deltas_allocated', 'upd_production_capped_by_raw', 'upd_export_capped', 'upd_imports_capped_by_rate', 'upd_deltas_filled_zero']

EXPECTED_EXPRS = ['    public void update(){', '        if(net.client()) return;', '        if(time.get(refreshPeriod)){', '            updateStats(export);', '            if(coreDeltas == null) coreDeltas = new int[content.items().size];', '                production.get(item).mean = Math.min(production.get(item).mean, rawProduction.get(item).mean);', '            Arrays.fill(coreDeltas, 0);', '            Arrays.fill(productionDeltas, 0);']

INPUT_SYMBOLS = ['source_sector_info_update_state_input.net_client', 'source_sector_info_update_state_input.refresh', 'source_sector_info_update_state_input.export', 'source_sector_info_update_state_input.imports', 'source_sector_info_update_state_input.core_deltas', 'source_sector_info_update_state_input.production_deltas', 'source_sector_info_update_state_input.items_size', 'source_sector_info_update_state_input.production', 'source_sector_info_update_state_input.raw_production', 'source_sector_info_update_state_input.import_rates', 'source_sector_info_update_state_result.ops', 'source_sector_info_update_state_result.export', 'source_sector_info_update_state_result.imports', 'source_sector_info_update_state_result.production', 'source_sector_info_update_state_result.raw_production', 'source_sector_info_update_state_result.core_deltas', 'source_sector_info_update_state_result.production_deltas', 'source_sector_info_update_state_result.early_return']


class C08SectorInfoUpdateTests(unittest.TestCase):
    def test_c08_sector_info_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SectorInfo.update()', ledger['N2811']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2811']['source_symbols'])
        self.assertIn('SourceSectorInfoState.source_sector_info_update_state', ledger['N2811']['godot_owner'])
        self.assertIn('/root/C08SectorInfoUpdateProof', ledger['N2811']['runtime_proof'])
        for name in ['test_c08_sector_info_update_registration', 'test_all_c08_sector_info_update_input_evidence_is_exact', 'test_sector_info_update_state', 'test_reference_graph_and_actual_c08_sector_info_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2811']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_update_state'))
        self.assertTrue(ledger['N2811']['deferred_exprs'])

    def test_all_c08_sector_info_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/SectorInfo.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2811']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_info_update_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_info_prepare_state('), state_text.index('static func source_sector_info_update_state('))
        self.assertLess(state_text.index('static func source_sector_info_update_state('), state_text.index('static func source_sector_info_update_stats_state('))
        self.assertIn('static func source_sector_info_update_state(net_client: bool, refresh: bool, export: Array, imports: Array, core_deltas: Variant, production_deltas: Variant, items_size: int, production: Array, raw_production: Array, import_rates: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_info_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorInfoUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_INFO_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
