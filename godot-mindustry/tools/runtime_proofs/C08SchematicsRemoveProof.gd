extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var s: Dictionary = {"name": "mid", "file": "mid.msch"}
	var a: Dictionary = {"name": "alpha", "file": null}
	var z: Dictionary = {"name": "zeta", "file": null}
	var all: Array = [z, s, a]
	var loadouts: Dictionary = {"core-shard": [s, a], "core-nucleus": [z]}
	var r: Dictionary = state.source_schematics_remove_state(all, loadouts, s, true)
	proof["removed_from_all"] = r.get("removed") == true and r.get("all").size() == 2
	proof["removed_from_loadouts"] = r.get("removed_from_loadouts") == 1 and r.get("loadouts")["core-shard"].size() == 1 and r.get("loadouts")["core-nucleus"].size() == 1
	var dup: Dictionary = state.source_schematics_remove_state([s, s, a], {}, s, false)
	proof["first_occurrence_only"] = dup.get("all").size() == 2 and is_same(dup.get("all")[1], s)
	proof["delete_file_op"] = r.get("ops")[0] == ["delete_file", "mid.msch"]
	proof["preview_ops"] = r.get("ops") == [["delete_file", "mid.msch"], ["dispose_preview"], ["remove_preview"]]
	proof["sort_after_remove"] = is_same(r.get("all")[0], a) and is_same(r.get("all")[1], z)
	proof["input_not_mutated"] = all.size() == 3 and loadouts["core-shard"].size() == 2
	var absent: Dictionary = {"name": "absent", "file": null}
	var no: Dictionary = state.source_schematics_remove_state(all, loadouts, absent, false)
	proof["absent_noop"] = no.get("removed") == false and no.get("all").size() == 3 and no.get("ops") == []

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsRemoveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
