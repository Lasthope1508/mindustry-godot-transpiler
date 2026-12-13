extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var core_tile: Dictionary = {"is_core": true, "block": "core-shard", "size": 3, "sandbox_only": false, "unlocked": true}
	var schem: Dictionary = {"name": "zeta", "file": null, "tiles": [core_tile], "width": 3, "height": 3}
	var other: Dictionary = {"name": "alpha", "file": "alpha.msch", "tiles": [], "width": 1, "height": 1}
	var all: Array = [other]
	var r: Dictionary = state.source_schematics_add_state(all, {}, {}, schem, "zeta", [], "schematics", "msch", false, 2)
	proof["appended_and_sorted"] = r.get("all").size() == 2 and is_same(r.get("all")[0], other) and is_same(r.get("all")[1], schem)
	proof["file_assigned"] = r.get("schematic_file") == "schematics/zeta.msch" and r.get("ops") == [["write", "schematics/zeta.msch"]]
	var t: Dictionary = state.source_schematics_add_state(all, {}, {}, schem, "zeta", ["zeta.msch"], "schematics", "msch", true, 2)
	proof["write_throw_keeps_file"] = t.get("schematic_file") == null
	proof["throw_shows_and_logs"] = t.get("ops") == [["write", "schematics/zeta_1.msch"], ["show_exception"], ["log_err"]]
	proof["check_loadout_applied"] = r.get("loadouts").get("core-shard", []).size() == 1 and is_same(r.get("loadouts")["core-shard"][0], schem) and t.get("loadouts").get("core-shard", []).size() == 1
	var big: Dictionary = {"name": "big", "file": null, "tiles": [core_tile], "width": 99, "height": 3}
	var big_r: Dictionary = state.source_schematics_add_state([], {}, {}, big, "big", [], "schematics", "msch", false, 2)
	proof["check_loadout_rejected_oversize"] = big_r.get("loadouts").is_empty() and big_r.get("all").size() == 1
	var x1: Dictionary = {"name": "x", "file": "1", "tiles": [], "width": 1, "height": 1}
	var x2: Dictionary = {"name": "x", "file": null, "tiles": [], "width": 1, "height": 1}
	var ties: Dictionary = state.source_schematics_add_state([x1], {}, {}, x2, "x", [], "schematics", "msch", false, 2)
	proof["sort_stable"] = is_same(ties.get("all")[0], x1) and is_same(ties.get("all")[1], x2)
	proof["input_not_mutated"] = all.size() == 1 and schem.get("file") == null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsAddProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
