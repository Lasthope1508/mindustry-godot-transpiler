extends Node

const state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var current: Dictionary = {"values": [1, 2, 3]}
	var r: Dictionary = state.source_universe_clear_loadout_info_state({"name": "x"}, current)
	proof["clear_loadout_null"] = r.get("last_loadout") == null
	proof["clear_launch_resources_empty"] = r.get("last_launch_resources") == {"values": []}
	proof["clear_settings_removed_order"] = r.get("settings_removed") == ["launch-resources-seq", "lastloadout-core-shard", "lastloadout-core-nucleus", "lastloadout-core-foundation"]
	var already: Dictionary = state.source_universe_clear_loadout_info_state(null, null)
	proof["clear_already_null"] = already.get("last_loadout") == null and already.get("last_launch_resources") == {"values": []}
	proof["clear_input_untouched"] = current == {"values": [1, 2, 3]}
	proof["clear_removed_count"] = r.get("settings_removed").size() == 4
	proof["clear_keys_exact"] = r.get("settings_removed")[0] == "launch-resources-seq" and r.get("settings_removed")[3] == "lastloadout-core-foundation"
	proof["clear_result_size"] = r.size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseClearLoadoutInfoProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
