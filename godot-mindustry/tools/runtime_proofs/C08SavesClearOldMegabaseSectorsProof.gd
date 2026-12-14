extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var slots: Array = [
		{"file": "a.msav", "sector_present": true, "planet_is_serpulo": true, "sector_id": 27, "build": 150},
		{"file": "b.msav", "sector_present": true, "planet_is_serpulo": true, "sector_id": 27, "build": 146},
		{"file": "c.msav", "sector_present": true, "planet_is_serpulo": true, "sector_id": 245, "build": 157},
		{"file": "d.msav", "sector_present": true, "planet_is_serpulo": true, "sector_id": 999, "build": 150},
		{"file": "e.msav", "sector_present": true, "planet_is_serpulo": false, "sector_id": 27, "build": 150},
		{"file": "f.msav", "sector_present": false, "planet_is_serpulo": true, "sector_id": 27, "build": 150},
		{"file": "g.msav", "sector_present": true, "planet_is_serpulo": true, "sector_id": 103, "build": 156},
		{"file": "h.msav", "sector_present": true, "planet_is_serpulo": true, "sector_id": 138, "build": 147},
	]
	var result: Dictionary = state.source_saves_clear_old_megabase_sectors_state(slots)
	proof["saves_clear_old_removes_match"] = result.get("removed") == ["a.msav", "g.msav", "h.msav"]
	proof["saves_clear_old_window_strict"] = result.get("removed").has("b.msav") == false and result.get("removed").has("c.msav") == false
	proof["saves_clear_old_id_set"] = result.get("removed").has("d.msav") == false
	proof["saves_clear_old_planet_and_null_guard"] = result.get("removed").has("e.msav") == false and result.get("removed").has("f.msav") == false
	proof["saves_clear_old_ops_order"] = result.get("ops") == [["clear_info", "a.msav"], ["delete_file", "a.msav"], ["clear_info", "g.msav"], ["delete_file", "g.msav"], ["clear_info", "h.msav"], ["delete_file", "h.msav"]]
	var remaining_files: Array = []
	for slot in result.get("saves"):
		remaining_files.append(slot.get("file"))
	proof["saves_clear_old_remaining_order"] = remaining_files == ["b.msav", "c.msav", "d.msav", "e.msav", "f.msav"]
	proof["saves_clear_old_input_not_mutated"] = slots.size() == 8
	var empty: Dictionary = state.source_saves_clear_old_megabase_sectors_state([])
	proof["saves_clear_old_empty"] = empty.get("saves") == [] and empty.get("removed") == [] and empty.get("ops") == []

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesClearOldMegabaseSectorsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
