"""Register zero-credit generated compatibility ABI, not a Java method slice.

No source method is allocated, marked complete, or emitted by this registration.
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "godot-mindustry/src/generated/source_symbol_registry.json"
KEY = "java_completion.generated_transport"


def record():
    return {
        "status": "generated",
        "godot_owner": "JavaCompletion",
        "godot_symbol": "JavaCompletion",
        "runtime_path": "src/runtime/JavaCompletion.gd",
        "source_method_credit": 0,
        "java_expr": "JLS 14.1 normal/abrupt completion; generated transport, not a source field or method",
        "tests": ["test_java_completion_transport"],
        "runtime_proof": "tools/runtime_proofs/JavaCompletionTransportProof.gd",
        "acceptance_scope": "Carrier and selected fixture graph only; emitter/gameplay lowering, Throwable ancestry, catch/finally and GUI/MCP acceptance pending.",
        "generated_adapter_state": {
            "_kind": "Per-result tag; Kind.NORMAL_VALUE / NORMAL_VOID / THROW. Not source receiver state.",
            "_payload": "Normal return value or same source Throwable Object reference; null only for normal null/void under the protocol preconditions.",
        },
        "generated_adapter_api": {
            "kind": "Read completion tag before executing subsequent source statements.",
            "payload": "Read value/Throwable only after inspecting kind; no conversion or replacement.",
            "normal_value(value: Variant)": "New NORMAL_VALUE completion; false/zero/null are normal values.",
            "normal_void()": "New NORMAL_VOID completion, distinct from NORMAL_VALUE(null).",
            "throwing(throwable: Object)": "New THROW completion. Precondition: participating operation supplies its non-null source Throwable; no native-fault interception.",
            "_init(completion_kind: Kind, completion_payload: Variant)": "Internal carrier construction; production lowering uses tagged factories.",
        },
        "generated_adapter_temporaries": {
            "value": "normal_value input, no persistent source state",
            "throwable": "throwing input, identity preserved",
            "completion_kind": "constructor tag input",
            "completion_payload": "constructor payload input",
        },
        "rule": "Explicit per-call transport; no global pending flag, typed fallback, rollback or automatic unwinding. Every participating caller/callback must propagate the same THROW completion before subsequent source statements. Native errors remain unexpected host errors. This ABI alone closes no Java behavior or method debt.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    original = REGISTRY.read_text(encoding="utf8")
    data = json.loads(original)
    expected = record()
    if args.verify:
        assert data["symbols"].get(KEY) == expected, "completion ABI registration missing or drifted"
    elif KEY not in data["symbols"]:
        # Append exactly one canonical key; preserve existing entries/order/format.
        end = original.rfind('\n  },')
        assert end > 0
        addition = json.dumps({KEY: expected}, ensure_ascii=False, indent=2)[2:-2]
        addition = '\n'.join('  ' + line for line in addition.splitlines())
        updated = original[:end] + ',\n' + addition + original[end:]
        parsed = json.loads(updated)
        assert parsed["symbols"].pop(KEY) == expected
        assert parsed == data
        REGISTRY.write_text(updated, encoding="utf8", newline="\n")
    else:
        assert data["symbols"][KEY] == expected, "refuse to overwrite registration"
    print("JavaCompletion generated ABI: registered; source-method credit 0")


if __name__ == "__main__":
    main()
