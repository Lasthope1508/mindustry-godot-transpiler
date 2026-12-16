extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_fog_control_read_state({}, false, [1, 0, 6, 0, 1, 3, 0x82, 0x03, 0x81])
	proof["read_roundtrip_basic"] = r0.get("fog").get(3).get("static_data") == [true, true, false, false, false, true] and r0.get("consumed") == 9
	proof["read_creates_fog_and_dims"] = r0.get("fog_present") == true and r0.get("ww") == 6 and r0.get("wh") == 1 and r0.get("teams") == 1
	var r2: Dictionary = state.source_fog_control_read_state({3: {"static_data": [true, true, true]}, 9: {"static_data": [true]}}, true, [1, 0, 2, 0, 1, 3, 0x02])
	proof["read_replaces_existing_team"] = r2.get("fog").get(3).get("static_data") == [false, false] and r2.get("fog").get(9).get("static_data") == [true]
	var r3: Dictionary = state.source_fog_control_read_state({}, false, [1, 0xFF, 0xFF, 0, 5, 4])
	proof["read_negative_dims_no_loop"] = r3.get("ww") == -1 and r3.get("wh") == 5 and r3.get("fog").has(4) and r3.get("throws") == false and r3.get("consumed") == 6
	var r4: Dictionary = state.source_fog_control_read_state({}, false, [1, 0, 4, 0, 1, 2, 0x8A])
	var bits4: Array = r4.get("fog").get(2).get("static_data")
	proof["read_overshoot_grows"] = bits4.size() == 10 and bits4.count(true) == 10
	var r5: Dictionary = state.source_fog_control_read_state({}, false, [1, 0, 4, 0, 1, 2, 0x00])
	proof["read_consec_zero_then_eof_throws"] = r5.get("throws") == true and r5.get("throw_kind") == "EOFException" and r5.get("consumed") == 7
	var r6: Dictionary = state.source_fog_control_read_state({}, false, [1])
	proof["read_eof_mid_header_throws"] = r6.get("throws") == true and r6.get("throw_kind") == "EOFException"
	var r7: Dictionary = state.source_fog_control_read_state({}, false, [1, 0, 1, 0, 1, 255, 0x81])
	proof["read_unsigned_team_255"] = r7.get("fog").has(255) and r7.get("fog").get(255).get("static_data") == [true]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
