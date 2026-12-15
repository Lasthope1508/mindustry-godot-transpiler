extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_unit_type_check_entity_mapping_state("dagger", false, false, 3, true, 3, "UnitEntity")
	proof["unit_type_check_entity_mapping_constructor_null_throws"] = r.get("throws") != null and str(r.get("throws")).contains("'dagger'") and str(r.get("throws")).contains("UnitEntity::create") and r.get("ops").is_empty() and r.get("name_map_put") == false
	var rp: Dictionary = state.source_unit_type_check_entity_mapping_state("dagger", true, false, 3, true, 3, "UnitEntity")
	proof["unit_type_check_entity_mapping_name_map_put"] = rp.get("throws") == null and rp.get("name_map_put") == true and rp.get("ops").size() == 1 and rp.get("ops")[0] == {"op": "name_map_put", "name": "dagger"}
	var rm: Dictionary = state.source_unit_type_check_entity_mapping_state("dagger", true, true, 3, true, 3, "UnitEntity")
	proof["unit_type_check_entity_mapping_name_already_mapped"] = rm.get("throws") == null and rm.get("name_map_put") == false and rm.get("ops").is_empty() and rm.get("mapped_id_checked") == true
	var ru: Dictionary = state.source_unit_type_check_entity_mapping_state("dagger", true, true, 9, false, 0, "UnitEntity")
	proof["unit_type_check_entity_mapping_class_unmapped_throws"] = ru.get("throws") != null and str(ru.get("throws")).contains("UnitEntity") and str(ru.get("throws")).contains("found: 9")
	var rx: Dictionary = state.source_unit_type_check_entity_mapping_state("dagger", true, true, 9, true, 4, "MechUnit")
	proof["unit_type_check_entity_mapping_class_id_mismatch_throws"] = rx.get("throws") != null and str(rx.get("throws")).contains("MechUnit") and str(rx.get("throws")).contains("MechUnit::new") and rx.get("mapped_id_checked") == true
	proof["unit_type_check_entity_mapping_mapped_id_short_circuit"] = ru.get("mapped_id_checked") == false
	var rb: Dictionary = state.source_unit_type_check_entity_mapping_state("dagger", true, false, 9, false, 0, "UnitEntity")
	proof["unit_type_check_entity_mapping_put_before_throw"] = rb.get("name_map_put") == true and rb.get("throws") != null
	proof["unit_type_check_entity_mapping_result_shape"] = rp.keys().size() == 4 and rp.has("ops") and rp.has("name_map_put") and rp.has("mapped_id_checked") and rp.has("throws")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeCheckEntityMappingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
