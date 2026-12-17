extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var base := Vector3(0.9341721, 0.0, 0.3568221)
	var crux := Color(1.0, 0.5, 0.25, 0.8)
	var sharded := Color(0.0, 1.0, 0.0, 1.0)
	var enemy: Array = [{"has_enemy_base": true, "is_captured": false, "has_base": false, "tile_v": base, "preset_present": true, "difficulty": 10.0, "light_coverage": 0.0}]
	var r: Dictionary = state.source_serpulo_get_emissive_color_state(base, 7, enemy, crux, sharded, Color(0.1, 0.2, 0.3, 0.4), 0.0, 99.0, 99.0, 0.0, 0.0)
	proof["emissive_crux_near"] = r.get("branch") == "crux" and r.get("near_base") and r.get("out_color") == Color(0.8, 0.4, 0.2, 0.8) and not r.get("capture_checked")
	var blocked: Dictionary = state.source_serpulo_get_emissive_color_state(base, 7, enemy, crux, sharded, Color(0.1, 0.2, 0.3, 0.4), 0.2, 0.0, 0.0, 0.0, 0.0)
	proof["emissive_freq_leg_blocks"] = blocked.get("branch") == "none" and blocked.get("out_color") == Color(0.1, 0.2, 0.3, 0.4) and blocked.get("capture_checked")
	var far_enemy: Array = [{"has_enemy_base": true, "is_captured": false, "has_base": false, "tile_v": Vector3.ZERO, "preset_present": false, "difficulty": 0.0, "light_coverage": 0.0}]
	var far: Dictionary = state.source_serpulo_get_emissive_color_state(Vector3.ZERO, 7, far_enemy, crux, sharded, Color.BLACK, 99.0, 0.0, 99.0, 0.0, 0.0)
	proof["emissive_far_branch"] = far.get("branch") == "crux" and not far.get("near_base") and far.get("dst") == 0.0
	var base_sector: Array = [{"has_enemy_base": false, "is_captured": false, "has_base": true, "tile_v": Vector3.ZERO, "preset_present": false, "difficulty": 0.0, "light_coverage": 25000.0}]
	var cap: Dictionary = state.source_serpulo_get_emissive_color_state(Vector3.ZERO, 7, base_sector, crux, sharded, Color.BLACK, 0.0, 99.0, 0.0, 0.0, 0.0)
	proof["emissive_capture_branch"] = cap.get("branch") == "sharded" and absf(cap.get("light_scl") - 0.96875) < 0.00001 and cap.get("out_color") == Color(0.0, 0.7, 0.0, 1.0)
	var capped: Array = [{"has_enemy_base": false, "is_captured": false, "has_base": true, "tile_v": Vector3.ZERO, "preset_present": false, "difficulty": 0.0, "light_coverage": 100000.0}]
	proof["emissive_light_cap"] = absf(state.source_serpulo_get_emissive_color_state(Vector3.ZERO, 7, capped, crux, sharded, Color.BLACK, 0.0, 99.0, 99.0, 0.0, 0.0).get("light_scl") - 1.3) < 0.00001
	var captured: Array = [{"has_enemy_base": true, "is_captured": true, "has_base": true, "tile_v": Vector3.ZERO, "preset_present": false, "difficulty": 0.0, "light_coverage": 0.0}]
	var cap2: Dictionary = state.source_serpulo_get_emissive_color_state(Vector3.ZERO, 7, captured, crux, sharded, Color.BLACK, 0.0, 99.0, 99.0, 0.0, 0.0)
	proof["emissive_captured_enemy_capture"] = cap2.get("dst") == 999.0 and cap2.get("capture_dst") == 0.0
	var tie: Array = [{"has_enemy_base": false, "is_captured": false, "has_base": true, "tile_v": Vector3(1, 0, 0), "preset_present": false, "difficulty": 0.0, "light_coverage": 25000.0}, {"has_enemy_base": false, "is_captured": false, "has_base": true, "tile_v": Vector3(-1, 0, 0), "preset_present": false, "difficulty": 0.0, "light_coverage": 100000.0}]
	proof["emissive_light_tie_first"] = absf(state.source_serpulo_get_emissive_color_state(Vector3.ZERO, 7, tie, crux, sharded, Color.BLACK, 0.0, 99.0, 99.0, 0.0, 0.0).get("light_scl") - 0.96875) < 0.00001
	var preset: Array = [{"has_enemy_base": true, "is_captured": false, "has_base": false, "tile_v": Vector3(1, 0, 0), "preset_present": true, "difficulty": 20.0, "light_coverage": 0.0}]
	proof["emissive_preset_offset"] = absf(state.source_serpulo_get_emissive_color_state(Vector3.ZERO, 7, preset, crux, sharded, Color.BLACK, 0.0, 99.0, 99.0, 0.0, 0.0).get("dst") - 0.97) < 0.00001
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloGetEmissiveColorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
