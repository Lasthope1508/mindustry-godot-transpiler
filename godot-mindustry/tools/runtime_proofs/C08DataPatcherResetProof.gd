extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	# --- DataPatcher.reset(Runnable) (N2709, core/src/mindustry/mod/DataPatcher.java)
	var base: Dictionary = {"visit_stack": ["v"], "usedpatches": ["u"], "resetters": [], "after_callbacks": ["a"]}
	var first: Dictionary = state.source_data_patcher_reset_state(base, "reset-attributes")
	proof["data_patcher_reset_appends_callback"] = first.get("state").get("resetters") == ["reset-attributes"]
	var second: Dictionary = state.source_data_patcher_reset_state(first.get("state"), "reset-rules")
	proof["data_patcher_reset_preserves_order"] = second.get("state").get("resetters") == ["reset-attributes", "reset-rules"]
	var third: Dictionary = state.source_data_patcher_reset_state(second.get("state"), "reset-attributes")
	proof["data_patcher_reset_duplicate_token_kept"] = third.get("state").get("resetters").size() == 3
	proof["data_patcher_reset_does_not_invoke"] = third.get("state").get("resetters")[2] == "reset-attributes"
	proof["data_patcher_reset_other_lists_untouched"] = third.get("state").get("visit_stack") == ["v"] and third.get("state").get("usedpatches") == ["u"] and third.get("state").get("after_callbacks") == ["a"]
	proof["data_patcher_reset_input_state_untouched"] = base.get("resetters").is_empty()
	proof["data_patcher_reset_empty_start"] = first.get("state").get("resetters").size() == 1
	var desc: Dictionary = state.source_data_patcher_reset_state(base, {"restore": "seq-index"})
	proof["data_patcher_reset_descriptor_callback_kept"] = desc.get("state").get("resetters") == [{"restore": "seq-index"}]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherResetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
