extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.quietUnlock() (N2747, core/src/mindustry/ctype/UnlockableContent.java)
	var fired: Dictionary = state.source_unlockable_content_quiet_unlock_state("lead", false, false)
	proof["quiet_fires_put"] = fired.get("settings_ops").size() == 1 and fired.get("settings_ops")[0].get("value") == true
	proof["quiet_sets_field"] = fired.get("unlocked") == true
	var already: Dictionary = state.source_unlockable_content_quiet_unlock_state("lead", true, true)
	proof["quiet_already_noop"] = already.get("settings_ops").is_empty() and already.get("unlocked") == true
	var always: Dictionary = state.source_unlockable_content_quiet_unlock_state("lead", false, true)
	proof["quiet_always_field_stays"] = always.get("settings_ops").is_empty() and always.get("unlocked") == false
	proof["quiet_key_shape"] = fired.get("settings_ops")[0].get("key") == "lead-unlocked"
	proof["quiet_no_event_keys"] = not fired.has("unlock_event_fired") and not fired.has("on_unlock_called")
	proof["quiet_empty_name"] = state.source_unlockable_content_quiet_unlock_state("", false, false).get("settings_ops")[0].get("key") == "-unlocked"
	proof["quiet_op_shape"] = fired.get("settings_ops")[0].keys() == ["op", "key", "value"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentQuietUnlockProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
