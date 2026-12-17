extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var path: Array = [[1, 2], [3, 4]]
	var r: Dictionary = state.source_serpulo_room_join_state(1, 2, 30, 40, 120.0, 5, path)
	proof["join_nscl"] = r.get("nscl") == 720.0
	proof["join_stroke"] = r.get("stroke") == 5
	proof["join_random_ops"] = r.get("ops")[0] == ["random", 100.0, 140.0] and r.get("ops")[1] == ["random", 3, 9]
	proof["join_pathfind_op"] = r.get("ops")[2] == ["pathfind", 1, 2, 30, 40, 720.0, "manhattan"]
	proof["join_brush_op"] = r.get("ops")[3] == ["brush", path, 5]
	proof["join_heuristic_solid"] = r.get("heuristic").get("solid_cost") == 50.0 and r.get("heuristic").get("open_cost") == 0.0
	proof["join_heuristic_noise"] = r.get("heuristic").get("octaves") == 2 and absf(r.get("heuristic").get("noise_scl") - 1.0 / 720.0) < 0.0000001 and r.get("heuristic").get("noise_mag") == 500.0
	proof["join_keys"] = r.keys() == ["nscl", "stroke", "heuristic", "ops"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloRoomJoinProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
