"""N3018 actual LVar.set binding; local proofs, pending caller/batch acceptance.

Root approves replacing only set_14's old unimplemented stub after six FREE checks.
No twin body owner was found. No existing source-method assertion is removed.
"""
import argparse
import json
from pathlib import Path
from mindustry_port import source_symbols, source_ssot
from mindustry_port.emitter import _l_var_receiver_lines
from mindustry_port.java_ast import parse_java_file
from register_c08_l_var_generated_receiver import preserve_json

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / "godot-mindustry"
GENERATED = GODOT / "src/generated"
JAVA = "core/src/mindustry/logic/LVar.java"
KEY = "source_l_var_set.generated_receiver"


def records():
    path = ROOT / "mindustry-upstream" / JAVA
    source = path.read_text(encoding="utf8")
    parsed = parse_java_file(path, ROOT / "mindustry-upstream/core/src")
    parsed["_source_text"] = source
    assert _l_var_receiver_lines(parsed, parsed["types"][0])
    exact = ["public void set(LVar other){", "isobj = other.isobj;", "if(isobj){",
             "objval = other.objval;", "numval = invalid(other.numval) ? 0 : other.numval;"]
    assert all(expression in source for expression in exact)
    rule = ("Actual generated seven-field LVar receiver; direct source field reads/writes, no constant guard. "
            "Object branch copies same objval and preserves numval bits; numeric branch uses lexical base invalid "
            "then +0 or exact binary64, preserving stale objval. Null other produces explicit THROW before any write. "
            "Callers must inspect/propagate completion; no typed dummy return or native-error swallowing.")
    symbol = dict(status="source-backed", source_slice="N3018", java_source=JAVA,
        java_method="LVar.set(LVar other)", java_expr="\n".join(exact),
        godot_owner="LVar.java_method_set_14", godot_symbol=KEY,
        generated_owner="LVar.java_method_set_14", generated_return_type="Variant", generated_static=False,
        source_params=[{"name": "other", "type": "LVar", "nullable": True}],
        source_method_credit=0, planned_source_method_credit=1,
        receiver_prerequisite_slice="N3014", receiver_state_schema="source_l_var_receiver",
        generated_completion_contract={"normal": "JavaCompletion.NORMAL_VOID", "abrupt": "JavaCompletion.THROW(same Throwable object)",
            "source_return": "void", "caller_obligation": "Propagate THROW before subsequent source statements; only instrumented callers are accepted.",
            "limits": "NullPointerException identity skeleton only; full Throwable behavior and LExecutor callers pending."},
        generated_adapter_temporaries={"_java_other_completion": "Checked first dereference result; no persistent source state.",
            "_java_other_script": "Host binding validation walks real Script ancestry; no fake marker or gameplay state."},
        tests=["test_c08_l_var_set"], runtime_proof="/root/C08LVarSetProof.get_proof_state", rule=rule)
    ledger = dict(status="in-progress", java_source=JAVA, java_class="mindustry.logic.LVar",
        java_method="LVar.set(LVar other)", godot_owner="LVar.java_method_set_14",
        source_method_credit=0, planned_source_method_credit=1, exact_exprs=exact,
        source_symbols=[KEY], tests=["test_c08_l_var_set"], runtime_proof=symbol["runtime_proof"], rule=rule,
        deferred_exprs=["Native GUI/MCP, affected/wiring and final batch gate required before acceptance/credit.",
            "SetI.run/SelectI.run and LExecutor live callers not implemented by this leaf binding.",
            "Full Throwable messages/causes/stack traces/suppression and Java catch/finally remain open.",
            "Host malformed argument-array/type assertions are binding preconditions, not source Java exceptions."])
    return symbol, ledger


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    symbol, ledger = records()
    expected = {"source_symbol_registry": ("symbols", KEY, symbol),
                "source_slice_ledger": ("slices", "N3018", ledger)}
    originals = {}
    needs_write = False
    for name, (root, key, value) in expected.items():
        path = GENERATED / (name + ".json")
        original = path.read_text(encoding="utf8")
        current = json.loads(original)[root]
        if args.verify:
            assert current.get(key) == value, f"missing/drifted {key}"
        else:
            assert key not in current or current[key] == value, f"refuse to overwrite owner {key}"
            needs_write = needs_write or key not in current
        originals[path] = (original, root)
    if not args.verify and needs_write:
        source_symbols.upsert_source_symbols(GODOT, {KEY: symbol})
        source_symbols.upsert_source_slice(GODOT, "N3018", ledger)
        manifest = json.loads((GENERATED / "source_ssot_modules.json").read_text(encoding="utf8"))
        for name, entry in manifest["modules"].items():
            if entry.get("canonical_module") in ("registry", "slice_ledger"):
                source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))
        for path, (original, root) in originals.items():
            preserve_json(path, original, root)
    print(json.dumps({"N3018": "verified" if args.verify else "registered", "status": "in-progress", "credit": 0}))


if __name__ == "__main__":
    main()
