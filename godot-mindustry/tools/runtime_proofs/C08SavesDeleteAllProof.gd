extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var a: Dictionary = {"file": "saves/0.msav", "is_sector": false}
	var sec: Dictionary = {"file": "saves/sector-x-1.msav", "is_sector": true}
	var b: Dictionary = {"file": "saves/1.msav", "is_sector": false}
	var slots: Array = [a, sec, b]
	var r: Dictionary = state.source_saves_delete_all_state(slots)
	proof["sector_kept"] = r.get("saves").size() == 1 and is_same(r.get("saves")[0], sec)
	proof["non_sector_deleted"] = r.get("deleted").size() == 2 and is_same(r.get("deleted")[0], a) and is_same(r.get("deleted")[1], b)
	proof["ops_order"] = r.get("ops") == [["delete", "saves/0.msav"], ["delete", "saves/1.msav"]]
	proof["input_not_mutated"] = slots.size() == 3
	var dup: Dictionary = state.source_saves_delete_all_state([a, a, sec])
	proof["duplicates_both_deleted"] = dup.get("deleted").size() == 2 and dup.get("saves").size() == 1
	var empty: Dictionary = state.source_saves_delete_all_state([])
	proof["empty_noop"] = empty.get("saves") == [] and empty.get("ops") == []
	proof["identity_kept"] = is_same(r.get("deleted")[0], a)
	var allsec: Dictionary = state.source_saves_delete_all_state([sec])
	proof["all_sector_noop"] = allsec.get("ops") == [] and allsec.get("saves").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesDeleteAllProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
