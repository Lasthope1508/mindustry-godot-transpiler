extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapIO.colorFor(Block, Block, Block, Team) (N2655):
	# MapIO.java:208-213:
	# public static int colorFor(Block wall, Block floor, Block overlay, Team team){
	# if(wall.synthetic()){
	# return team.color.rgba();
	# }
	# return (((Floor)overlay).wallOre ? overlay.mapColor : wall.solid ? wall.mapColor : !overlay.useColor ? floor.mapColor : overlay.mapColor).rgba();
	# }
	# Frame: every block property the ternary chain
	# reads is precomputed as rgba ints and flags;
	# GD only applies the Java ternary chain
	# (right-associative) to those values. Distinct
	# small ints pin each branch: team 111, overlay
	# 222, wall 333, floor 444.

	var result: Dictionary = state.source_map_io_color_for_state(false, 111, false, 222, false, 333, true, 444)
	proof["color_synthetic_uses_team"] = state.source_map_io_color_for_state(true, 111, false, 222, false, 333, true, 444).get("color") == 111
	proof["color_wall_ore_uses_overlay"] = state.source_map_io_color_for_state(false, 111, true, 222, false, 333, true, 444).get("color") == 222
	proof["color_solid_wall_uses_wall"] = state.source_map_io_color_for_state(false, 111, false, 222, true, 333, true, 444).get("color") == 333
	proof["color_no_use_color_uses_floor"] = state.source_map_io_color_for_state(false, 111, false, 222, false, 333, false, 444).get("color") == 444
	proof["color_use_color_uses_overlay"] = result.get("color") == 222
	proof["color_returns_one_key_envelope"] = result.size() == 1 and result.has("color")
	var again: Dictionary = state.source_map_io_color_for_state(false, 111, false, 222, false, 333, true, 444)
	proof["color_deterministic"] = again == result
	var third: Dictionary = state.source_map_io_color_for_state(false, 111, false, 222, false, 333, true, 444)
	proof["color_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapIOColorForProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
