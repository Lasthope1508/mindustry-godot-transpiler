extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_serializer_sector_read_state("erekir-3", {"name": "erekir"}, 10, {"id": 3}, "Sector")
	proof["happy_result"] = r.get("result") == {"id": 3} and r.get("completed") == true and r.get("sector_id") == 3
	proof["happy_ops_order"] = r.get("ops") == [["as_string"], ["last_index_of", "-"], ["substring_planet", "erekir"], ["get_by_name", "planet", "erekir"], ["parse_int", "3"], ["sectors_get", 3]]
	proof["planet_name_split"] = r.get("planet_name") == "erekir"
	var d: Dictionary = state.source_json_io_serializer_sector_read_state("erekir--3", {"name": "erekir-"}, 10, {"id": 3}, "Sector")
	proof["last_dash_split"] = d.get("planet_name") == "erekir-" and d.get("sector_id") == 3
	var e: Dictionary = state.source_json_io_serializer_sector_read_state("erekir", {"name": "erekir"}, 10, null, "Sector")
	proof["no_dash_throws"] = e.get("error") == "StringIndexOutOfBoundsException" and e.get("completed") == false
	var p: Dictionary = state.source_json_io_serializer_sector_read_state("erekir-3", null, 10, null, "Sector")
	proof["planet_null_no_parse"] = p.get("error") == "NullPointerException" and p.get("parse_evaluated") == false
	var b: Dictionary = state.source_json_io_serializer_sector_read_state("erekir-x", {"name": "erekir"}, 10, null, "Sector")
	proof["bad_id_number_format"] = b.get("error") == "NumberFormatException" and b.get("parse_evaluated") == true
	var o: Dictionary = state.source_json_io_serializer_sector_read_state("erekir-10", {"name": "erekir"}, 10, null, "Sector")
	proof["out_of_range_throws"] = o.get("error") == "IndexOutOfBoundsException" and o.get("sector_id") == 10
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerSectorReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
