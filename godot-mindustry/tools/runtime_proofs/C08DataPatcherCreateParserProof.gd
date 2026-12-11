extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	# --- DataPatcher.createParser() (N2709, core/src/mindustry/mod/DataPatcher.java)
	var first: Dictionary = state.source_data_patcher_create_parser_state().get("parser")
	proof["data_patcher_create_parser_allow_class_resolution_false"] = first.get("allow_class_resolution") == false
	proof["data_patcher_create_parser_allow_asset_loading_false"] = first.get("allow_asset_loading") == false
	proof["data_patcher_create_parser_allow_patching_false"] = first.get("allow_patching") == false
	proof["data_patcher_create_parser_warn_forwarding_token"] = first.get("warn_context_forwarding") == "current_data_patcher"
	proof["data_patcher_create_parser_descriptor_keys_exact"] = first.keys().size() == 4
	var second: Dictionary = state.source_data_patcher_create_parser_state().get("parser")
	proof["data_patcher_create_parser_fresh_descriptor_each_call"] = not is_same(first, second)
	first["allow_patching"] = true
	proof["data_patcher_create_parser_mutation_does_not_leak"] = state.source_data_patcher_create_parser_state().get("parser").get("allow_patching") == false
	proof["data_patcher_create_parser_all_flags_false_together"] = second.get("allow_class_resolution") == false and second.get("allow_asset_loading") == false and second.get("allow_patching") == false
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherCreateParserProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
