extends Node

const state := preload("res://src/game/SourceUIState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var call: Dictionary = {"id": "job"}
	var r: Dictionary = state.source_ui_load_and_delegate_state(call)
	var ops: Array = r.get("ops")
	proof["delegate_op"] = ops[0][0] == "load_and" and ops[0][1] == "@loading"
	proof["default_text"] = ops[0][1] == "@loading"
	proof["call_identity"] = is_same(ops[0][2], call)
	proof["ops_count_1"] = ops.size() == 1
	proof["text_output"] = r.get("text") == "@loading"
	proof["delegate_target_load_and"] = ops[0][0] == "load_and"
	proof["no_show_op"] = not ops.has(["loadfrag_show", "@loading"])
	var r2: Dictionary = state.source_ui_load_and_delegate_state(call)
	proof["repeatable"] = r2.get("ops").size() == 1 and r2.get("text") == "@loading"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UiLoadAndDelegateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
