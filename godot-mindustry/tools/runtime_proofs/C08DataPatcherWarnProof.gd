extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	# --- DataPatcher.warn(String, Object...) (N2709, core/src/mindustry/mod/DataPatcher.java)
	var patch_state: Dictionary = {"currently_applying_patch": {"warnings": []}, "currently_applying_content": null}
	var routed: Dictionary = state.source_data_patcher_warn_state(patch_state, "Invalid field '@' for '@'", ["hp", "copper"])
	proof["data_patcher_warn_format_substitutes_at"] = routed.get("formatted") == "Invalid field 'hp' for 'copper'"
	proof["data_patcher_warn_log_prefix"] = routed.get("log_message") == "[ContentPatcher] Invalid field 'hp' for 'copper'"
	proof["data_patcher_warn_routes_to_patch"] = routed.get("routed_to") == "patch" and routed.get("state").get("currently_applying_patch").get("warnings") == ["Invalid field 'hp' for 'copper'"]
	var bare: Dictionary = state.source_data_patcher_warn_state({"currently_applying_patch": null, "currently_applying_content": null}, "plain", [])
	proof["data_patcher_warn_no_context_routes_none"] = bare.get("routed_to") == "none" and bare.get("log_message") == "[ContentPatcher] plain"
	proof["data_patcher_warn_extra_at_stays_literal"] = state.source_data_patcher_warn_state(patch_state, "@ @ @", ["one"]).get("formatted") == "one @ @"
	proof["data_patcher_warn_extra_args_ignored"] = state.source_data_patcher_warn_state(patch_state, "@", ["one", "two"]).get("formatted") == "one"
	proof["data_patcher_warn_no_args_text_unchanged"] = state.source_data_patcher_warn_state(patch_state, "a@b", []).get("formatted") == "a@b"
	proof["data_patcher_warn_null_arg_precomputed_text"] = state.source_data_patcher_warn_state(patch_state, "value @", ["null"]).get("formatted") == "value null"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherWarnProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
