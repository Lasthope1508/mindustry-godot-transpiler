extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LoadedMod.isOutdated() (N2615):
	# Mods.java:1338-1339: the min major below the
	# threshold (154 for java mods, 136 otherwise
	# -- Vars.java:55/53) and not legacyCompatible.
	var java_below: Dictionary = state.source_loaded_mod_is_outdated_state(140, true, false)
	proof["outdated_java_below_threshold"] = java_below.get("is_outdated") == true
	var java_at: Dictionary = state.source_loaded_mod_is_outdated_state(154, true, false)
	proof["outdated_java_at_threshold"] = java_at.get("is_outdated") == false
	var nonjava_below: Dictionary = state.source_loaded_mod_is_outdated_state(135, false, false)
	proof["outdated_nonjava_below_threshold"] = nonjava_below.get("is_outdated") == true
	var nonjava_at: Dictionary = state.source_loaded_mod_is_outdated_state(136, false, false)
	proof["outdated_nonjava_at_threshold"] = nonjava_at.get("is_outdated") == false
	var between_java: Dictionary = state.source_loaded_mod_is_outdated_state(140, true, false)
	var between_nonjava: Dictionary = state.source_loaded_mod_is_outdated_state(140, false, false)
	proof["outdated_thresholds_differ_by_java"] = between_java.get("is_outdated") == true and between_nonjava.get("is_outdated") == false
	var legacy_plain: Dictionary = state.source_loaded_mod_is_outdated_state(100, false, true)
	var legacy_java: Dictionary = state.source_loaded_mod_is_outdated_state(100, true, true)
	proof["outdated_legacy_compatible_overrides"] = legacy_plain.get("is_outdated") == false and legacy_java.get("is_outdated") == false
	proof["outdated_threshold_constants_match_vars"] = state.MIN_MOD_GAME_VERSION == 136 and state.MIN_JAVA_MOD_GAME_VERSION == 154
	proof["outdated_result_is_bool_envelope"] = typeof(java_below.get("is_outdated")) == TYPE_BOOL and java_below.size() == 1 and java_below.has("is_outdated")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModIsOutdatedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
