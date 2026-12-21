extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_serializer_sector_preset_read_state("groundZero", "preset-gz", "SectorPreset")
	proof["lookup_name"] = r.get("ops")[0][2] == "groundZero"
	proof["op_shape"] = r.get("ops") == [["get_by_name", "sector", "groundZero"]]
	proof["result_verbatim"] = r.get("result") == "preset-gz"
	proof["null_result_kept"] = state.source_json_io_serializer_sector_preset_read_state("missing", null, null).get("result") == null
	proof["null_name_passes"] = state.source_json_io_serializer_sector_preset_read_state(null, null, null).get("ops")[0][2] == null
	proof["empty_name_passes"] = state.source_json_io_serializer_sector_preset_read_state("", null, null).get("ops")[0][2] == ""
	proof["type_ignored"] = state.source_json_io_serializer_sector_preset_read_state("x", "y", "Other").get("result") == "y"
	proof["completed"] = r.get("completed") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerSectorPresetReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
