extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeBuilding (N2711, TypeIO.java:448-450):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_building_state(false, 65537)
	proof["type_io_write_building_case_a"] = state.source_type_io_write_building_state(true, 0).get("ops") == [["i", -1]]
	proof["type_io_write_building_case_b"] = state.source_type_io_write_building_state(false, 65537).get("ops") == [["i", 65537]]
	proof["type_io_write_building_case_c"] = state.source_type_io_write_building_state(false, 4294967301).get("ops") == [["i", 5]]
	proof["type_io_write_building_case_d"] = state.source_type_io_write_building_state(false, -65536).get("ops") == [["i", -65536]]
	proof["type_io_write_building_envelope"] = result.size() == 1 and result.has("ops") and typeof(result.get("ops")) == TYPE_ARRAY
	proof["type_io_write_building_deterministic"] = state.source_type_io_write_building_state(false, 65537) == result
	proof["type_io_write_building_stateless"] = state.source_type_io_write_building_state(false, 65537) == result
	proof["type_io_write_building_case_e"] = state.source_type_io_write_building_state(true, 0) == state.source_type_io_write_building_state(false, -1)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteBuildingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
