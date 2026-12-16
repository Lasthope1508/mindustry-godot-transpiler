extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var fog0: Dictionary = {3: {"static_data": [true, true, false, false, false, true]}}
	var r0: Dictionary = state.source_fog_control_write_state(fog0, true, 6, 1, 6, 1)
	proof["write_header"] = r0.get("bytes").slice(0, 5) == [1, 0, 6, 0, 1] and r0.get("used") == 1
	proof["write_rle_runs"] = r0.get("bytes") == [1, 0, 6, 0, 1, 3, 0x82, 0x03, 0x81]
	var many: Array = []
	many.resize(130)
	many.fill(true)
	var r2: Dictionary = state.source_fog_control_write_state({0: {"static_data": many}}, true, 130, 1, 130, 1)
	proof["write_run_cap_127"] = r2.get("bytes") == [1, 0, 130, 0, 1, 0, 0xFF, 0x83]
	var fog_all: Dictionary = {}
	for i in range(256):
		fog_all[i] = {"static_data": []}
	var r3: Dictionary = state.source_fog_control_write_state(fog_all, true, 0, 0, 0, 0)
	proof["write_used_256_wraps_zero"] = r3.get("used") == 256 and r3.get("bytes")[0] == 0 and r3.get("bytes").size() == 5 + 256 and r3.get("bytes")[5] == 0 and r3.get("bytes")[260] == 255
	var r4: Dictionary = state.source_fog_control_write_state({}, true, 0, 0, 40000, -1)
	proof["write_short_wrap"] = r4.get("bytes") == [0, 0x9C, 0x40, 0xFF, 0xFF]
	var r5: Dictionary = state.source_fog_control_write_state({5: {"static_data": [true]}, 2: {"static_data": [false]}}, true, 1, 1, 1, 1)
	proof["write_team_order_ascending"] = r5.get("bytes") == [2, 0, 1, 0, 1, 2, 0x01, 5, 0x81]
	var r6: Dictionary = state.source_fog_control_write_state({}, false, 1, 1, 1, 1)
	proof["write_fog_null_throws"] = r6.get("throws") == true and r6.get("bytes") == []
	var r7: Dictionary = state.source_fog_control_write_state({0: {"static_data": [true, true, true, true]}}, true, 2, 1, 99, 99)
	proof["write_size_ww_wh_not_world"] = r7.get("bytes") == [1, 0, 99, 0, 99, 0, 0x82]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
