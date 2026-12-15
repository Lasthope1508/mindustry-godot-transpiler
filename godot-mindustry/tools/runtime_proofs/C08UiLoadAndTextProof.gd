extends Node

const state := preload("res://src/game/SourceUIState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var call: Dictionary = {"id": "job"}
	var r: Dictionary = state.source_ui_load_and_text_state("Loading", call)
	var ops: Array = r.get("ops")
	proof["show_first"] = ops[0] == ["loadfrag_show", "Loading"]
	proof["run_task_delay_7"] = ops[1] == ["run_task", 7.0]
	proof["call_run_after_delay"] = ops[2][0] == "call_run" and is_same(ops[2][1], call)
	proof["hide_last"] = ops[3] == ["loadfrag_hide"]
	var r2: Dictionary = state.source_ui_load_and_text_state("@loading", call)
	proof["text_passthrough"] = r2.get("ops")[0] == ["loadfrag_show", "@loading"]
	proof["call_identity"] = is_same(ops[2][1], call)
	proof["ops_count_4"] = ops.size() == 4
	proof["delay_output_7"] = r.get("delay") == 7.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UiLoadAndTextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
