extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var existing: Dictionary = {"file": "saves/0.msav"}
	var saves: Array = [existing]
	var r: Dictionary = state.source_saves_add_save_state("saves", "msav", ["saves/0.msav"], saves, "alpha")
	proof["next_slot_file"] = r.get("slot").get("file") == "saves/1.msav"
	proof["slot_identity_in_saves"] = is_same(r.get("saves")[1], r.get("slot"))
	proof["set_name_key"] = r.get("settings_ops") == [{"op": "put", "key": "save-1-name", "value": "alpha"}]
	proof["ops_order"] = r.get("ops") == [["set_name", "saves/1.msav", "alpha"], ["add_to_saves", "saves/1.msav"], ["slot_save", "saves/1.msav"]]
	proof["input_not_mutated"] = saves.size() == 1
	var gap: Dictionary = state.source_saves_add_save_state("saves", "msav", ["saves/0.msav", "saves/2.msav"], [], "gap")
	proof["existing_gap_filled"] = gap.get("slot").get("file") == "saves/1.msav"
	var nul: Dictionary = state.source_saves_add_save_state("saves", "msav", [], [], null)
	proof["name_null_kept"] = nul.get("slot").get("name") == null and nul.get("settings_ops")[0].get("value") == null
	proof["saves_appended_last"] = is_same(r.get("saves")[0], existing) and r.get("saves").size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesAddSaveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
