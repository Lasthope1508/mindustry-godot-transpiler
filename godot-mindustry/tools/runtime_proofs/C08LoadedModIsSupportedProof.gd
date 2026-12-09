extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LoadedMod.isSupported() (N2615):
	# Mods.java:1323-1329: headless -> true;
	# outdated or blacklisted -> false; otherwise
	# Version.isAtLeast(meta.minGameVersion), here
	# the ported N2552/N2548 callee fed with the
	# (build, revision) pair parsed from the game
	# version String per Version.init.
	var headless_result: Dictionary = state.source_loaded_mod_is_supported_state(true, true, true, "999", "1")
	proof["is_supported_headless_overrides_all"] = headless_result.get("is_supported") == true
	var outdated_result: Dictionary = state.source_loaded_mod_is_supported_state(false, true, false, "1", "999")
	proof["is_supported_outdated_blocks"] = outdated_result.get("is_supported") == false
	var blacklisted_result: Dictionary = state.source_loaded_mod_is_supported_state(false, false, true, "1", "999")
	proof["is_supported_blacklisted_blocks"] = blacklisted_result.get("is_supported") == false
	var equal_result: Dictionary = state.source_loaded_mod_is_supported_state(false, false, false, "140", "140")
	proof["is_supported_equal_versions_pass"] = equal_result.get("is_supported") == true
	var older_result: Dictionary = state.source_loaded_mod_is_supported_state(false, false, false, "140", "139.9")
	proof["is_supported_older_game_fails"] = older_result.get("is_supported") == false
	var revision_low: Dictionary = state.source_loaded_mod_is_supported_state(false, false, false, "140.2", "140.1")
	var revision_high: Dictionary = state.source_loaded_mod_is_supported_state(false, false, false, "140.1", "140.2")
	proof["is_supported_dotted_revision_decides"] = revision_low.get("is_supported") == false and revision_high.get("is_supported") == true
	var null_min_result: Dictionary = state.source_loaded_mod_is_supported_state(false, false, false, null, "100")
	proof["is_supported_null_min_passes"] = null_min_result.get("is_supported") == true
	proof["is_supported_result_is_bool_envelope"] = typeof(equal_result.get("is_supported")) == TYPE_BOOL and equal_result.size() == 1 and equal_result.has("is_supported")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModIsSupportedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
