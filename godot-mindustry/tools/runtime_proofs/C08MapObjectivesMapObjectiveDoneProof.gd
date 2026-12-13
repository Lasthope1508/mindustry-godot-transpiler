extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_map_objectives_map_objective_done_state(["a", "b", "c"], ["b"], ["d"], "print 1")
	proof["done_removes_flags"] = not r.get("flags").has("b") and r.get("flags").has("a")
	proof["done_adds_flags"] = r.get("flags") == ["a", "c", "d"]
	var both: Dictionary = state.source_map_objectives_map_objective_done_state(["a", "b"], ["b"], ["b", "e"], null)
	proof["done_remove_before_add"] = both.get("flags") == ["a", "b", "e"]
	proof["done_completed_true"] = r.get("completed") == true and both.get("completed") == true
	proof["done_logic_script_call"] = r.get("calls") == [["run_logic_script", "print 1"]]
	proof["done_null_code_still_called"] = both.get("calls") == [["run_logic_script", null]]
	var dup: Dictionary = state.source_map_objectives_map_objective_done_state(["a"], [], ["a", "f", "f"], null)
	proof["done_duplicate_added_deduped"] = dup.get("flags") == ["a", "f"]
	var input: Array = ["a", "b"]
	state.source_map_objectives_map_objective_done_state(input, ["a"], ["z"], null)
	proof["done_input_not_mutated"] = input == ["a", "b"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesMapObjectiveDoneProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
