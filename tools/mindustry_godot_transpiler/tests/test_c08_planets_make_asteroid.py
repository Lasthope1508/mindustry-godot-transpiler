import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetsMakeAsteroidProof.gd'

PROOF_KEYS = ['planets_make_asteroid_config',
'planets_make_asteroid_generator_config',
'planets_make_asteroid_mesh_count',
'planets_make_asteroid_first_mesh',
'planets_make_asteroid_piece_mesh',
'planets_make_asteroid_tinted',
'planets_make_asteroid_returns_dict',
'planets_make_asteroid_idempotent']

EXPECTED_EXPRS = ['    private static Planet makeAsteroid(String name, Planet parent, Block base, Block tint, int seed, float tintThresh, int pieces, float scale, Cons<AsteroidGenerator> cgen){',
'        return new Planet(name, parent, 0.12f){{',
'            hasAtmosphere = false;',
'            camRadius = 0.68f * scale;',
'            icon = "commandRally";',
'            generator = new AsteroidGenerator();',
'            meshLoader = () -> {',
'public class Planets{']

INPUT_SYMBOLS = ['source_planets_make_asteroid_input.name', 'source_planets_make_asteroid_input.parent_name', 'source_planets_make_asteroid_input.base_name', 'source_planets_make_asteroid_input.tint_name', 'source_planets_make_asteroid_input.seed', 'source_planets_make_asteroid_input.tint_thresh', 'source_planets_make_asteroid_input.pieces', 'source_planets_make_asteroid_input.scale', 'source_planets_make_asteroid_input.tint_color', 'source_planets_make_asteroid_input.base_color', 'source_planets_make_asteroid_input.generator_config', 'source_planets_make_asteroid_result.planet']


class C08PlanetsMakeAsteroidTests(unittest.TestCase):
    def test_c08_planets_make_asteroid_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Planets.makeAsteroid(String, Planet, Block, Block, int, float, int, float, Cons)
        # (core/src/mindustry/content/Planets.java) is the single
        # method of N2648 (batch C8-34,
        # C8-29 SLOT-C1, Tier C,
        # the Planets.makeAsteroid heavy single):
        #     private static Planet makeAsteroid(String name, Planet parent, Block base, Block tint, int seed, float tintThresh, int pieces, float scale, Cons<AsteroidGenerator> cgen){
        #         return new Planet(name, parent, 0.12f){{
        #             hasAtmosphere = false;
        #             ...
        #             icon = "commandRally";
        #             generator = new AsteroidGenerator();
        #             cgen.get((AsteroidGenerator)generator);
        #             meshLoader = () -> { ... };
        #         }};
        #     }
        self.assertIn(
            'Planets.makeAsteroid(String, Planet, Block, Block, int, float, int, float, Cons)',
            ledger['N2648']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2648']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_planets_make_asteroid_state',
            ledger['N2648']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PlanetsMakeAsteroidProof',
            ledger['N2648']['runtime_proof'],
        )
        for name in ['test_c08_planets_make_asteroid_registration', 'test_all_c08_planets_make_asteroid_input_evidence_is_exact', 'test_planets_make_asteroid_state', 'test_reference_graph_and_actual_c08_planets_make_asteroid']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2648']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planets_make_asteroid_state'))
        self.assertTrue(ledger['N2648']['deferred_exprs'])

    def test_all_c08_planets_make_asteroid_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planets_make_asteroid_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/Planets.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2648']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planets_make_asteroid_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # Planets.makeAsteroid(String, Planet, Block, Block, int, float, int, float, Cons)
        # (core/src/mindustry/content/Planets.java)
        # Frame: the config fields are computed from the precomputed
        # inputs (radius literal 0.12f, camRadius 0.68f * scale);
        # the cgen callback effect arrives as the precomputed
        # generator_config dict; meshLoader is recorded as a
        # descriptor only -- no mesh is built in GD.
        for line in [
'static func source_planets_make_asteroid_state(name: String, parent_name: String, base_name: String, tint_name: String, seed: int, tint_thresh: float, pieces: int, scale: float, tint_color: Color, base_color: Color, generator_config: Dictionary) -> Dictionary:',
'\tvar tinted := Color(tint_color.r, tint_color.g, tint_color.b, 1.0 - tint_color.a)',
'\t\t"cam_radius": 0.68 * scale,',
'\t\t"mesh_count": 1 + maxi(pieces, 0),',
'\treturn {"planet": planet}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_planets_make_asteroid_state("),
            state.index("static func source_sector_allow_launch_schematics_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planets_make_asteroid(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetsMakeAsteroidProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANETS_MAKE_ASTEROID_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
