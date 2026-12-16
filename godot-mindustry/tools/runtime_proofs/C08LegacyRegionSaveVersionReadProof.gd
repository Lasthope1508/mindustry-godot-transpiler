extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_legacy_region_save_version_read_state("ctx_a", "", "")
	proof["all_regions_in_order"] = r.get("ops") == [["read_region", "meta", "ctx_a"], ["read_region", "content"], ["read_region", "map", "ctx_a"], ["read_region", "entities"], ["set_temporary_mapper", null]]
	proof["no_patches_markers_custom"] = r.get("ops").size() == 5
	var meta: Dictionary = state.source_legacy_region_save_version_read_state("ctx_a", "meta", "IOException")
	proof["meta_throw_no_mapper_clear"] = meta.get("mapper_cleared") == false and meta.get("ops").size() == 1 and meta.get("completed") == false
	var content: Dictionary = state.source_legacy_region_save_version_read_state("ctx_a", "content", "IOException")
	proof["content_throw_no_mapper_clear"] = content.get("mapper_cleared") == false and content.get("ops").size() == 2
	var map: Dictionary = state.source_legacy_region_save_version_read_state("ctx_a", "map", "IOException")
	proof["map_throw_clears_mapper"] = map.get("mapper_cleared") == true and map.get("ops")[-1] == ["set_temporary_mapper", null]
	var ent: Dictionary = state.source_legacy_region_save_version_read_state("ctx_a", "entities", "IOException")
	proof["entities_throw_clears_mapper"] = ent.get("mapper_cleared") == true and ent.get("completed") == false
	proof["completed_clears_mapper"] = r.get("mapper_cleared") == true and r.get("completed") == true and r.get("error") == ""
	proof["context_passed_to_meta_and_map"] = r.get("ops")[0][2] == "ctx_a" and r.get("ops")[2][2] == "ctx_a"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LegacyRegionSaveVersionReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
