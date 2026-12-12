extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ServerGroup.setFavorite(boolean) (N2736, core/src/mindustry/net/ServerGroup.java)
	var r: Dictionary = state.source_server_group_set_favorite_state("hub", "1.2.3.4", 2, true)
	proof["server_group_set_favorite_named"] = r.get("settings_ops") == [{"op": "put", "key": "server-hub-favorite", "value": true}]
	proof["server_group_set_favorite_address"] = state.source_server_group_set_favorite_state("", "1.2.3.4", 2, true).get("settings_ops")[0].get("key") == "server-1.2.3.4-favorite"
	proof["server_group_set_favorite_empty"] = state.source_server_group_set_favorite_state("", "", 0, true).get("settings_ops")[0].get("key") == "server--favorite"
	proof["server_group_set_favorite_false"] = state.source_server_group_set_favorite_state("hub", "", 0, false).get("settings_ops")[0].get("value") == false
	proof["server_group_set_favorite_op_shape"] = r.get("settings_ops")[0].keys() == ["op", "key", "value"]
	proof["server_group_set_favorite_key_sibling"] = state.source_server_group_key_state("hub", "1.2.3.4", 2).get("key") + "-favorite" == r.get("settings_ops")[0].get("key")
	proof["server_group_set_favorite_suffix"] = r.get("settings_ops")[0].get("key").ends_with("-favorite")
	proof["server_group_set_favorite_single_op"] = r.get("settings_ops").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ServerGroupSetFavoriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
