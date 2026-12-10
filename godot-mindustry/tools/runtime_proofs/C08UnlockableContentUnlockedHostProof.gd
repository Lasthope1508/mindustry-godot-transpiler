extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.unlockedHost() (N2678):
	# core/src/mindustry/ctype/UnlockableContent.java:266-270
	# Frame inputs are precomputed bools (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_unlockable_content_unlocked_host_state(false, false, true, false)
	proof["host_client_researched_true"] = state.source_unlockable_content_unlocked_host_state(true, true, false, false).get("unlocked_host") == true
	proof["host_client_unlocked_field_ignored"] = state.source_unlockable_content_unlocked_host_state(true, false, true, false).get("unlocked_host") == false
	proof["host_client_none_false"] = state.source_unlockable_content_unlocked_host_state(true, false, false, false).get("unlocked_host") == false
	proof["host_local_unlocked_true"] = state.source_unlockable_content_unlocked_host_state(false, false, true, false).get("unlocked_host") == true
	proof["host_local_always_true"] = state.source_unlockable_content_unlocked_host_state(false, false, false, true).get("unlocked_host") == true
	proof["host_local_researched_ignored"] = state.source_unlockable_content_unlocked_host_state(false, true, false, false).get("unlocked_host") == false
	proof["host_returns_bool"] = typeof(result.get("unlocked_host")) == TYPE_BOOL
	proof["host_returns_one_key_envelope"] = result.size() == 1 and result.has("unlocked_host")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentUnlockedHostProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
