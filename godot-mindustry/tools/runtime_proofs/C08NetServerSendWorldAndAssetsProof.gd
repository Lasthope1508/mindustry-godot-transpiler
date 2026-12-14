extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var player := {"token": "p"}
	var ext: Dictionary = state.source_net_server_send_world_and_assets_state(player, true)
	proof["external_branch"] = ext.get("branch") == "send_asset_requirements"
	proof["external_flags"] = ext.get("determining_assets") == true and ext.get("receiving_assets") == false and ext.get("has_connected") == false
	proof["external_ops"] = ext.get("ops") == [["send_asset_requirements", player]]
	var world: Dictionary = state.source_net_server_send_world_and_assets_state(player, false)
	proof["world_branch"] = world.get("branch") == "send_world_data"
	proof["world_flags_untouched"] = world.get("determining_assets") == null and world.get("receiving_assets") == null and world.get("has_connected") == null
	proof["world_ops"] = world.get("ops") == [["send_world_data", player]]
	proof["player_identity"] = is_same(ext.get("player"), player) and is_same(world.get("player"), player)
	proof["branch_exclusive"] = ext.get("ops").size() == 1 and world.get("ops").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerSendWorldAndAssetsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
