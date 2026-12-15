extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_item_load_icon_state("copper", 3, 0, 0.5, 0.0)
	proof["item_load_icon_super_op"] = r.get("ops")[0] == {"op": "super_load_icon"}
	proof["item_load_icon_plain_regions"] = r.get("regions") == ["copper1", "copper2", "copper3"] and r.get("regions_length") == 3
	var rt: Dictionary = state.source_item_load_icon_state("copper", 2, 2, 0.5, 0.0)
	proof["item_load_icon_transition_regions"] = rt.get("regions") == ["copper1", "copper-t1", "copper-t2", "copper2", "copper-t4", "copper-t5"]
	var ops: Array = rt.get("ops")
	proof["item_load_icon_copies"] = ops[ops.size() - 3] == {"op": "copy_full_icon"} and ops[ops.size() - 2] == {"op": "copy_ui_icon"} and ops[ops.size() - 1].get("op") == "events_run_update"
	proof["item_load_icon_frame_pick"] = state.source_item_load_icon_state("copper", 3, 0, 0.5, 1.6).get("frame") == 0 and state.source_item_load_icon_state("copper", 3, 0, 0.0, 1.0).get("frame") == 2147483647 % 3
	var rn: Dictionary = state.source_item_load_icon_state("copper", 0, 2, 0.5, 1.0)
	proof["item_load_icon_no_frames"] = rn.get("regions") == [] and rn.get("frame") == null and rn.get("ops").size() == 1
	var rx: Dictionary = state.source_item_load_icon_state("copper", 2, -3, 0.5, 0.0)
	proof["item_load_icon_negative_length_throws"] = rx.get("throws") == "NegativeArraySizeException" and rx.get("regions_length") == -4
	proof["item_load_icon_result_shape"] = r.keys().size() == 5 and r.has("ops") and r.has("regions") and r.has("frame") and r.has("throws")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemLoadIconProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
