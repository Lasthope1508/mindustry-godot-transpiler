import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetInitProof.gd'

PROOF_KEYS = ['planet_init_full', 'planet_init_preset_tree', 'planet_init_find_null', 'planet_init_no_auto_assign', 'planet_init_no_generator', 'planet_init_clip_keeps_larger', 'planet_init_clip_raised', 'planet_init_no_sectors']

EXPECTED_EXPRS = ['    public void init(){', '        applyDefaultRules(campaignRules);', '        loadRules();', '        loadStats();', '        if(techTree == null){', '            techTree = TechTree.roots.find(n -> n.planet == this);', '        }', '        if(techTree != null && autoAssignPlanet){', '            techTree.addDatabaseTab(this);', '            techTree.addPlanet(this);', '        }', '        for(Sector sector : sectors){', '            sector.loadInfo();', '        }', '        if(generator != null){', '            for(Sector sector : sectors){', '                generator.generateSector(sector);', '            }', '            updateBaseCoverage();', '        }', '        clipRadius = Math.max(clipRadius, radius + atmosphereRadOut + 0.5f);', '    }']

INPUT_SYMBOLS = ['source_planet_init_state_input.tech_tree', 'source_planet_init_state_input.found_tech_tree', 'source_planet_init_state_input.auto_assign_planet', 'source_planet_init_state_input.sectors', 'source_planet_init_state_input.generator_present', 'source_planet_init_state_input.clip_radius', 'source_planet_init_state_input.radius', 'source_planet_init_state_input.atmosphere_rad_out', 'source_planet_init_state_result.ops', 'source_planet_init_state_result.tech_tree', 'source_planet_init_state_result.clip_radius']


class C08PlanetInitTests(unittest.TestCase):
    def test_c08_planet_init_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.init()', ledger['N2800']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2800']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_init_state', ledger['N2800']['godot_owner'])
        self.assertIn('/root/C08PlanetInitProof', ledger['N2800']['runtime_proof'])
        for name in ['test_c08_planet_init_registration', 'test_all_c08_planet_init_input_evidence_is_exact', 'test_planet_init_state', 'test_reference_graph_and_actual_c08_planet_init']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2800']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_init_state'))
        self.assertTrue(ledger['N2800']['deferred_exprs'])

    def test_all_c08_planet_init_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_init_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2800']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_init_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_init_state(tech_tree: Variant, found_tech_tree: Variant, auto_assign_planet: bool, sectors: Array, generator_present: bool, clip_radius: float, radius: float, atmosphere_rad_out: float) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_planet_load_state('),
            state.index('static func source_planet_init_state('),
        )
        self.assertLess(
            state.index('static func source_planet_init_state('),
            state.index('static func source_planet_get_sector_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_init(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetInitProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_INIT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
