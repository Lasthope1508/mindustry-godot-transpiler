import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
BULLET_INT_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderBulletIntProof.gd'

PROOF_KEYS = [
    'bullet_int_normal_branch',
    'bullet_int_out_of_range_is_null',
    'bullet_int_mapper_branch',
    'bullet_int_mapper_fallback_to_zero',
    'bullet_int_mapper_negative_is_null',
    'bullet_int_empty_mapper_falls_through',
    'bullet_int_null_mapper_entry_falls_through',
    'bullet_int_returns_one_key_envelope',
]

EXPECTED_EXPRS = [
    '    public BulletType bullet(int id){',
    '        return getByID(ContentType.bullet, id);',
    '    }',
]


class C08ContentLoaderBulletIntTests(unittest.TestCase):
    def test_c08_content_loader_bullet_int_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ContentLoader.bullet(int)
        # (ContentLoader.java:324-326) is the third
        # of the five bundled methods of N2607
        # (C8-26 SLOT-A2, Tier A -- the ContentLoader
        # + Content leftovers):
        #     public BulletType bullet(int id){
        #         return getByID(ContentType.bullet, id);
        #     }
        # on `public class ContentLoader`
        # (ContentLoader.java:27). A pure delegate
        # into getByID (N2551) with the type fixed
        # to ContentType.bullet (ordinal 3,
        # ctype/ContentType.java declares item=0,
        # block=1, mech_UNUSED=2, bullet=3). NO
        # logic is copied: the mapper activation
        # triple-condition, the fallback to
        # contentMap[3][0] (default ID 0) and the
        # negative-id null all live in the callee
        # (N2551). The `_int` suffix is mandatory:
        # there is no bullet(String) overload, but
        # the suffix follows the getByID delegate
        # family (block(int) N2559, liquid(int)
        # N2562). The N2607 ledger entry is shared
        # by all five bundled methods, so this test
        # asserts its own method/symbols/proof are
        # present in the combined entry (combined
        # java_method, godot_owner and runtime_proof
        # use the "; " separator precedent of
        # N1800/N2585/N2599).
        self.assertIn(
            'ContentLoader.bullet(int)',
            ledger['N2607']['java_method'],
        )
        self.assertIn(
            'source_content_loader_bullet_int_state_input.id',
            ledger['N2607']['source_symbols'],
        )
        self.assertIn(
            'source_content_loader_bullet_int_state_input.content_map',
            ledger['N2607']['source_symbols'],
        )
        self.assertIn(
            'source_content_loader_bullet_int_state_input.temporary_mapper',
            ledger['N2607']['source_symbols'],
        )
        self.assertIn(
            'source_content_loader_bullet_int_state_result.content',
            ledger['N2607']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_content_loader_bullet_int_state',
            ledger['N2607']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ContentLoaderBulletIntProof',
            ledger['N2607']['runtime_proof'],
        )
        for name in [
            'test_c08_content_loader_bullet_int_registration',
            'test_all_c08_content_loader_bullet_int_input_evidence_is_exact',
            'test_content_loader_bullet_int_state',
            'test_reference_graph_and_actual_c08_content_loader_bullet_int',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2607']['tests'])
        for symbol_name in [
            'source_content_loader_bullet_int_state_input.id',
            'source_content_loader_bullet_int_state_input.content_map',
            'source_content_loader_bullet_int_state_input.temporary_mapper',
            'source_content_loader_bullet_int_state_result.content',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/ContentLoader.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_bullet_int_state'))
        self.assertTrue(ledger['N2607']['deferred_exprs'])

    def test_all_c08_content_loader_bullet_int_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in [
            'source_content_loader_bullet_int_state_input.id',
            'source_content_loader_bullet_int_state_input.content_map',
            'source_content_loader_bullet_int_state_input.temporary_mapper',
            'source_content_loader_bullet_int_state_result.content',
        ]:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_bullet_int_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_content_loader_bullet_int_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # ContentLoader.bullet(int)
        # (ContentLoader.java:324-326): a one-line
        # delegate -- `return
        # getByID(ContentType.bullet, id);` -- into
        # the N2551 callee with the type ordinal
        # fixed to 3 (bullet, ContentType.java: the
        # fourth declared constant, item=0, block=1,
        # mech_UNUSED=2, bullet=3). NO logic is
        # copied: the mapper branch, the fallback
        # to contentMap[3][0] and the negative-id
        # null all live in
        # source_content_loader_get_by_id_state.
        self.assertIn('static func source_content_loader_bullet_int_state(id: int, content_map: Array, temporary_mapper) -> Dictionary:', registry_state)
        self.assertIn('return source_content_loader_get_by_id_state(3, id, content_map, temporary_mapper)', registry_state)
        # Java order in the class: bullets (320)
        # comes BEFORE bullet(int) (324), which
        # comes BEFORE statusEffects (328), so the
        # GD function lives between
        # source_content_loader_bullets_state and
        # source_content_loader_status_effects_state,
        # pinned by assertLess.
        self.assertLess(
            registry_state.index('static func source_content_loader_bullets_state('),
            registry_state.index('static func source_content_loader_bullet_int_state('),
        )
        self.assertLess(
            registry_state.index('static func source_content_loader_bullet_int_state('),
            registry_state.index('static func source_content_loader_status_effects_state('),
        )
        proof = BULLET_INT_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_bullet_int(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderBulletIntProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_BULLET_INT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
