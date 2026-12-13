extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var b: Dictionary = {"name": "b", "file": "b.msch"}
	var a: Dictionary = {"name": "a", "file": null}
	var all: Array = [b, a]
	var r: Dictionary = state.source_schematics_save_changes_state(all, b, false)
	proof["write_when_file"] = r.get("ops") == [["write", "b.msch"]]
	var n: Dictionary = state.source_schematics_save_changes_state(all, a, false)
	proof["no_write_null_file"] = n.get("ops") == []
	var t: Dictionary = state.source_schematics_save_changes_state(all, b, true)
	proof["exception_shown"] = t.get("ops") == [["write", "b.msch"], ["show_exception"]]
	proof["sort_by_name"] = r.get("all")[0].get("name") == "a" and r.get("all")[1].get("name") == "b"
	var x1: Dictionary = {"name": "x", "file": "1"}
	var x2: Dictionary = {"name": "x", "file": "2"}
	var ties: Dictionary = state.source_schematics_save_changes_state([x2, x1], x1, false)
	proof["sort_stable_ties"] = is_same(ties.get("all")[0], x2) and is_same(ties.get("all")[1], x1)
	proof["input_not_mutated"] = is_same(all[0], b) and all.size() == 2
	proof["identity_elements"] = is_same(r.get("all")[0], a) and is_same(r.get("all")[1], b)
	proof["sorted_flag"] = r.get("sorted") == true and n.get("sorted") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsSaveChangesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
