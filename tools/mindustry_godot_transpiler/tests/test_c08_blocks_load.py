import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BlocksLoadProof.gd'

PROOF_KEYS = ['count_425', 'first_air_last_world_switch', 'construct_1_to_16', 'legacy_five', 'throw_at_0', 'throw_before_construct', 'throw_before_legacy', 'regions_order']

EXPECTED_EXPRS = ['    public static void load(){', '        //region environment', '        air = new AirBlock("air");', '        //region ore', '        oreCopper = new OreBlock(Items.copper){{', '        //region crafting', '        graphitePress = new GenericCrafter("graphite-press"){{', '        //region defense', '        copperWall = new Wall("copper-wall"){{', '        //region distribution', '        conveyor = new Conveyor("conveyor"){{', '        //region liquid', '        mechanicalPump = new Pump("mechanical-pump"){{', '        //region power', '        powerNode = new PowerNode("power-node"){{', '        //region production', '        mechanicalDrill = new Drill("mechanical-drill"){{', '        //region storage', '        coreShard = new CoreBlock("core-shard"){{', '        //region turrets', '        duo = new ItemTurret("duo"){{', '        //region units', '        groundFactory = new UnitFactory("ground-factory"){{', '        //region units - erekir', '        tankFabricator = new UnitFactory("tank-fabricator"){{', '        //region payloads', '        payloadConveyor = new PayloadConveyor("payload-conveyor"){{', '        //region sandbox', '        powerSource = new PowerSource("power-source"){{', '        //region legacy', '        new LegacyMechPad("legacy-mech-pad");', '        //region campaign', '        launchPad = new LaunchPad("launch-pad"){{', '        //region logic', '        message = new MessageBlock("message"){{', '        for(int i = 1; i <= Vars.maxBlockSize; i++){', '            new ConstructBlock(i);']

INPUT_SYMBOLS = ['source_blocks_load_state_input.throw_at', 'source_blocks_load_state_input.error', 'source_blocks_load_state_input.max_block_size', 'source_blocks_load_state_result.assignments', 'source_blocks_load_state_result.content_names', 'source_blocks_load_state_result.types', 'source_blocks_load_state_result.regions', 'source_blocks_load_state_result.construct_blocks', 'source_blocks_load_state_result.legacy', 'source_blocks_load_state_result.throws', 'source_blocks_load_state_result.error', 'source_blocks_load_state_result.completed']


class C08BlocksLoadTests(unittest.TestCase):
    def test_c08_blocks_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Blocks.load()', ledger['N2886']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2886']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_blocks_load_state', ledger['N2886']['godot_owner'])
        self.assertIn('/root/C08BlocksLoadProof', ledger['N2886']['runtime_proof'])
        for name in ['test_c08_blocks_load_registration', 'test_all_c08_blocks_load_input_evidence_is_exact', 'test_blocks_load_state', 'test_reference_graph_and_actual_c08_blocks_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2886']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_blocks_load_state'))
        self.assertTrue(ledger['N2886']['deferred_exprs'])
        self.assertTrue(any('assign-list' in d and '425' in d for d in ledger['N2886']['deferred_exprs']))

    def test_all_c08_blocks_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_blocks_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/Blocks.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2886']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_blocks_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_blocks_load_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_blocks_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BlocksLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BLOCKS_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
