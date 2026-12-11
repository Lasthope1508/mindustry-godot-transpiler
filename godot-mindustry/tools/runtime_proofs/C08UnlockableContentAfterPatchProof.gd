extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.afterPatch() (N2687, core/src/mindustry/ctype/UnlockableContent.java)
	var reset: Dictionary = state.source_unlockable_content_after_patch_state(true)
	proof["unlockable_content_after_patch_flag_reset"] = reset.get("stats_intialized") == false
	proof["unlockable_content_after_patch_stats_empty"] = reset.get("stats") == []
	var already: Dictionary = state.source_unlockable_content_after_patch_state(false)
	proof["unlockable_content_after_patch_false_stays_false"] = already.get("stats_intialized") == false and already.get("stats") == []
	proof["unlockable_content_after_patch_stats_fresh_each_call"] = not is_same(reset.get("stats"), already.get("stats"))
	proof["unlockable_content_after_patch_result_keys"] = reset.has("stats_intialized") and reset.has("stats") and reset.size() == 2
	proof["unlockable_content_after_patch_flag_bool_type"] = typeof(reset.get("stats_intialized")) == TYPE_BOOL
	proof["unlockable_content_after_patch_stats_array_type"] = typeof(reset.get("stats")) == TYPE_ARRAY
	proof["unlockable_content_after_patch_deterministic"] = state.source_unlockable_content_after_patch_state(true).get("stats") == []

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentAfterPatchProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
