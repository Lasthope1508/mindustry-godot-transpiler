import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
SECTORS_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderSectorsProof.gd'

PROOF_KEYS = [
    'sectors_returns_sectors',
    'sectors_uses_fixed_sector_ordinal',
    'sectors_returns_first_sector_by_id',
    'sectors_returns_same_array',
    'sectors_preserves_element_order',
    'sectors_returns_seq_not_single_sector',
    'sectors_returns_empty_seq_when_no_sectors',
    'sectors_returns_one_key_envelope',
]


class C08ContentLoaderSectorsTests(unittest.TestCase):
    def test_c08_content_loader_sectors_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2572']['godot_owner'], 'SourceContentRegistryRuntimeState.source_content_loader_sectors_state')
        # ContentLoader.sectors()
        # (ContentLoader.java:336-338) is a pure
        # delegate into getBy (N2558) with the type
        # ordinal fixed to 9 (sector): `return
        # getBy(ContentType.sector);` -- no logic
        # copied, no bounds-check, the Seq itself
        # is returned (the reference, not a copy).
        # This slice is CLEAN -- its body is 0-hit
        # in the ledger, no twin-register, no
        # deferred reserves it.
        self.assertEqual(
            ledger['N2572']['java_method'],
            'ContentLoader.sectors()',
        )
        self.assertEqual(
            ledger['N2572']['source_symbols'],
            [
                'source_content_loader_sectors_state_input.content_map',
                'source_content_loader_sectors_state_result.contents',
            ],
        )
        for name in ledger['N2572']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/ContentLoader.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_sectors_state'))
        self.assertEqual(ledger['N2572']['runtime_proof'], '/root/C08ContentLoaderSectorsProof')
        self.assertEqual(
            ledger['N2572']['tests'],
            [
                'test_c08_content_loader_sectors_registration',
                'test_all_c08_content_loader_sectors_input_evidence_is_exact',
                'test_content_loader_sectors_state',
                'test_reference_graph_and_actual_c08_content_loader_sectors',
            ],
        )
        self.assertTrue(ledger['N2572']['deferred_exprs'])

    def test_all_c08_content_loader_sectors_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2572']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_sectors_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in ledger['N2572']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_sectors_state(self):
        registry_state = REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.sectors()
        # (ContentLoader.java:336-338): a single
        # delegate -- `return
        # getBy(ContentType.sector);` -- into
        # source_content_loader_get_by_state (N2558)
        # with the ordinal fixed to 9 (sector); no
        # logic copied, no bounds-check, no copy.
        self.assertIn('static func source_content_loader_sectors_state(content_map: Array) -> Dictionary:', registry_state)
        self.assertIn('return source_content_loader_get_by_state(9, content_map)', registry_state)
        # Java order in the class: statusEffect(String)
        # (332) comes BEFORE sectors() (336), and
        # sectors() comes BEFORE sector(String)
        # (340), so the GD function lives after
        # source_content_loader_status_effect_state
        # (N2567) and before
        # source_content_loader_sector_state
        # (N2570), pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_content_loader_status_effect_state('),
            registry_state.index('static func source_content_loader_sectors_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_loader_sectors_state('),
            registry_state.index('static func source_content_loader_sector_state('),
        )
        proof = SECTORS_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_sectors(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderSectorsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_SECTORS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
