extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var slot := {"name": "alpha", "meta": {"time_played": 1}}
	var meta := {"time_played": 42}
	var r: Dictionary = state.source_saves_save_slot_load_context_state(slot, "alpha.msav", "ctx", "", meta, null, 7)
	proof["saves_save_slot_load_context_ops"] = r.get("ops") == [["save_io_load", "alpha.msav", "ctx"], ["get_meta", "alpha.msav"], ["set_current", "alpha"], ["save_preview", "alpha.msav"]]
	proof["saves_save_slot_load_context_current"] = is_same(r.get("current"), slot) and is_same(r.get("meta"), meta)
	proof["saves_save_slot_load_context_total"] = r.get("total_playtime") == 42
	var rt: Dictionary = state.source_saves_save_slot_load_context_state(slot, "alpha.msav", "ctx", "load", meta, null, 7)
	proof["saves_save_slot_load_context_load_throw"] = rt.get("throws") == true and rt.get("total_playtime") == 7 and rt.get("current") == null
	var rp: Dictionary = state.source_saves_save_slot_load_context_state(slot, "alpha.msav", "ctx", "save_preview", meta, null, 7)
	proof["saves_save_slot_load_context_preview_throw_persists"] = rp.get("throws") == true and is_same(rp.get("current"), slot) and rp.get("total_playtime") == 42
	proof["saves_save_slot_load_context_keys"] = r.keys() == ["ops", "meta", "current", "total_playtime", "throws", "error"]
	proof["saves_save_slot_load_context_repeatable"] = state.source_saves_save_slot_load_context_state(slot, "alpha.msav", "ctx", "", meta, null, 7).get("ops") == r.get("ops")
	proof["saves_save_slot_load_context_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotLoadContextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
