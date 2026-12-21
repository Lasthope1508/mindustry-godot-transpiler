extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_serializer_sector_preset_write_state(true, "sample", "SectorPreset")
	proof["name_written"] = r.get("written") == "sample"
	proof["op_shape"] = r.get("ops") == [["write_value", "sample"]]
	proof["completed"] = r.get("completed") == true and r.get("error") == ""
	var n: Dictionary = state.source_json_io_serializer_sector_preset_write_state(true, null, null)
	proof["null_name_written"] = n.get("written") == null and n.get("ops") == [["write_value", null]]
	proof["null_completed"] = n.get("completed") == true
	var e: Dictionary = state.source_json_io_serializer_sector_preset_write_state(false, "sample", null)
	proof["null_object_throws"] = e.get("error") == "NullPointerException" and e.get("completed") == false
	proof["null_object_no_ops"] = e.get("ops").is_empty()
	proof["known_type_ignored"] = state.source_json_io_serializer_sector_preset_write_state(true, "sample", "Other").get("written") == "sample"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerSectorPresetWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
