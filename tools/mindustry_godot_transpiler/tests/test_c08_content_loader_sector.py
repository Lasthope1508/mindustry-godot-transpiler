import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
SECTOR_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderSectorProof.gd'

PROOF_KEYS = [
    'sector_normal_branch',
    'sector_null_name_is_null',
    'sector_null_map_is_null',
    'sector_no_block_fallback',
    'sector_fallback_missing_keeps_name',
    'sector_missing_name_is_null',
    'sector_returns_content_passthrough',
    'sector_returns_one_key_envelope',
]


class C08ContentLoaderSectorTests(unittest.TestCase):
    def test_c08_content_loader_sector_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2570']['godot_owner'], 'SourceContentRegistryRuntimeState.source_content_loader_sector_state')
        # ContentLoader.sector(String)
        # (ContentLoader.java:340-342) is a pure
        # delegate into getByName (N2554) with the
        # type fixed to ContentType.sector (ordinal
        # 9): no logic is copied -- the null-name
        # guard, the null-map guard, the block-only
        # fallback and the map lookup all live in
        # the callee. This slice is CLEAN -- its
        # body is 0-hit in the ledger, no
        # twin-register, no deferred reserves it.
        # NO `_string` suffix: sector has NO
        # overload at all (only one `sector(` in
        # ContentLoader.java), unlike
        # item/unit/block/liquid. The plural
        # sectors() (336-338, delegate into getBy)
        # is a different method and a later slot
        # (C8-16 SLOT-A) -- the registry prefix
        # boundary matters both ways: the key
        # source_content_loader_sector_state does
        # NOT match a sectors_state key.
        self.assertEqual(
            ledger['N2570']['java_method'],
            'ContentLoader.sector(String)',
        )
        self.assertEqual(
            ledger['N2570']['source_symbols'],
            [
                'source_content_loader_sector_state_input.name',
                'source_content_loader_sector_state_input.name_map',
                'source_content_loader_sector_state_input.fallback_map',
                'source_content_loader_sector_state_result.content',
            ],
        )
        expected_sources = {
            'source_content_loader_sector_state_input.name': 'core/src/mindustry/core/ContentLoader.java',
            'source_content_loader_sector_state_input.name_map': 'core/src/mindustry/core/ContentLoader.java',
            'source_content_loader_sector_state_input.fallback_map': 'core/src/mindustry/io/SaveFileReader.java',
            'source_content_loader_sector_state_result.content': 'core/src/mindustry/core/ContentLoader.java',
        }
        for name in ledger['N2570']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], expected_sources[name])
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_sector_state'))
        self.assertEqual(ledger['N2570']['runtime_proof'], '/root/C08ContentLoaderSectorProof')
        self.assertEqual(
            ledger['N2570']['tests'],
            [
                'test_c08_content_loader_sector_registration',
                'test_all_c08_content_loader_sector_input_evidence_is_exact',
                'test_content_loader_sector_state',
                'test_reference_graph_and_actual_c08_content_loader_sector',
            ],
        )
        self.assertTrue(ledger['N2570']['deferred_exprs'])

    def test_all_c08_content_loader_sector_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2570']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_sector_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in ledger['N2570']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_sector_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.sector(String)
        # (ContentLoader.java:340-342): a one-line
        # delegate -- `return
        # getByName(ContentType.sector, name);` --
        # into the N2554 callee with the type
        # ordinal fixed to 9 (sector,
        # ContentType.java declares item=0, block=1,
        # mech_UNUSED=2, bullet=3, liquid=4,
        # status=5, unit=6, weather=7,
        # effect_UNUSED=8, sector=9, the tenth
        # declared constant). NO logic is copied:
        # the null-name guard, the null-map guard,
        # the block-only fallback and the map lookup
        # all live in
        # source_content_loader_get_by_name_state.
        self.assertIn('static func source_content_loader_sector_state(name, name_map, fallback_map: Dictionary) -> Dictionary:', registry_state)
        self.assertIn('return source_content_loader_get_by_name_state(9, name, name_map, fallback_map)', registry_state)
        # Java order in the class: statusEffects()
        # (328) comes BEFORE sector(String) (340),
        # which comes BEFORE unit(int) (348), so
        # the GD function lives after
        # source_content_loader_status_effects_state
        # (N2569) and before
        # source_content_loader_unit_int_state
        # (N2563), pinned by assertLess both ways.
        # (sectors() at 336 is not ported yet, so
        # statusEffects() is the nearest ported
        # predecessor.)
        self.assertLess(
            registry_state.index('static func source_content_loader_status_effects_state('),
            registry_state.index('static func source_content_loader_sector_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_loader_sector_state('),
            registry_state.index('static func source_content_loader_unit_int_state('),
        )
        proof = SECTOR_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_sector(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderSectorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_SECTOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
