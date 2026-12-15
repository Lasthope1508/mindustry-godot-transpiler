extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ok: Dictionary = state.source_maps_import_map_state("x.msav", "in/x.msav", "maps/x.msav", false, "", null, false)
	proof["dest_find_file"] = ok.get("dest") == "maps/x.msav" and ok.get("ops")[0] == ["find_file", "x.msav"]
	proof["copy_then_load"] = ok.get("ops") == [["find_file", "x.msav"], ["copy_to", "in/x.msav", "maps/x.msav"], ["load_map", "maps/x.msav", true], ["create_new_preview", "maps/x.msav"]]
	proof["preview_ok_no_throw"] = ok.get("thrown") == false
	var lfail: Dictionary = state.source_maps_import_map_state("x.msav", "in/x.msav", "maps/x.msav", true, "loaderr", null, false)
	proof["load_throw_unwrapped"] = lfail.get("thrown") == true and lfail.get("wrapped") == "IOException" and lfail.get("cause") == "loaderr" and lfail.get("ops").size() == 3
	var pfail: Dictionary = state.source_maps_import_map_state("x.msav", "in/x.msav", "maps/x.msav", false, "", "prevfail", true)
	proof["preview_fail_removes"] = ["maps_remove", "maps/x.msav"] in pfail.get("ops")
	proof["preview_fail_deletes"] = ["file_delete", "maps/x.msav"] in pfail.get("ops")
	proof["delete_throw_ignored"] = pfail.get("thrown") == true and pfail.get("cause") == "prevfail"
	proof["io_wrap_cause"] = pfail.get("wrapped") == "IOException" and pfail.get("ops")[pfail.get("ops").size() - 1] == ["file_delete", "maps/x.msav"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsImportMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
