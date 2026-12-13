extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var meta_mods: Array = ["alpha", "beta", "gamma"]
	var r: Dictionary = state.source_saves_save_slot_cautious_load_state(meta_mods, ["beta"], "Missing: {0}")
	proof["missing_filtered"] = r.get("missing") == ["alpha", "gamma"] and r.get("confirmed") == true
	proof["confirm_op"] = r.get("ops") == [["show_confirm", "@warning", "Missing: alpha\ngamma"]]
	var ok: Dictionary = state.source_saves_save_slot_cautious_load_state(["alpha"], ["alpha", "beta"], "Missing: {0}")
	proof["run_op"] = ok.get("ops") == [["run"]] and ok.get("confirmed") == false and ok.get("missing") == []
	var dup: Dictionary = state.source_saves_save_slot_cautious_load_state(["x", "x", "y"], ["y", "y"], "{0}")
	proof["duplicates_kept"] = dup.get("missing") == ["x", "x"]
	proof["installed_removed_all"] = dup.get("ops") == [["show_confirm", "@warning", "x\nx"]]
	proof["input_not_mutated"] = meta_mods == ["alpha", "beta", "gamma"]
	proof["joined_text"] = r.get("ops")[0][2] == "Missing: alpha\ngamma"
	var empty: Dictionary = state.source_saves_save_slot_cautious_load_state([], [], "Missing: {0}")
	proof["empty_meta_runs"] = empty.get("ops") == [["run"]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotCautiousLoadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
