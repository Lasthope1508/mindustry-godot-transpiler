extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var player: Dictionary = {"id": 1}
	var unit: Dictionary = {"id": 2}
	var r1: Dictionary = state.source_net_client_set_position_state(false, player, unit, 12.5, -3.25)
	proof["ops_order"] = r1.get("ops").size() == 2 and r1.get("ops")[0][0] == "unit_set" and r1.get("ops")[1][0] == "player_set"
	var r2: Dictionary = state.source_net_client_set_position_state(true, player, unit, 12.5, -3.25)
	proof["dead_empty"] = r2.get("ops").is_empty()
	proof["identity_kept"] = is_same(r1.get("ops")[0][1], unit) and is_same(r1.get("ops")[1][1], player)
	proof["coords_kept"] = r1.get("x") == 12.5 and r1.get("y") == -3.25 and r1.get("ops")[0][2] == 12.5 and r1.get("ops")[1][3] == -3.25
	var r3: Dictionary = state.source_net_client_set_position_state(false, player, unit, -100.0, -200.0)
	proof["negative_coords"] = r3.get("x") == -100.0 and r3.get("y") == -200.0
	var r4: Dictionary = state.source_net_client_set_position_state(false, player, unit, 0.1, 0.2)
	proof["float32_rounding"] = r4.get("x") == PackedFloat32Array([0.1])[0] and r4.get("x") != 0.1
	proof["player_kept"] = is_same(r1.get("player"), player)
	proof["unit_kept"] = is_same(r1.get("unit"), unit)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientSetPositionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
