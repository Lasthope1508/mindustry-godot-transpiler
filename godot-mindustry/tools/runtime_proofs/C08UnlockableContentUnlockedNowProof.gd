extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.unlockedNow() (N2678):
	# core/src/mindustry/ctype/UnlockableContent.java:273-275
	# Frame inputs are precomputed bools (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_unlockable_content_unlocked_now_state(false, false, true, false, true)
	proof["now_campaign_unlocked_true"] = state.source_unlockable_content_unlocked_now_state(false, false, true, false, true).get("unlocked_now") == true
	proof["now_campaign_locked_false"] = state.source_unlockable_content_unlocked_now_state(false, false, false, false, true).get("unlocked_now") == false
	proof["now_custom_game_locked_true"] = state.source_unlockable_content_unlocked_now_state(false, false, false, false, false).get("unlocked_now") == true
	proof["now_custom_client_researched_true"] = state.source_unlockable_content_unlocked_now_state(true, true, false, false, false).get("unlocked_now") == true
	proof["now_campaign_client_researched_true"] = state.source_unlockable_content_unlocked_now_state(true, true, false, false, true).get("unlocked_now") == true
	proof["now_campaign_client_none_false"] = state.source_unlockable_content_unlocked_now_state(true, false, false, false, true).get("unlocked_now") == false
	proof["now_returns_bool"] = typeof(result.get("unlocked_now")) == TYPE_BOOL
	proof["now_returns_one_key_envelope"] = result.size() == 1 and result.has("unlocked_now")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentUnlockedNowProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
