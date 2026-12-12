extends Node

const state := preload("res://src/game/SourceSectorInfoState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")

func _sector(id: int) -> Dictionary:
	return {"sector": id, "has_base": true, "is_self": false, "destination_present": true, "destination_is_self": true, "any_exports": true}


func _ready() -> void:
	var proof: Dictionary = {}

	var order: Dictionary = state.source_sector_info_each_import_state([_sector(3), _sector(1)])
	proof["each_import_visited_order"] = order.get("visited") == [3, 1] and order.get("throws") == false
	var no_base := _sector(1)
	no_base["has_base"] = false
	proof["each_import_no_base_skipped"] = state.source_sector_info_each_import_state([no_base]).get("visited") == []
	var self_sector := _sector(1)
	self_sector["is_self"] = true
	proof["each_import_self_skipped"] = state.source_sector_info_each_import_state([self_sector]).get("visited") == []
	var no_dest := _sector(1)
	no_dest["destination_present"] = false
	no_dest["destination_is_self"] = false
	proof["each_import_no_destination_skipped"] = state.source_sector_info_each_import_state([no_dest]).get("visited") == []
	var wrong_dest := _sector(1)
	wrong_dest["destination_is_self"] = false
	proof["each_import_destination_other_skipped"] = state.source_sector_info_each_import_state([wrong_dest]).get("visited") == []
	var no_exports := _sector(1)
	no_exports["any_exports"] = false
	proof["each_import_no_exports_skipped"] = state.source_sector_info_each_import_state([no_exports]).get("visited") == []
	var empty: Dictionary = state.source_sector_info_each_import_state([])
	proof["each_import_empty"] = empty.get("visited") == [] and empty.size() == 2
	proof["each_import_single_visited"] = state.source_sector_info_each_import_state([_sector(7)]).get("visited") == [7]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoEachImportProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
