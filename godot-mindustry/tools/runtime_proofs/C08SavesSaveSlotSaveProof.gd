extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var slot: Dictionary = {"file": "saves/0.msav"}
	var other: Dictionary = {"file": "saves/9.msav"}
	var meta: Dictionary = {"time_played": 999999}
	var r: Dictionary = state.source_saves_save_slot_save_state(slot, "saves/0.msav", 12345, meta, true, other)
	proof["ops_order"] = r.get("ops") == [["save_io_save", "saves/0.msav"], ["get_meta", "saves/0.msav"], ["save_preview", "saves/0.msav"]]
	proof["meta_identity"] = is_same(r.get("meta"), meta)
	proof["current_set_in_game"] = is_same(r.get("current"), slot)
	var menu: Dictionary = state.source_saves_save_slot_save_state(slot, "saves/0.msav", 7, meta, false, other)
	proof["current_kept_not_game"] = is_same(menu.get("current"), other)
	proof["playtime_restored"] = r.get("total_playtime") == 12345
	proof["preview_last"] = r.get("ops")[2] == ["save_preview", "saves/0.msav"]
	proof["meta_time_ignored"] = menu.get("total_playtime") == 7 and menu.get("total_playtime") != meta.get("time_played")
	var none: Dictionary = state.source_saves_save_slot_save_state(slot, "saves/0.msav", 0, meta, false, null)
	proof["current_identity"] = none.get("current") == null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotSaveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
