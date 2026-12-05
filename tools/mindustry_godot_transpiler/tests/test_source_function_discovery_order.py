import tempfile
import unittest
from pathlib import Path

from mindustry_port.source_symbols import discover_godot_source_functions


class SourceFunctionDiscoveryOrderTests(unittest.TestCase):
    def test_discovery_preserves_case_sensitive_path_component_order(self):
        # Indexed audit shards use the canonical POSIX component order.
        # Include mixed case and a directory/file prefix pair: whole-path
        # string ordering and native Windows Path ordering both differ.
        expected = [
            'src/game/A/Leaf.gd',
            'src/game/A.gd',
            'src/game/SourceBuildPayloadBlockState.gd',
            'src/game/SourceBuilderDrawPlanState.gd',
            'src/game/Zeta.gd',
            'src/game/alpha.gd',
        ]
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for relative in reversed(expected + ['tools/runtime_proofs/Excluded.gd']):
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text('func source_example():\n\tpass\n', encoding='utf8')
            actual = discover_godot_source_functions(root)
            self.assertEqual([row['gdscript_path'] for row in actual], expected)
            self.assertEqual([row['function'] for row in actual], ['source_example'] * len(expected))


if __name__ == '__main__':
    unittest.main()
