extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.clearUnlock() (N2747, core/src/mindustry/ctype/UnlockableContent.java)
	var fired: Dictionary = state.source_unlockable_content_clear_unlock_state("sand", true)
	proof["clear_fires_put_false"] = fired.get("settings_ops").size() == 1 and fired.get("settings_ops")[0].get("value") == false
	proof["clear_sets_field_false"] = fired.get("unlocked") == false
	var locked: Dictionary = state.source_unlockable_content_clear_unlock_state("sand", false)
	proof["clear_locked_noop"] = locked.get("settings_ops").is_empty() and locked.get("unlocked") == false
	proof["clear_key_shape"] = fired.get("settings_ops")[0].get("key") == "sand-unlocked"
	proof["clear_no_event_keys"] = not fired.has("unlock_event_fired") and not fired.has("on_unlock_called")
	proof["clear_empty_name"] = state.source_unlockable_content_clear_unlock_state("", true).get("settings_ops")[0].get("key") == "-unlocked"
	proof["clear_op_shape"] = fired.get("settings_ops")[0].keys() == ["op", "key", "value"]
	proof["clear_result_keys"] = fired.keys() == ["unlocked", "settings_ops"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentClearUnlockProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
