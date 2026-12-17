extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _args() -> Array:
	return [300, 300, 3, [[100.7, 120.2, 20.9], [200, 180, 15], [150, 90, 12]], 0.5, 2,
		[{"water_tiles": 9, "cx": 10, "cy": 10, "spawn_radius": 8, "enemies": []},
		 {"water_tiles": 4, "cx": 20, "cy": 30, "spawn_radius": 10, "enemies": [[280, 270, 12], [260, 290, 9]]}],
		4, [[0, 1], [2, 3]], 1000, 190, 7, 100, 0.5, 1.0, 1.0, 1.0, true,
		[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 3, 2, false, 5, 3, ["w"]]


func _gen(overrides: Dictionary) -> Dictionary:
	var args := _args()
	for key in overrides:
		args[int(key)] = overrides[key]
	return Callable(state, "source_serpulo_generate_state").callv(args)


func _ready() -> void:
	var proof: Dictionary = {}
	var r := _gen({})
	proof["serpulo_gen_rooms_spawn"] = absf(r.get("radius") - 86.60254) < 0.001 and r.get("roomseq")[0] == [100, 120, 20] and r.get("spawn") == [20, 30, 10] and r.get("spawn_attempts") == 2 and r.get("enemy_spawns_max") == 2 and r.get("roomseq").size() == 6 and r.get("connections_min") == 2 and r.get("connections_max") == 6
	var dry := _gen({10: 189})
	var nan_case := _gen({9: 0, 10: 0})
	proof["serpulo_gen_naval_boundary"] = r.get("naval") and not dry.get("naval") and not nan_case.get("naval") and r.get("ops").has(["connect_liquid", 0]) and not dry.get("ops").has(["connect_liquid", 0])
	var bare := _gen({13: 0.0, 14: 0.64, 15: 0.0, 16: 0.0, 17: false})
	proof["serpulo_gen_ores"] = r.get("ores") == ["ore-copper", "ore-lead", "ore-coal", "ore-titanium", "ore-thorium", "ore-scrap"] and bare.get("ores") == ["ore-copper", "ore-lead"]
	var s218 := _gen({12: 218})
	proof["serpulo_gen_thorium_218"] = not s218.get("ores").has("ore-thorium") and s218.get("thorium_id_checked") and not bare.get("thorium_id_checked")
	proof["serpulo_gen_frequencies"] = r.get("frequencies").size() == 6 and absf(r.get("frequencies")[0] - 0.02) < 0.0001 and absf(r.get("frequencies")[1] - 0.01) < 0.0001 and absf(r.get("frequencies")[5] + 0.03) < 0.0001
	var no_ruin := _gen({19: -2})
	var zero_ruin := _gen({19: 0})
	proof["serpulo_gen_ruins"] = r.get("ruin_placed_effective") == 2 and r.get("ops").has(["ruins", 3, 2]) and no_ruin.get("ruin_placed_effective") == 0 and zero_ruin.get("ruin_placed_effective") == 0 and not no_ruin.get("ops").has(["ruins", -2, 2])
	var attack := _gen({21: true, 22: 0})
	var easy := _gen({4: 0.05})
	proof["serpulo_gen_attack_winwave"] = r.get("win_wave") == 35 and not r.get("attack_mode") and not r.get("ground_spawns_evaluated") and r.get("waves_args")[3] == false and attack.get("attack_mode") and attack.get("win_wave") == 0 and attack.get("ground_spawns_evaluated") and attack.get("waves_args")[3] == true and easy.get("win_wave") == 15
	var slow := _gen({4: 0.2})
	var fast := _gen({4: 1.4})
	proof["serpulo_gen_wave_spacing_ops"] = absf(r.get("wave_spacing") - 7380.0) < 0.01 and absf(slow.get("wave_spacing") - 7800.0) < 0.01 and absf(fast.get("wave_spacing") - 3600.0) < 0.01 and r.get("ops")[0] == ["cells", 4] and r.get("ops").has(["place_launch_loadout", [20, 30, 10]]) and r.get("enemy_core_build_radius") == 600.0 and r.get("env") == 3 and r.get("waves") and r.get("spawns") == ["w"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloGenerateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
