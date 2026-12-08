extends Node

const net_state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- ServerGroup.hidden() (N2630):
# ServerGroup.hidden() (core/src/mindustry/net/ServerGroup.java):
#     public boolean hidden(){
#         return Core.settings.getBool(key() + "-hidden", false);
# Settings frame: the frame supplies whether a "<key>-hidden" value is stored and its value; GD only applies the getBool default (false).

	proof["server_group_hidden_stored_true"] = net_state.source_server_group_hidden_state(true, true).get("hidden") == true
	proof["server_group_hidden_stored_false"] = net_state.source_server_group_hidden_state(true, false).get("hidden") == false
	proof["server_group_hidden_absent"] = net_state.source_server_group_hidden_state(false, false).get("hidden") == false
	proof["server_group_hidden_absent_ignores_value"] = net_state.source_server_group_hidden_state(false, true).get("hidden") == false
	var result: Dictionary = net_state.source_server_group_hidden_state(true, true)
	proof["server_group_hidden_returns_bool"] = typeof(result.get("hidden")) == TYPE_BOOL
	proof["server_group_hidden_result_has_key"] = result.has("hidden")
	proof["server_group_hidden_result_size_one"] = result.size() == 1
	proof["server_group_hidden_deterministic"] = net_state.source_server_group_hidden_state(true, true) == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ServerGroupHiddenProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
