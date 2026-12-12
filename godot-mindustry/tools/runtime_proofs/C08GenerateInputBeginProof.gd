extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var before: Dictionary = {"x": 3, "y": 4, "floor": "sand", "block": "wall", "overlay": "ore-copper", "packed_data": 77, "width": 1, "height": 1, "buffer": "old"}
	var buffer: Array = ["t0", "t1"]
	var r: Dictionary = state.source_generate_input_begin_state(before, 40, 25, buffer)
	var out: Dictionary = r.get("state")
	proof["begin_sets_width"] = out.get("width") == 40
	proof["begin_sets_height"] = out.get("height") == 25
	proof["begin_sets_buffer"] = is_same(out.get("buffer"), buffer)
	proof["begin_preserves_xy"] = out.get("x") == 3 and out.get("y") == 4
	proof["begin_preserves_fields"] = out.get("floor") == "sand" and out.get("block") == "wall" and out.get("overlay") == "ore-copper" and out.get("packed_data") == 77
	proof["begin_input_not_mutated"] = before.get("width") == 1 and before.get("buffer") == "old"
	proof["begin_null_buffer"] = state.source_generate_input_begin_state(before, 2, 2, null).get("state").get("buffer") == null
	proof["begin_result_size"] = r.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GenerateInputBeginProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
