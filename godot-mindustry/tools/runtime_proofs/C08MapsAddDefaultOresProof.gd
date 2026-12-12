extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Maps.addDefaultOres(Seq<GenerateFilter>) (N2719): core/src/mindustry/maps/Maps.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var blocks: Array = [
		{"name": "ore-copper", "is_overlay": true, "ore_default": true, "ore_threshold": 0.81, "ore_scale": 23.0},
		{"name": "stone", "is_overlay": false, "ore_default": true, "ore_threshold": 0.5, "ore_scale": 10.0},
		{"name": "ore-secret", "is_overlay": true, "ore_default": false, "ore_threshold": 0.5, "ore_scale": 10.0},
		{"name": "ore-lead", "is_overlay": true, "ore_default": true, "ore_threshold": 0.75, "ore_scale": 12.5},
	]
	var existing: Array = [{"type": "ClearFilter"}]
	var result: Array = state.source_maps_add_default_ores_state(blocks, existing).get("filters")
	proof["overlay_default_added"] = result.size() == 3 and result[1].get("type") == "OreFilter" and result[1].get("ore") == "ore-copper"
	var ores: Array = []
	for entry in result:
		ores.append(entry.get("ore"))
	proof["non_overlay_skipped"] = not ores.has("stone")
	proof["overlay_non_default_skipped"] = not ores.has("ore-secret")
	proof["order_preserved"] = result[1].get("ore") == "ore-copper" and result[2].get("ore") == "ore-lead"
	proof["existing_filters_kept_first"] = result[0].get("type") == "ClearFilter"
	proof["ore_filter_defaults"] = result[1].get("octaves") == 2.0 and result[1].get("falloff") == PackedFloat32Array([0.3])[0] and result[1].get("tilt") == 0.0 and result[1].get("target") == "air"
	proof["threshold_scale_from_block"] = result[1].get("threshold") == PackedFloat32Array([0.81])[0] and result[1].get("scl") == 23.0 and result[2].get("threshold") == 0.75 and result[2].get("scl") == 12.5
	proof["input_not_mutated"] = existing.size() == 1 and blocks.size() == 4

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsAddDefaultOresProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
