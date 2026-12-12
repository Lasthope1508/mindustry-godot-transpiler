extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Schematics.findFile(String) (N2720)
	proof["free_name_no_suffix"] = state.source_schematics_find_file_state("base", [], "schematics", "msch").get("file") == "schematics/base.msch"
	proof["one_collision_suffix_1"] = state.source_schematics_find_file_state("base", ["base.msch"], "schematics", "msch").get("file") == "schematics/base_1.msch"
	proof["two_collisions_suffix_2"] = state.source_schematics_find_file_state("base", ["base.msch", "base_1.msch"], "schematics", "msch").get("file") == "schematics/base_2.msch"
	proof["gap_in_suffixes_taken"] = state.source_schematics_find_file_state("base", ["base.msch", "base_2.msch"], "schematics", "msch").get("file") == "schematics/base_1.msch"
	proof["empty_name_becomes_empty"] = state.source_schematics_find_file_state("", [], "schematics", "msch").get("file") == "schematics/empty.msch"
	proof["empty_name_collision"] = state.source_schematics_find_file_state("", ["empty.msch", "empty_1.msch"], "schematics", "msch").get("file") == "schematics/empty_2.msch"
	proof["extension_and_directory_joined"] = state.source_schematics_find_file_state("x", [], "a/b", "dat").get("file") == "a/b/x.dat"
	proof["unrelated_files_ignored"] = state.source_schematics_find_file_state("base", ["other.msch", "base_1.msch"], "schematics", "msch").get("file") == "schematics/base.msch"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsFindFileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
