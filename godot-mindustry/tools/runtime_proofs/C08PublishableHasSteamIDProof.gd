extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var both: Dictionary = state.source_publishable_has_steam_id_state("12345", true)
	var no_steam: Dictionary = state.source_publishable_has_steam_id_state("12345", false)
	var null_id: Dictionary = state.source_publishable_has_steam_id_state(null, true)
	var empty_id: Dictionary = state.source_publishable_has_steam_id_state("", true)
	proof["phs_id_and_steam_true"] = both.get("has_steam_id") == true
	proof["phs_id_no_steam_false"] = no_steam.get("has_steam_id") == false
	proof["phs_null_id_false"] = null_id.get("has_steam_id") == false
	proof["phs_null_id_steam_unchecked"] = null_id.get("steam_checked") == false
	proof["phs_id_steam_checked"] = both.get("steam_checked") == true and no_steam.get("steam_checked") == true
	proof["phs_empty_string_id_counts"] = empty_id.get("has_steam_id") == true
	proof["phs_no_error_key"] = not both.has("error")
	proof["phs_result_is_dictionary"] = both is Dictionary
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PublishableHasSteamIDProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
