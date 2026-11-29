import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WAVE_SPAWN_STATE = ROOT / 'godot-mindustry/src/game/SourceWaveSpawnRuntimeState.gd'
READ_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C07SpawnGroupReadProof.gd'

PROOF_KEYS = [
    'read_type_dagger_fallback',
    'read_type_valid_lookup',
    'read_unconditional_defaults',
    'read_conditional_fields_only_when_present',
    'read_payloads_removes_nulls',
    'read_boss_effect_numeric_eight',
    'read_effect_string_and_missing',
    'read_returns_envelope_and_mutates_input',
]


class C07SpawnGroupReadTests(unittest.TestCase):
    def test_c07_spawn_group_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2504']['godot_owner'], 'SourceWaveSpawnRuntimeState.source_spawn_group_read_state')
        # SpawnGroup.read(Json, JsonValue) (SpawnGroup.java:131-156)
        # is a CONDITIONAL mutator: the unconditional fields
        # (type/begin/end/spacing/max/unitScaling/shields/
        # shieldScaling/unitAmount/spawn/effect) are always
        # overwritten from the data dict (with the Java field
        # defaults when a key is missing), while the
        # conditional fields (payloads/items/team) are only
        # overwritten when their key is present in the data.
        # The content lookups are precomputed inputs, never
        # ported: content.unit(LegacyIO.unitMap.get(tname,
        # tname)) arrives as resolved_type + the
        # resolved_type_internal flag, content.statusEffect(name)
        # as resolved_effect, the content::unit-mapped payloads
        # as mapped_payloads (nulls still present -- read
        # itself removes them), json.readValue(ItemStack.class)
        # as items_value, and Team.get(id) as team_value.
        # The bare signature `public void read(Json json,
        # JsonValue data){` is NOT registered: it is already
        # an exact_expr of N1783 (Attributes.read, a different
        # class with a different body) as a shared override
        # signature only -- the N2481/N2503 precedent -- so the
        # registered exact_exprs are the 18 body lines, all
        # 0-hit in the ledger at slice time.
        self.assertEqual(
            ledger['N2504']['java_method'],
            'SpawnGroup.read(Json, JsonValue)',
        )
        self.assertEqual(
            ledger['N2504']['source_symbols'],
            [
                'source_spawn_group_read_state_input.group',
                'source_spawn_group_read_state_input.data',
                'source_spawn_group_read_state_input.resolved_type',
                'source_spawn_group_read_state_input.resolved_type_internal',
                'source_spawn_group_read_state_input.resolved_effect',
                'source_spawn_group_read_state_input.mapped_payloads',
                'source_spawn_group_read_state_input.items_value',
                'source_spawn_group_read_state_input.team_value',
                'source_spawn_group_read_state_result.read',
            ],
        )
        for name in ledger['N2504']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/game/SpawnGroup.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceWaveSpawnRuntimeState.source_spawn_group_read_state'))
        self.assertEqual(ledger['N2504']['runtime_proof'], '/root/C07SpawnGroupReadProof')
        self.assertEqual(
            ledger['N2504']['tests'],
            [
                'test_c07_spawn_group_read_registration',
                'test_all_c07_spawn_group_read_input_evidence_is_exact',
                'test_spawn_group_read_state',
                'test_reference_graph_and_actual_c07_spawn_group_read',
            ],
        )
        self.assertTrue(ledger['N2504']['deferred_exprs'])

    def test_all_c07_spawn_group_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2504']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWaveSpawnRuntimeState.source_spawn_group_read_state'))
        slice_sources = {
            'core/src/mindustry/game/SpawnGroup.java',
        }
        upstream = {source: (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8') for source in slice_sources}
        for expr in ledger['N2504']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertTrue(any(expr in text for text in upstream.values()), expr)

    def test_spawn_group_read_state(self):
        wave_spawn = WAVE_SPAWN_STATE.read_text(encoding='utf-8')
        # SpawnGroup.read(Json, JsonValue)
        # (SpawnGroup.java:131-156) reads the group back from
        # the sparse JSON object write() (N2503) produced:
        # type comes from the precomputed content.unit lookup
        # of the (legacy-mapped) "type" name -- a null lookup
        # OR an internal type falls back to dagger (:134-135);
        # a missing "type" key defaults to "dagger" before the
        # lookup (:132). The unconditional fields read with the
        # Java field defaults (begin 0, end never, spacing 1,
        # max 40, unitScaling from the RENAMED key "scaling"
        # default never, shields 0, shieldScaling 0,
        # unitAmount from the RENAMED key "amount" default 1,
        # spawn -1) -- mirroring exactly the sparse conditions
        # of write (N2503) and using the Java FIELD defaults
        # (end never = 2147483647, unitScaling never =
        # 2147483648.0), NOT this file's SPAWN_GROUP_*_DEFAULT
        # fill constants. The conditional fields (payloads,
        # items, team) are only overwritten when their key is
        # present in the data; payloads are mapped through
        # content::unit and nulls are REMOVED by read itself
        # (:145). The legacy boss effect: a numeric "effect"
        # equal to 8 means StatusEffects.boss (:151-152);
        # otherwise the effect comes from the precomputed
        # content.statusEffect lookup of the string effect, or
        # of "none" when the effect is absent or not a string
        # (:154). GD returns the mutated group in the one-key
        # envelope {"read": group} (the N2503 envelope
        # precedent) and mutates the input group Dictionary
        # in place, exactly as Java mutates `this`.
        self.assertIn('static func source_spawn_group_read_state(group: Dictionary, data: Dictionary, resolved_type: Variant, resolved_type_internal: bool, resolved_effect: Variant, mapped_payloads: Array, items_value: Variant, team_value: Variant) -> Dictionary:', wave_spawn)
        self.assertIn('return {"read": group}', wave_spawn)
        # Function order follows Java order: read(Json,
        # JsonValue) (SpawnGroup.java:131-156) comes after
        # write(Json) (:112-128) and before toString()
        # (:159-172), so source_spawn_group_read_state sits
        # between source_spawn_group_write_state and
        # source_spawn_group_to_string_state in this file.
        self.assertLess(
            wave_spawn.index('static func source_spawn_group_write_state('),
            wave_spawn.index('static func source_spawn_group_read_state('),
        )
        self.assertLess(
            wave_spawn.index('static func source_spawn_group_read_state('),
            wave_spawn.index('static func source_spawn_group_to_string_state('),
        )
        # The proof drives the mutator with synthetic inputs
        # (no live tick, no wave state, no Json object): a
        # null/internal type lookup falls back to dagger, a
        # valid lookup keeps its type, empty data reads all
        # Java defaults, payloads/items/team are untouched
        # when their keys are absent and set when present,
        # payload nulls are removed, a numeric effect of 8
        # means boss, a string effect comes from the lookup,
        # and the result is the one-key envelope over the
        # mutated input group.
        proof = READ_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c07_spawn_group_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C07SpawnGroupReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_07_SPAWN_GROUP_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
