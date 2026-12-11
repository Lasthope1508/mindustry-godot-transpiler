extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.checkStats() (N2686, core/src/mindustry/ctype/UnlockableContent.java:145-150)
	var first: Dictionary = state.source_unlockable_content_check_stats_state(false)
	proof["unlockable_content_check_stats_uninitialized_calls"] = first.get("set_stats_called") == true
	proof["unlockable_content_check_stats_uninitialized_marks"] = first.get("stats_intialized") == true
	var done: Dictionary = state.source_unlockable_content_check_stats_state(true)
	proof["unlockable_content_check_stats_initialized_skips"] = done.get("set_stats_called") == false
	proof["unlockable_content_check_stats_initialized_stays"] = done.get("stats_intialized") == true
	var second: Dictionary = state.source_unlockable_content_check_stats_state(first.get("stats_intialized"))
	proof["unlockable_content_check_stats_second_call_skips"] = second.get("set_stats_called") == false and second.get("stats_intialized") == true
	proof["unlockable_content_check_stats_called_is_bool"] = typeof(first.get("set_stats_called")) == TYPE_BOOL
	proof["unlockable_content_check_stats_intialized_is_bool"] = typeof(first.get("stats_intialized")) == TYPE_BOOL
	proof["unlockable_content_check_stats_envelope_size"] = first.size() == 2 and done.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentCheckStatsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
