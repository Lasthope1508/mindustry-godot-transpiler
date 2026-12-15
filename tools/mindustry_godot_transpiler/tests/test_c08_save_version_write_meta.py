import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveVersionWriteMetaProof.gd'

PROOF_KEYS = ['campaign_and_node_ops', 'defaults_overwrite_tags', 'headless_branches', 'sector_preset_empty_placeholder', 'float_and_bool_stringify', 'playerteam_and_assets', 'no_control_npe_no_write', 'independent_calls']

EXPECTED_EXPRS = ['    public void writeMeta(DataOutput stream, StringMap tags) throws IOException{', '        if(state.isCampaign()){', '            state.rules.sector.info.prepare(state.rules.sector);', '            state.rules.sector.saveInfo();', '            node.save();', '        StringMap result = new StringMap();', '        if(tags != null) result.putAll(tags);', '        writeStringMap(stream, result.merge(StringMap.of(', '            "saved", Time.millis(),', '            "playtime", headless ? 0 : control.saves.getTotalPlaytime(),', '            "build", Version.build,', '            "mapname", state.map.name(),', '            "wave", state.wave,', '            "tick", state.tick,', '            "wavetime", state.wavetime,', '            "stats", JsonIO.write(state.stats),', '            "rules", JsonIO.write(state.rules),', '            "sectorPreset", state.rules.sector != null && state.rules.sector.preset != null ? state.rules.sector.preset.name : "", //empty string is a placeholder for null (null is possible but may be finicky)', '            "locales", JsonIO.write(state.mapLocales),', '            "mods", JsonIO.write(mods.getModStrings().toArray(String.class)),', '            "controlGroups", headless || control == null ? "null" : JsonIO.write(control.input.controlGroups),', '            "width", world.width(),', '            "height", world.height(),', '            "viewpos", Tmp.v1.set(player == null ? Vec2.ZERO : player).toString(),', '            "controlledType", headless || control.input.controlledType == null ? "null" : control.input.controlledType.name,', '            "nocores", state.rules.defaultTeam.cores().isEmpty(),', '            "playerteam", player == null ? state.rules.defaultTeam.id : player.team().id,', '            "hasExternalAssets", state.data.getAllExternalAssets().size > 0']

INPUT_SYMBOLS = ['source_save_version_write_meta_state_input.tags', 'source_save_version_write_meta_state_input.is_campaign', 'source_save_version_write_meta_state_input.tech_nodes', 'source_save_version_write_meta_state_input.saved_millis', 'source_save_version_write_meta_state_input.headless', 'source_save_version_write_meta_state_input.total_playtime', 'source_save_version_write_meta_state_input.build', 'source_save_version_write_meta_state_input.map_name', 'source_save_version_write_meta_state_input.wave', 'source_save_version_write_meta_state_input.tick', 'source_save_version_write_meta_state_input.wavetime', 'source_save_version_write_meta_state_input.stats_json', 'source_save_version_write_meta_state_input.rules_json', 'source_save_version_write_meta_state_input.sector_preset', 'source_save_version_write_meta_state_input.locales_json', 'source_save_version_write_meta_state_input.mods_json', 'source_save_version_write_meta_state_input.control_present', 'source_save_version_write_meta_state_input.control_groups_json', 'source_save_version_write_meta_state_input.width', 'source_save_version_write_meta_state_input.height', 'source_save_version_write_meta_state_input.viewpos', 'source_save_version_write_meta_state_input.controlled_type', 'source_save_version_write_meta_state_input.cores_empty', 'source_save_version_write_meta_state_input.player_present', 'source_save_version_write_meta_state_input.player_team_id', 'source_save_version_write_meta_state_input.default_team_id', 'source_save_version_write_meta_state_input.external_assets_size', 'source_save_version_write_meta_state_result.ops', 'source_save_version_write_meta_state_result.result', 'source_save_version_write_meta_state_result.count', 'source_save_version_write_meta_state_result.error', 'source_save_version_write_meta_state_result.thrown', 'source_save_version_write_meta_state_result.completed']


class C08SaveVersionWriteMetaTests(unittest.TestCase):
    def test_c08_save_version_write_meta_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveVersion.writeMeta(DataOutput, StringMap)', ledger['N2781']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2781']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_version_write_meta_state', ledger['N2781']['godot_owner'])
        self.assertIn('/root/C08SaveVersionWriteMetaProof', ledger['N2781']['runtime_proof'])
        for name in ['test_c08_save_version_write_meta_registration', 'test_all_c08_save_version_write_meta_input_evidence_is_exact', 'test_save_version_write_meta_state', 'test_reference_graph_and_actual_c08_save_version_write_meta']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2781']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_version_write_meta_state'))
        self.assertTrue(ledger['N2781']['deferred_exprs'])

    def test_all_c08_save_version_write_meta_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_version_write_meta_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveVersion.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2781']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_version_write_meta_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_save_version_write_meta_state(', state)
        self.assertLess(state.index('static func source_save_version_read_custom_chunks_state('), state.index('static func source_save_version_write_meta_state('))
        self.assertLess(state.index('static func source_save_version_write_meta_state('), state.index('static func source_save_version_write_team_blocks_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_version_write_meta(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveVersionWriteMetaProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_VERSION_WRITE_META_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
