extends Node

const net_state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- ServerGroup.favorite() (N2630):
# ServerGroup.favorite() (core/src/mindustry/net/ServerGroup.java):
#     public boolean favorite(){
#         return Core.settings.getBool(key() + "-favorite", false);
# As hidden(), with the "-favorite" suffix.

	proof["server_group_favorite_stored_true"] = net_state.source_server_group_favorite_state(true, true).get("favorite") == true
	proof["server_group_favorite_stored_false"] = net_state.source_server_group_favorite_state(true, false).get("favorite") == false
	proof["server_group_favorite_absent"] = net_state.source_server_group_favorite_state(false, false).get("favorite") == false
	proof["server_group_favorite_absent_ignores_value"] = net_state.source_server_group_favorite_state(false, true).get("favorite") == false
	var result: Dictionary = net_state.source_server_group_favorite_state(true, true)
	proof["server_group_favorite_returns_bool"] = typeof(result.get("favorite")) == TYPE_BOOL
	proof["server_group_favorite_result_has_key"] = result.has("favorite")
	proof["server_group_favorite_result_size_one"] = result.size() == 1
	proof["server_group_favorite_deterministic"] = net_state.source_server_group_favorite_state(true, true) == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ServerGroupFavoriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
