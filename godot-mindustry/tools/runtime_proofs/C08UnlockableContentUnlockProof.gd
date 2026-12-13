extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.unlock() (N2747, core/src/mindustry/ctype/UnlockableContent.java)
	var fired: Dictionary = state.source_unlockable_content_unlock_state("copper", false, false)
	proof["unlock_fires_ops"] = fired.get("settings_ops").size() == 1 and fired.get("settings_ops")[0].get("value") == true
	proof["unlock_sets_field"] = fired.get("unlocked") == true
	var already: Dictionary = state.source_unlockable_content_unlock_state("copper", true, false)
	proof["unlock_already_noop"] = already.get("settings_ops").is_empty() and already.get("unlocked") == true and not already.get("unlock_event_fired")
	var always: Dictionary = state.source_unlockable_content_unlock_state("copper", false, true)
	proof["unlock_always_noop"] = always.get("settings_ops").is_empty() and always.get("unlocked") == false and not always.get("on_unlock_called")
	proof["unlock_key_shape"] = fired.get("settings_ops")[0].get("key") == "copper-unlocked"
	proof["unlock_order_flags"] = fired.get("on_unlock_called") == true and fired.get("unlock_event_fired") == true
	proof["unlock_empty_name"] = state.source_unlockable_content_unlock_state("", false, false).get("settings_ops")[0].get("key") == "-unlocked"
	proof["unlock_op_shape"] = fired.get("settings_ops")[0].keys() == ["op", "key", "value"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentUnlockProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
