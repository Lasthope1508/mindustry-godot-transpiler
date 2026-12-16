extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var ev: int = 2 | (2 << 16) | (1 << 32) | (1 << 48)
	var fog0: Dictionary = {1: {"static_data": [], "read": [], "write": []}}
	var r0: Dictionary = state.source_fog_control_update_static_state(fog0, true, [ev], 5, 5)
	var bits0: Array = r0.get("fog").get(1).get("static_data")
	proof["static_circle_applied"] = bits0.size() == 25 and bits0[12] == true and bits0[7] == true and bits0[17] == true and bits0[11] == true and bits0[13] == true and bits0[6] == false and r0.get("applied") == 1
	var r1: Dictionary = state.source_fog_control_update_static_state({}, true, [ev], 5, 5)
	proof["static_null_data_skipped"] = r1.get("applied") == 0 and r1.get("throws") == false
	proof["static_events_cleared"] = r0.get("static_events") == [] and r1.get("static_events") == []
	var ev2: int = 0 | (0 << 16) | (0 << 32) | (1 << 48)
	var r3: Dictionary = state.source_fog_control_update_static_state(fog0, true, [ev, ev2], 5, 5)
	proof["static_multiple_events_same_team"] = r3.get("applied") == 2 and r3.get("fog").get(1).get("static_data")[0] == true and r3.get("fog").get(1).get("static_data")[12] == true
	var r4: Dictionary = state.source_fog_control_update_static_state(fog0, true, [ev2], 5, 5)
	var bits4: Array = r4.get("fog").get(1).get("static_data")
	proof["static_radius_zero"] = bits4[0] == true and bits4[1] == false and bits4[5] == false
	var ev5: int = 0 | (0 << 16) | (2 << 32) | (1 << 48)
	var r5: Dictionary = state.source_fog_control_update_static_state(fog0, true, [ev5], 5, 5)
	var bits5: Array = r5.get("fog").get(1).get("static_data")
	proof["static_clipped_edge"] = bits5[0] == true and bits5[2] == true and bits5[10] == true and bits5[3] == false
	var r6: Dictionary = state.source_fog_control_update_static_state({}, false, [ev], 5, 5)
	proof["static_fog_null_throws"] = r6.get("throws") == true
	var r7: Dictionary = state.source_fog_control_update_static_state({}, false, [], 5, 5)
	proof["static_fog_null_no_events_ok"] = r7.get("throws") == false and r7.get("applied") == 0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlUpdateStaticProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
