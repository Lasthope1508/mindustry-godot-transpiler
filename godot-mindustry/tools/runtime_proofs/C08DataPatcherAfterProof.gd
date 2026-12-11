extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	# --- DataPatcher.after(Runnable) (N2709, core/src/mindustry/mod/DataPatcher.java)
	var base: Dictionary = {"visit_stack": ["v"], "usedpatches": ["u"], "resetters": ["r"], "after_callbacks": []}
	var first: Dictionary = state.source_data_patcher_after_state(base, "after-one")
	proof["data_patcher_after_appends_callback"] = first.get("state").get("after_callbacks") == ["after-one"]
	var second: Dictionary = state.source_data_patcher_after_state(first.get("state"), "after-two")
	proof["data_patcher_after_preserves_order"] = second.get("state").get("after_callbacks") == ["after-one", "after-two"]
	var third: Dictionary = state.source_data_patcher_after_state(second.get("state"), "after-one")
	proof["data_patcher_after_duplicate_token_kept"] = third.get("state").get("after_callbacks").size() == 3
	proof["data_patcher_after_does_not_invoke"] = third.get("state").get("after_callbacks")[2] == "after-one"
	proof["data_patcher_after_other_lists_untouched"] = third.get("state").get("visit_stack") == ["v"] and third.get("state").get("usedpatches") == ["u"] and third.get("state").get("resetters") == ["r"]
	proof["data_patcher_after_input_state_untouched"] = base.get("after_callbacks").is_empty()
	proof["data_patcher_after_empty_start"] = first.get("state").get("after_callbacks").size() == 1
	var desc: Dictionary = state.source_data_patcher_after_state(base, {"after_patch": "copper"})
	proof["data_patcher_after_after_patch_descriptor_kept"] = desc.get("state").get("after_callbacks") == [{"after_patch": "copper"}]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherAfterProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
