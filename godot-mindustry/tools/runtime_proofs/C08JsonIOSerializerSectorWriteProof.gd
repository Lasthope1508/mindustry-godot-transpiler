extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_serializer_sector_write_state(true, true, "serpulo", 12, "Sector")
	proof["planet_dash_id"] = r.get("written") == "serpulo-12"
	proof["op_shape"] = r.get("ops") == [["write_value", "serpulo-12"]]
	proof["completed"] = r.get("completed") == true and r.get("error") == ""
	proof["zero_id"] = state.source_json_io_serializer_sector_write_state(true, true, "erekir", 0, null).get("written") == "erekir-0"
	proof["negative_id"] = state.source_json_io_serializer_sector_write_state(true, true, "erekir", -3, null).get("written") == "erekir--3"
	var e: Dictionary = state.source_json_io_serializer_sector_write_state(false, true, "serpulo", 1, null)
	proof["null_object_throws"] = e.get("error") == "NullPointerException" and e.get("ops").is_empty()
	var p: Dictionary = state.source_json_io_serializer_sector_write_state(true, false, "serpulo", 1, null)
	proof["null_planet_throws"] = p.get("error") == "NullPointerException" and p.get("completed") == false
	proof["hyphen_name_kept"] = state.source_json_io_serializer_sector_write_state(true, true, "a-b", 4, null).get("written") == "a-b-4"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerSectorWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
