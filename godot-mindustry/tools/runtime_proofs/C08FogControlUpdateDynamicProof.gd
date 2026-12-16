extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var ev: int = 2 | (2 << 16) | (1 << 32) | (1 << 48)
	var cleared_full: Array = []
	cleared_full.resize(256)
	cleared_full.fill(true)
	var r0: Dictionary = state.source_fog_control_update_dynamic_state(cleared_full, {}, true, [], 5, 5)
	proof["dyn_cleared_cleared_first"] = r0.get("cleared").count(true) == 0 and r0.get("swapped") == []
	var ev0: int = 2 | (2 << 16) | (0 << 32) | (1 << 48)
	var fog1: Dictionary = {1: {"static_data": [], "read": [true], "write": [false]}}
	var r1: Dictionary = state.source_fog_control_update_dynamic_state([], fog1, true, [ev0], 5, 5)
	proof["dyn_rad_zero_skipped"] = r1.get("swapped") == [] and r1.get("fog").get(1).get("read") == [true] and r1.get("dynamic_events") == []
	var write_preset: Array = []
	write_preset.resize(25)
	write_preset.fill(false)
	write_preset[24] = true
	var fog2: Dictionary = {1: {"static_data": [], "read": [], "write": write_preset}}
	var r2: Dictionary = state.source_fog_control_update_dynamic_state([], fog2, true, [ev, ev], 5, 5)
	var read2: Array = r2.get("fog").get(1).get("read")
	proof["dyn_write_cleared_once"] = read2[24] == false and read2[12] == true
	proof["dyn_swap_buffers"] = r2.get("swapped") == [1] and r2.get("fog").get(1).get("write") == [] and read2.size() == 25
	var r4: Dictionary = state.source_fog_control_update_dynamic_state([], {}, true, [ev], 5, 5)
	proof["dyn_null_data_no_clear"] = r4.get("cleared")[1] == false and r4.get("swapped") == [] and r4.get("throws") == false
	proof["dyn_radius_plus_one"] = read2[2] == true and read2[22] == true and read2[10] == true and read2[14] == true and read2[0] == false
	var r6: Dictionary = state.source_fog_control_update_dynamic_state([], {}, false, [ev], 5, 5)
	proof["dyn_fog_null_throws"] = r6.get("throws") == true
	var r7: Dictionary = state.source_fog_control_update_dynamic_state([], {}, false, [ev0], 5, 5)
	proof["dyn_fog_null_rad0_ok"] = r7.get("throws") == false and r7.get("swapped") == []

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlUpdateDynamicProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
