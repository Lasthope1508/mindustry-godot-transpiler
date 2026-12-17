extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var room: Dictionary = {"id": 1, "x": 490, "y": 500}
	var to: Dictionary = {"id": 2, "x": 510, "y": 500}
	var self_r: Dictionary = state.source_serpulo_room_connect_liquid_state(room, room, 1000, 1000, Vector2(0, 1))
	proof["connect_liquid_self_early"] = self_r.get("returned_early") and self_r.get("ops").is_empty()
	var r: Dictionary = state.source_serpulo_room_connect_liquid_state(room, to, 1000, 1000, Vector2(0, 1))
	proof["connect_liquid_midpoint"] = r.get("midpoint") == Vector2(500, 510) and r.get("mx") == 500 and r.get("my") == 510
	proof["connect_liquid_ops"] = r.get("ops")[1] == ["join_liquid", 490, 500, 500, 510] and r.get("ops")[2] == ["join_liquid", 500, 510, 510, 500]
	proof["connect_liquid_next_float"] = r.get("ops")[0] == ["next_float"]
	var clamped: Dictionary = state.source_serpulo_room_connect_liquid_state({"id": 1, "x": 0, "y": 0}, {"id": 2, "x": 100, "y": 0}, 100, 100, Vector2(1, 0))
	proof["connect_liquid_limit"] = clamped.get("mx") == 70 and clamped.get("my") == 29
	var trunc: Dictionary = state.source_serpulo_room_connect_liquid_state(room, {"id": 2, "x": 511, "y": 500}, 1000, 1000, Vector2(0, 1))
	proof["connect_liquid_truncate"] = trunc.get("mx") == 500 and trunc.get("my") == 510
	var west: Dictionary = state.source_serpulo_room_connect_liquid_state(room, to, 1000, 1000, Vector2(-1, 0))
	proof["connect_liquid_random_direction"] = west.get("midpoint") == Vector2(490, 500)
	proof["connect_liquid_keys"] = r.keys() == ["midpoint", "mx", "my", "ops", "returned_early"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloRoomConnectLiquidProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
