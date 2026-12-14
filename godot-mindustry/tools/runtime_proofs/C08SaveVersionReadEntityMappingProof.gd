extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var base: Array = ["p0", "p1", "p2", "p3"]
	var entries: Array = [{"id": 1, "name": "alpha", "prov": "pa"}, {"id": 3, "name": "beta", "prov": "pb"}]
	var r: Dictionary = state.source_save_version_read_entity_mapping_state(base, entries)
	proof["amount_first"] = r.get("ops")[0] == ["read_short", 2] and r.get("amount") == 2
	proof["id_name_order"] = r.get("ops").slice(1, 3) == [["read_short", 1], ["read_utf", "alpha"]]
	proof["prov_replaced"] = r.get("mapping") == ["p0", "pa", "p2", "pb"]
	proof["base_not_mutated"] = base == ["p0", "p1", "p2", "p3"]
	proof["untouched_slots"] = r.get("mapping")[0] == "p0" and r.get("mapping")[2] == "p2"
	proof["empty_amount"] = state.source_save_version_read_entity_mapping_state(base, []).get("mapping") == base
	proof["mapping_size_kept"] = r.get("mapping").size() == 4
	proof["ops_order"] = r.get("ops") == [["read_short", 2], ["read_short", 1], ["read_utf", "alpha"], ["map", "alpha"], ["read_short", 3], ["read_utf", "beta"], ["map", "beta"]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionReadEntityMappingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
