extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var slot := {"name": "alpha"}
	var ctx := {"id": 1}
	var r: Dictionary = state.source_saves_save_slot_load_state(slot, ctx, false)
	proof["saves_save_slot_load_ops"] = r.get("ops") == [["load_context", ctx]]
	proof["saves_save_slot_load_context"] = is_same(r.get("ops", [[null]])[0][1], ctx)
	proof["saves_save_slot_load_identity"] = is_same(r.get("slot"), slot)
	proof["saves_save_slot_load_throws"] = state.source_saves_save_slot_load_state(slot, ctx, true).get("error") == "SaveException"
	proof["saves_save_slot_load_no_throw"] = r.get("throws") == false and r.get("error") == null
	proof["saves_save_slot_load_keys"] = r.keys() == ["ops", "slot", "throws", "error"]
	proof["saves_save_slot_load_repeatable"] = state.source_saves_save_slot_load_state(slot, ctx, false).get("ops") == r.get("ops")
	proof["saves_save_slot_load_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotLoadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
