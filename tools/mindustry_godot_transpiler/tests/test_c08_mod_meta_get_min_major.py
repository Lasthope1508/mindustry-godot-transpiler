import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODS_STATE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
MOD_META_GET_MIN_MAJOR_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModMetaGetMinMajorProof.gd'

PROOF_KEYS = [
    'min_major_null_is_zero',
    'min_major_plain_8',
    'min_major_dotted_8_1',
    'min_major_triple_154_2_3',
    'min_major_abc_is_zero',
    'min_major_empty_is_zero',
    'min_major_12a_is_zero',
    'min_major_returns_int_not_float',
]

EXPECTED_EXPRS = [
    '        public int getMinMajor(){',
    '            String ver = minGameVersion == null ? "0" : minGameVersion;',
    '            int dot = ver.indexOf(".");',
    '            return dot != -1 ? Strings.parseInt(ver.substring(0, dot), 0) : Strings.parseInt(ver, 0);',
    '    public static class ModMeta{',
]

INPUT_SYMBOLS = [
    'source_mod_meta_get_min_major_state_input.min_game_version',
    'source_mod_meta_get_min_major_state_result.min_major',
]


class C08ModMetaGetMinMajorTests(unittest.TestCase):
    def test_c08_mod_meta_get_min_major_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ModMeta.getMinMajor() (Mods.java:1466-1470) is the fifth
        # of the six bundled methods of N2627 (C8-28 SLOT-B6,
        # Tier B -- Sector.name + Planet.getLastSector +
        # World.getQuadBounds + PayloadSeq.contains(Seq) +
        # ModMeta.getMinMajor + ModListing.toString):
        #     public int getMinMajor(){
        #         String ver = minGameVersion == null ? "0" : minGameVersion;
        #         int dot = ver.indexOf(".");
        #         return dot != -1 ? Strings.parseInt(ver.substring(0, dot), 0) : Strings.parseInt(ver, 0);
        #     }
        # on `public static class ModMeta` (Mods.java).
        # The N2627 ledger entry is shared by all six bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626).
        self.assertIn(
            'ModMeta.getMinMajor()',
            ledger['N2627']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2627']['source_symbols'])
        self.assertIn(
            'SourceModsState.source_mod_meta_get_min_major_state',
            ledger['N2627']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ModMetaGetMinMajorProof',
            ledger['N2627']['runtime_proof'],
        )
        for name in [
            'test_c08_mod_meta_get_min_major_registration',
            'test_all_c08_mod_meta_get_min_major_input_evidence_is_exact',
            'test_mod_meta_get_min_major_state',
            'test_reference_graph_and_actual_c08_mod_meta_get_min_major',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2627']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_meta_get_min_major_state'))
        self.assertTrue(ledger['N2627']['deferred_exprs'])

    def test_all_c08_mod_meta_get_min_major_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_meta_get_min_major_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2627']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mod_meta_get_min_major_state(self):
        mods_state = MODS_STATE.read_text(encoding='utf-8')
        # ModMeta.getMinMajor() (Mods.java:1466-1470)
        #         String ver = minGameVersion == null ? "0" : minGameVersion;
        #         int dot = ver.indexOf(".");
        #         return dot != -1 ? Strings.parseInt(ver.substring(0, dot), 0) : Strings.parseInt(ver, 0);
        # arc Strings.parseInt returns the default 0 for ANY string
        # that is not a pure integer, while GD to_int() reads a
        # numeric prefix -- the GD port validates the whole head
        # with is_valid_int() first.
        self.assertIn('static func source_mod_meta_get_min_major_state(min_game_version: Variant) -> Dictionary:', mods_state)
        self.assertIn('return {"min_major": int(head) if head.is_valid_int() else 0}', mods_state)
        # Placement: getMinMajor (Java 1466) sits after
        # shortDescription (Java 1450) in the ModMeta family.
        self.assertLess(
            mods_state.index('static func source_mod_meta_short_description_state('),
            mods_state.index('static func source_mod_meta_get_min_major_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = MOD_META_GET_MIN_MAJOR_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mod_meta_get_min_major(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModMetaGetMinMajorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MOD_META_GET_MIN_MAJOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
