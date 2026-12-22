extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var filters: Array = ["NoiseFilter", "ScatterFilter", "TerrainFilter", "DistortFilter", "RiverNoiseFilter", "OreFilter", "OreMedianFilter", "MedianFilter", "BlendFilter", "MirrorFilter", "ClearFilter", "CoreSpawnFilter", "EnemySpawnFilter", "SpawnPathFilter", "LogicFilter"]
	var r: Dictionary = state.source_json_io_apply_state(true, filters)
	proof["element_types_first"] = r.get("element_types") == [["Rules", "spawns", "SpawnGroup"], ["Rules", "loadout", "ItemStack"]] and r.get("ops")[0] == ["set_element_type", "Rules", "spawns", "SpawnGroup"] and r.get("ops")[1] == ["set_element_type", "Rules", "loadout", "ItemStack"]
	proof["serializers_order"] = r.get("serializers") == ["MusicContainer", "Color", "Sector", "SectorPreset", "Liquid", "Attribute", "Item", "Team", "Block", "Planet", "Weather", "UnitType", "ItemStack", "UnlockableContent", "MapObjectives"]
	proof["class_tags_builtin"] = r.get("class_tags") == [["noise", "NoiseFilter"], ["scatter", "ScatterFilter"], ["terrain", "TerrainFilter"], ["distort", "DistortFilter"], ["riverNoise", "RiverNoiseFilter"], ["ore", "OreFilter"], ["oreMedian", "OreMedianFilter"], ["median", "MedianFilter"], ["blend", "BlendFilter"], ["mirror", "MirrorFilter"], ["clear", "ClearFilter"], ["coreSpawn", "CoreSpawnFilter"], ["enemySpawn", "EnemySpawnFilter"], ["spawnPath", "SpawnPathFilter"], ["logic", "LogicFilter"]]
	var odd: Dictionary = state.source_json_io_apply_state(true, ["FilterFilter", "Filter", "My Filter"])
	proof["camelize_replace_all"] = odd.get("class_tags") == [["", "FilterFilter"], ["", "Filter"], ["my", "My Filter"]]
	var n: Dictionary = state.source_json_io_apply_state(false, filters)
	proof["null_json_throws"] = n.get("error") == "NullPointerException" and n.get("completed") == false and n.get("ops") == [] and n.get("serializers") == []
	var e: Dictionary = state.source_json_io_apply_state(true, [])
	proof["empty_filters"] = e.get("class_tags") == [] and e.get("ops").size() == 17 and e.get("completed") == true
	proof["ops_order"] = r.get("ops").size() == 47 and r.get("ops")[2] == ["set_serializer", "MusicContainer"] and r.get("ops")[16] == ["set_serializer", "MapObjectives"] and r.get("ops")[17] == ["filter_get", "NoiseFilter"] and r.get("ops")[18] == ["add_class_tag", "noise", "NoiseFilter"] and r.get("ops")[46] == ["add_class_tag", "logic", "LogicFilter"]
	proof["completed_true"] = r.get("completed") == true and r.get("error") == "" and odd.get("completed") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
