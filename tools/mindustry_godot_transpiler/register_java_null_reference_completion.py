"""Zero-credit checked null/identity foundation; no Java method slice allocated."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "godot-mindustry/src/generated/source_symbol_registry.json"
KEY = "java_null_reference.generated_compatibility"


def record():
    return {
        "status": "generated",
        "godot_owner": "JavaReferenceOperations",
        "godot_symbol": "JavaReferenceOperations.require_receiver",
        "source_method_credit": 0,
        "java_expr": "NullPointerException for null instance-field receiver; Java exception ancestry identity only",
        "tests": ["test_java_null_reference_completion", "test_java_completion_transport"],
        "runtime_proof": "tools/runtime_proofs/JavaNullReferenceCompletionProof.gd",
        "generated_adapter_api": {
            "JavaReferenceOperations.require_receiver(receiver: Object)": "NORMAL_VALUE(same receiver) or THROW(fresh identity-skeleton NullPointerException); no field access, eager invocation check or host error interception.",
            "JavaExceptionIdentity.matches_type(throwable: Object, java_type: String)": "Trusted Script resource/base-script identity for the four registered exception skeletons and their Object ancestry; rejects fake JAVA_NAME strings. Not a generic Java instanceof implementation.",
        },
        "generated_adapter_state": {
            "JavaExceptionIdentity.CLASS_SCRIPTS": "Immutable adapter mapping source class names to trusted script resources; no source receiver fields or global pending error.",
        },
        "generated_adapter_temporaries": {
            "receiver": "exact current receiver reference checked at source dereference point",
            "throwable": "identity query reference, no mutation",
            "java_type": "source type query, not a self-reported object marker",
            "script": "query-local Script/base-script traversal, not source state",
        },
        "identity_sources": {
            "java.lang.Throwable": {"source": "java.base/java/lang/Throwable.java", "line": 114, "sha256": "52cd06b62a1ef85ec8e45a1d30ef6d6fe94339333d38a5704b5883d40eaf54e7", "runtime": "src/runtime/java_lang/Throwable.gd"},
            "java.lang.Exception": {"source": "java.base/java/lang/Exception.java", "line": 45, "sha256": "d3858121c341cf6b8babc190ac6b369ade54d80a615b7453d420c1ed54fea57f", "runtime": "src/runtime/java_lang/Exception.gd"},
            "java.lang.RuntimeException": {"source": "java.base/java/lang/RuntimeException.java", "line": 43, "sha256": "4f04cfd6d50341c920fc01917bffe932a0b86f06179fd52ac8eba293a3078e5c", "runtime": "src/runtime/java_lang/RuntimeException.gd"},
            "java.lang.NullPointerException": {"source": "java.base/java/lang/NullPointerException.java", "line": 51, "sha256": "23ea9df4ac6bc3ae4924b52598e06942deb709e2c4c3fa480b32c832bf0957e1", "runtime": "src/runtime/java_lang/NullPointerException.gd"},
        },
        "source_artifact": "Microsoft OpenJDK 17.0.19.10-hotspot lib/src.zip; ancestry facts only, no JDK method bodies copied",
        "acceptance_scope": "Native headless identity/null fixture graph only. Full Throwable initialization/messages/causes/stack traces/suppression, Java catch/finally, emitter/gameplay lowering, GUI/MCP and batch gate remain pending.",
        "rule": "Compatibility prerequisites only. Zero methods closed; checked operation must be lowered at exact evaluation point and every caller must propagate THROW. Do not claim these identity skeletons are complete Java Throwable objects or suppress native errors.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    original = REGISTRY.read_text(encoding="utf8")
    data = json.loads(original)
    expected = record()
    if args.verify:
        assert data["symbols"].get(KEY) == expected, "checked null compatibility registration missing/drifted"
    elif KEY not in data["symbols"]:
        end = original.rfind('\n  },')
        assert end > 0
        addition = json.dumps({KEY: expected}, ensure_ascii=False, indent=2)[2:-2]
        addition = '\n'.join('  ' + line for line in addition.splitlines())
        updated = original[:end] + ',\n' + addition + original[end:]
        parsed = json.loads(updated)
        assert parsed["symbols"].pop(KEY) == expected and parsed == data
        REGISTRY.write_text(updated, encoding="utf8", newline="\n")
    else:
        assert data["symbols"][KEY] == expected, "refuse to overwrite existing owner"
    print("Checked null/exception identity compatibility registered; source-method credit 0")


if __name__ == "__main__":
    main()
