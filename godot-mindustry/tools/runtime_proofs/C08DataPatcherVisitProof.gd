extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	# --- DataPatcher.visit(Object) (N2709, core/src/mindustry/mod/DataPatcher.java)
	var base: Dictionary = {"visit_stack": [], "usedpatches": [], "resetters": [], "after_callbacks": []}
	var first: Dictionary = state.source_data_patcher_visit_state(base, {"token": "copper", "is_content": true})
	proof["data_patcher_visit_stack_appends_always"] = first.get("state").get("visit_stack") == ["copper"]
	proof["data_patcher_visit_content_registers_after_patch"] = first.get("registered_after_patch") == true and first.get("state").get("after_callbacks") == [{"after_patch": "copper"}]
	proof["data_patcher_visit_usedpatches_adds_content"] = first.get("state").get("usedpatches") == ["copper"]
	var second: Dictionary = state.source_data_patcher_visit_state(first.get("state"), {"token": "copper", "is_content": true})
	proof["data_patcher_visit_second_visit_no_duplicate_callback"] = second.get("registered_after_patch") == false and second.get("state").get("after_callbacks").size() == 1 and second.get("state").get("usedpatches").size() == 1
	proof["data_patcher_visit_second_visit_still_stacks"] = second.get("state").get("visit_stack") == ["copper", "copper"]
	var plain: Dictionary = state.source_data_patcher_visit_state(base, {"token": "plain-object", "is_content": false})
	proof["data_patcher_visit_non_content_no_registration"] = plain.get("registered_after_patch") == false and plain.get("state").get("after_callbacks").is_empty()
	proof["data_patcher_visit_non_content_not_in_usedpatches"] = plain.get("state").get("usedpatches").is_empty() and plain.get("state").get("visit_stack") == ["plain-object"]
	proof["data_patcher_visit_input_state_untouched"] = base.get("visit_stack").is_empty() and base.get("usedpatches").is_empty() and base.get("after_callbacks").is_empty()
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherVisitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
