"""N3017: source-backed numeric receiver verification and preservation."""
import hashlib
import re
import tempfile
import unittest
from pathlib import Path
from mindustry_port.emitter import emit_gdscript_classes
from lvar_value_compatibility_fixture import without_lvar_value_abi

ROOT = Path(__file__).resolve().parents[3]
RELATIVE = Path("mindustry/logic/LVar.gd")
JAVA = ROOT / "mindustry-upstream/core/src/mindustry/logic/LVar.java"
BASELINE = 'd7ca41313a51e5b01929014dc335e31feff8cb290fa0cb4611f869c7a110f3d4'
NEW = {"numf": (6, "float"), "numfOrNan": (8, "float"), "numi": (9, "int")}

def emit(root, source):
    path = root / "source/mindustry/logic/LVar.java"
    path.parent.mkdir(parents=True)
    path.write_text(source, encoding="utf8")
    output = root / "classes"
    return output, emit_gdscript_classes(root / "source", output)

class C08LVarNumericAccessorsTests(unittest.TestCase):
    def test_all_previous_lvar_bytes_preserved_after_only_three_wrappers_removed(self):
        current = (ROOT / "godot-mindustry/src/generated/classes" / RELATIVE).read_text(encoding="utf8")
        current = without_lvar_value_abi(self, current)
        for name, (index, result) in NEW.items():
            declaration = f"func java_method_{name}_{index}(_args: Array = []) -> {result}:"
            self.assertIn(declaration, current)
            current, count = re.subn(r"(?ms)^func java_method_" + name + "_" + str(index) + r"\([^\n]*\n.*?(?=^(?:static )?func |\Z)",
                                    f"func java_method_{name}_{index}(_args: Array = []) -> Variant:\n\treturn null\n\n", current, count=1)
            self.assertEqual(count, 1)
        # N3018 independently pins all preceding bytes, including these three
        # numeric bodies. Restore only its newly selected stub for this older hash.
        current, count = re.subn(r"(?ms)^func java_method_set_14\([^\n]*\n.*?(?=^(?:static )?func |\Z)",
                                "func java_method_set_14(_args: Array = []) -> Variant:\n\treturn null\n\n",
                                current, count=1)
        self.assertEqual(count, 1)
        self.assertEqual(hashlib.sha256(current.encode()).hexdigest(), BASELINE)

    def test_regeneration_is_byte_deterministic_and_matches_selected_resource(self):
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            left, first = emit(Path(a), JAVA.read_text(encoding="utf8"))
            right, second = emit(Path(b), JAVA.read_text(encoding="utf8"))
            self.assertEqual(first["failures"], [])
            self.assertEqual(second["failures"], [])
            self.assertEqual(first["files"], [RELATIVE.as_posix()])
            self.assertEqual((left / RELATIVE).read_bytes(), (right / RELATIVE).read_bytes())
            self.assertEqual((left / RELATIVE).read_text(encoding="utf8"), (ROOT / "godot-mindustry/src/generated/classes" / RELATIVE).read_text(encoding="utf8"))

    def test_exact_java_float_and_virtual_num_cast_source_drift_is_rejected(self):
        original = JAVA.read_text(encoding="utf8")
        for old, new in [("(float)numval;", "numval;"), ("return (int)num();", "return (int)numOrNan();"),
                         ("Float.NaN : invalid(numval)", "0 : invalid(numval)")]:
            with self.subTest(mutation=new), tempfile.TemporaryDirectory() as temporary:
                self.assertIn(old, original)
                with self.assertRaisesRegex(ValueError, "LVar receiver route"):
                    emit(Path(temporary), original.replace(old, new, 1))
