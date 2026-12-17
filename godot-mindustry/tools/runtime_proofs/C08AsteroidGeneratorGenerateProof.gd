extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_asteroid_generator_generate_state(9, 101, 99, 20, 30, 40, [[10, 10, 20], [80, 80, 30]], [[5, 5, 3]], 0, "asteroid-planet", ["wave"], 2.0, 1.0, 1.0, 1.0, 1.0)
	proof["asteroid_gen_seed_center"] = r.get("seed") == 9 and r.get("sx") == 50 and r.get("sy") == 49
	proof["asteroid_gen_spawn_side0"] = r.get("spawn_x") == 99 and r.get("spawn_y") == 98
	var s1: Dictionary = state.source_asteroid_generator_generate_state(9, 101, 99, 20, 30, 40, [], [], 1, "p", [], 1.0, 1.0, 1.0, 1.0, 1.0)
	var s3: Dictionary = state.source_asteroid_generator_generate_state(9, 101, 99, 20, 30, 40, [], [], 3, "p", [], 1.0, 1.0, 1.0, 1.0, 1.0)
	proof["asteroid_gen_spawn_sides"] = s1.get("spawn_x") == 1 and s1.get("spawn_y") == 98 and s3.get("spawn_x") == 99 and s3.get("spawn_y") == 0
	proof["asteroid_gen_ops_order"] = r.get("ops")[0] == ["set_floor_all", "empty"] and r.get("ops")[1] == ["asteroid", 50, 49, 40] and r.get("ops")[2] == ["random", 20, 30] and r.get("ops")[3] == ["asteroid", 10, 10, 20] and r.get("ops").has(["place_launch_loadout", 50, 49])
	proof["asteroid_gen_ore_scales"] = r.get("ops").has(["ore_around", "ore-lead", "stone-wall", 3, 70.0, 1.2]) and r.get("ops").has(["ore", "ore-copper", "ferric-stone", 5.0, 0.8])
	proof["asteroid_gen_rules"] = r.get("drag_multiplier") == 0.7 and not r.get("border_darkness") and r.get("waves") and not r.get("hide_spawns") and r.get("spawns") == ["wave"]
	proof["asteroid_gen_background"] = r.get("planet_background").get("planet") == "asteroid-planet" and r.get("planet_background").get("zoom") == 1.0 and r.get("planet_background").get("cam_pos") == Vector3(1.2388899, 1.6047299, 2.4758825)
	proof["asteroid_gen_keys"] = r.keys() == ["seed", "sx", "sy", "spawn_x", "spawn_y", "planet_background", "drag_multiplier", "border_darkness", "waves", "hide_spawns", "spawns", "ops"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AsteroidGeneratorGenerateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
