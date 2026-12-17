extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _args() -> Array:
	return [260, 260, 0.8,
		[{"floor": "regolith", "noise": 0.64, "ore": "ore-beryllium"},
		 {"floor": "beryllic-stone", "noise": 0.6, "ore": "ore-x"},
		 {"floor": "red-ice", "noise": 0.99, "ore": "ore-y"},
		 {"floor": "yellow-stone", "noise": 0.63, "ore": "ore-z"}],
		[{"floor": "regolith", "block": "air", "noise": 0.6},
		 {"floor": "regolith", "block": "air", "noise": 0.59},
		 {"floor": "yellow-stone", "block": "air", "noise": 0.99}],
		0.0,
		[{"floor": "beryllic-stone", "near_wall": false, "band_noise": 0.55, "liq_noise": 0.65},
		 {"floor": "beryllic-stone", "near_wall": true, "band_noise": 0.5, "liq_noise": 0.99},
		 {"floor": "regolith", "near_wall": false, "band_noise": 0.5, "liq_noise": 0.99},
		 {"floor": "beryllic-stone", "near_wall": false, "band_noise": 0.59, "liq_noise": 0.64}],
		[{"floor": "rhyolite", "block": "rhyolite-wall", "rough_noise": 0.4, "slag_noise": 0.0, "dist_to_spawn": 99.0, "block_static": true, "darkness_max": 0.0, "floor_wall": "rhyolite-wall", "yellow_noise": 0.0, "red_noise": 0.0},
		 {"floor": "slag", "block": "air", "rough_noise": 0.9, "slag_noise": 15.0, "dist_to_spawn": 44.0, "block_static": false, "darkness_max": 0.0, "floor_wall": "air", "yellow_noise": 0.5, "red_noise": 0.0},
		 {"floor": "arkycite-floor", "block": "some-wall", "rough_noise": 0.9, "slag_noise": 0.0, "dist_to_spawn": 99.0, "block_static": true, "darkness_max": 0.0, "floor_wall": "arkyic-wall", "yellow_noise": 0.0, "red_noise": 0.0},
		 {"floor": "regolith", "block": "air", "rough_noise": 0.9, "slag_noise": 0.0, "dist_to_spawn": 99.0, "block_static": false, "darkness_max": 0.5, "floor_wall": "air", "yellow_noise": 0.0, "red_noise": 0.0},
		 {"floor": "red-stone", "block": "red-stone-wall", "rough_noise": 0.9, "slag_noise": 0.0, "dist_to_spawn": 99.0, "block_static": true, "darkness_max": 0.0, "floor_wall": "red-stone-wall", "yellow_noise": 0.0, "red_noise": 0.64}],
		[{"floor": "carbon-stone", "block": "carbon-wall", "ore": "air", "near_air": true, "near_wall": true, "graphitic_noise": 0.53, "beryllium_noise": 0.99, "tungsten_noise": 0.0, "crystal_thorium_noise": 0.9, "crystal_floor_noise": 0.9, "cluster_chance": true, "near_cluster": false, "near_vibrant": false, "orbs_chance": true, "near_orbs": false, "blocks_chance": true, "near_blocks": false},
		 {"floor": "regolith", "block": "regolith-wall", "ore": "air", "near_air": true, "near_wall": true, "graphitic_noise": 0.0, "beryllium_noise": 0.67, "tungsten_noise": 0.0, "crystal_thorium_noise": 0.9, "crystal_floor_noise": 0.9, "cluster_chance": false, "near_cluster": false, "near_vibrant": false, "orbs_chance": false, "near_orbs": false, "blocks_chance": false, "near_blocks": false},
		 {"floor": "crystalline-stone", "block": "air", "ore": "air", "near_air": false, "near_wall": false, "graphitic_noise": 0.0, "beryllium_noise": 0.0, "tungsten_noise": 0.8, "crystal_thorium_noise": 0.2, "crystal_floor_noise": 0.4, "cluster_chance": true, "near_cluster": false, "near_vibrant": false, "orbs_chance": false, "near_orbs": false, "blocks_chance": false, "near_blocks": false},
		 {"floor": "crystal-floor", "block": "air", "ore": "ore-x", "near_air": false, "near_wall": true, "graphitic_noise": 0.0, "beryllium_noise": 0.0, "tungsten_noise": 0.0, "crystal_thorium_noise": 0.9, "crystal_floor_noise": 0.9, "cluster_chance": true, "near_cluster": false, "near_vibrant": false, "orbs_chance": false, "near_orbs": false, "blocks_chance": false, "near_blocks": false},
		 {"floor": "arkyic-stone", "block": "arkyic-wall", "ore": "ore-x", "near_air": true, "near_wall": true, "graphitic_noise": 0.0, "beryllium_noise": 0.0, "tungsten_noise": 0.0, "crystal_thorium_noise": 0.9, "crystal_floor_noise": 0.9, "cluster_chance": false, "near_cluster": false, "near_vibrant": false, "orbs_chance": true, "near_orbs": false, "blocks_chance": false, "near_blocks": false},
		 {"floor": "regolith", "block": "regolith-wall", "ore": "ore-x", "near_air": true, "near_wall": true, "graphitic_noise": 0.0, "beryllium_noise": 0.0, "tungsten_noise": 0.0, "crystal_thorium_noise": 0.9, "crystal_floor_noise": 0.9, "cluster_chance": false, "near_cluster": false, "near_vibrant": false, "orbs_chance": false, "near_orbs": false, "blocks_chance": true, "near_blocks": false}],
		[{"floor": "rhyolite", "chance": true, "neighbors_ok": true},
		 {"floor": "rough-rhyolite", "chance": true, "neighbors_ok": false},
		 {"floor": "regolith", "chance": true, "neighbors_ok": true},
		 {"floor": "rhyolite", "chance": false, "neighbors_ok": true}],
		6,
		[[{"floor": "red-stone", "chance": true, "within_spawn": false, "neighbors_ok": true, "crad": 10, "cx": 3, "cy": 4, "circle_noise": 0.0, "dest_floor": "regolith", "dest_block": "air", "dest_steam": 0.0, "dest_static": true, "dest_wall": "dense-red-stone-wall", "chance_second": false},
		  {"floor": "crystalline-stone", "chance": true, "within_spawn": false, "neighbors_ok": true, "crad": 6, "cx": 0, "cy": 0, "circle_noise": 0.0, "dest_floor": "regolith", "dest_block": "air", "dest_steam": 0.0, "dest_static": false, "dest_wall": "air", "chance_second": false},
		  {"floor": "beryllic-stone", "chance": true, "within_spawn": false, "neighbors_ok": true, "crad": 6, "cx": 10, "cy": 0, "circle_noise": 0.0, "dest_floor": "regolith", "dest_block": "air", "dest_steam": 0.0, "dest_static": false, "dest_wall": "air", "chance_second": true}],
		 [{"floor": "yellow-stone", "chance": true, "within_spawn": false, "neighbors_ok": true, "crad": 6, "cx": 0, "cy": 0, "circle_noise": 0.0, "dest_floor": "slag", "dest_block": "air", "dest_steam": 0.0, "dest_static": false, "dest_wall": "air", "chance_second": true},
		  {"floor": "carbon-stone", "chance": true, "within_spawn": true, "neighbors_ok": true, "crad": 6, "cx": 0, "cy": 0, "circle_noise": 0.0, "dest_floor": "regolith", "dest_block": "air", "dest_steam": 0.0, "dest_static": false, "dest_wall": "air", "chance_second": false}]],
		5]


func _gen(overrides: Dictionary) -> Dictionary:
	var args := _args()
	for key in overrides:
		args[int(key)] = overrides[key]
	return Callable(state, "source_erekir_generate_state").callv(args)


func _ready() -> void:
	var proof: Dictionary = {}
	var r := _gen({})
	var cold := _gen({2: 0.7})
	proof["erekir_gen_temp_hot"] = r.get("hot_pass") and r.get("hot_results")[0].get("floor") == "slag" and r.get("hot_results")[0].get("ore") == "air" and r.get("hot_results")[1].get("floor") == "yellow-stone" and r.get("hot_results")[2].get("floor") == "red-ice" and not r.get("hot_results")[2].get("noise_evaluated") and r.get("hot_results")[3].get("floor") == "yellow-stone" and not cold.get("hot_pass") and cold.get("hot_results").is_empty() and r.get("regolith_results")[0].get("block") == "regolith-wall" and r.get("regolith_results")[1].get("block") == "air" and not r.get("regolith_results")[2].get("noise_evaluated")
	var north := _gen({5: 90.0})
	proof["erekir_gen_spawn_trns"] = absf(r.get("length") - 100.0) < 0.001 and r.get("spawn") == [230, 130] and r.get("end") == [30, 130] and absf(r.get("maxd") - 183.84776) < 0.001 and north.get("spawn") == [130, 230] and north.get("end") == [130, 30]
	proof["erekir_gen_ark_liq"] = r.get("ark_results")[0].get("floor") == "arkycite-floor" and r.get("ark_results")[1].get("floor") == "arkyic-stone" and not r.get("ark_results")[1].get("liq_evaluated") and not r.get("ark_results")[2].get("band_evaluated") and r.get("ark_results")[3].get("floor") == "beryllic-stone"
	proof["erekir_gen_detail"] = r.get("detail_results")[0].get("floor") == "rough-rhyolite" and r.get("detail_results")[1].get("floor") == "yellow-stone" and r.get("detail_results")[2].get("block") == "arkyic-wall" and r.get("detail_results")[3].get("block") == "yellow-stone-wall" and r.get("detail_results")[4].get("floor") == "dense-red-stone"
	proof["erekir_gen_ores"] = r.get("ore_results")[0].get("block") == "graphitic-wall" and r.get("ore_results")[1].get("ore") == "wall-ore-beryllium" and r.get("ore_results")[2].get("floor") == "crystal-floor" and r.get("ore_results")[2].get("ore") == "ore-crystal-thorium" and r.get("ore_results")[3].get("block") == "vibrant-crystal-cluster" and r.get("ore_results")[4].get("block") == "crystal-orbs" and r.get("ore_results")[5].get("block") == "crystal-blocks" and not r.get("ore_results")[0].get("cluster_chance_checked")
	var enough := _gen({10: 2})
	proof["erekir_gen_vents"] = r.get("vent_count") == 4 and r.get("iterations") == 2 and enough.get("vent_count") == 3 and enough.get("iterations") == 1
	proof["erekir_gen_retry_materials"] = r.get("retry_results")[0].get("vent") == "red-stone-vent" and r.get("retry_results")[0].get("x_dir") == -1 and r.get("retry_results")[0].get("dest_floor") == "dense-red-stone" and r.get("retry_results")[0].get("dest_block") == "dense-red-stone-wall" and not r.get("retry_results")[1].get("placed") and r.get("retry_results")[2].get("vent") == "arkyic-vent" and not r.get("retry_results")[2].get("circle_included") and r.get("retry_results")[3].get("vent") == "yellow-stone-vent" and r.get("retry_results")[3].get("dest_floor") == "slag" and not r.get("retry_results")[4].get("placed")
	proof["erekir_gen_rules_ops"] = r.get("env") == 5 and r.get("place_range_check") and not r.get("waves") and not r.get("hide_spawns") and r.get("ops")[0] == ["hot_pass"] and r.get("ops").has(["median", 3, 0.6, "slag"]) and r.get("ops").has(["spawn_overlay", [30, 130]]) and r.get("ops").has(["place_launch_loadout", [230, 130]])
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ErekirGenerateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
