extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var room: Dictionary = {"id": 1, "x": 490, "y": 500}
	var to: Dictionary = {"id": 2, "x": 510, "y": 500}
	var early: Dictionary = state.source_serpulo_room_connect_state(room, to, [1, 2], false, 1000, 1000, false, Vector2(0, 1))
	proof["connect_early_connected"] = early.get("returned_early") and early.get("ops").is_empty() and early.get("connected_ids") == [1, 2]
	var self_r: Dictionary = state.source_serpulo_room_connect_state(room, room, [], false, 1000, 1000, false, Vector2(0, 1))
	proof["connect_self_adds_first"] = self_r.get("returned_early") and self_r.get("connected_ids") == [1]
	var direct: Dictionary = state.source_serpulo_room_connect_state(room, to, [1], false, 1000, 1000, false, Vector2(0, 1))
	proof["connect_direct_midpoint"] = direct.get("midpoint") == Vector2(500, 510) and direct.get("mx") == 500 and direct.get("my") == 510
	var ind: Dictionary = state.source_serpulo_room_connect_state(room, to, [1], true, 1000, 1000, true, Vector2(0, 1))
	proof["connect_indirect_chance"] = ind.get("midpoint").distance_to(Vector2(500, 480)) < 0.01
	var ind2: Dictionary = state.source_serpulo_room_connect_state(room, to, [1], true, 1000, 1000, false, Vector2(0, 1))
	proof["connect_indirect_no_chance"] = ind2.get("midpoint").distance_to(Vector2(500, 520)) < 0.01
	var clamped: Dictionary = state.source_serpulo_room_connect_state({"id": 1, "x": 0, "y": 0}, {"id": 2, "x": 100, "y": 0}, [1], false, 100, 100, false, Vector2(1, 0))
	proof["connect_limit_clamp"] = clamped.get("mx") == 70 and clamped.get("my") == 29
	proof["connect_ops"] = direct.get("ops") == [["next_float"], ["join", 490, 500, 500, 510], ["join", 500, 510, 510, 500]]
	proof["connect_connected_appended"] = direct.get("connected_ids") == [1, 2] and not direct.get("returned_early")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloRoomConnectProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
