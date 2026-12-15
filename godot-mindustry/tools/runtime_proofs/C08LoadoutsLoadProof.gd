extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var shard: Dictionary = {"name": "shard"}
	var foundation: Dictionary = {"name": "foundation"}
	var nucleus: Dictionary = {"name": "nucleus"}
	var bastion: Dictionary = {"name": "bastion"}
	var r: Dictionary = state.source_loadouts_load_state(shard, foundation, nucleus, bastion, -1)
	var fields: Array = []
	for op in r.get("ops"):
		fields.append(op.get("field"))
	proof["loadouts_load_four_ops_order"] = fields == ["basicShard", "basicFoundation", "basicNucleus", "basicBastion"]
	proof["loadouts_load_base64_exact_shard"] = r.get("ops")[0].get("base64") == "bXNjaAF4nGNgZmBmZmDJS8xNZZDJKCkpKLbS16/MLy0p1UtK1XcNi/Q3cKwwyqkyYOBOSS1OLsosKMnMz2NgYGDLSUxKzSlmYIqOZWTgSs4vStUtzkgsSgFKMYIQkAAAhSEXTA==" and r.get("ops")[3].get("base64").begins_with("bXNjaAF4nGNgYWBhZmDJS8xNZWBNzMs")
	proof["loadouts_load_assignments_identity"] = is_same(r.get("assignments").get("basicShard"), shard) and is_same(r.get("assignments").get("basicBastion"), bastion) and r.get("assignments").size() == 4
	var rf: Dictionary = state.source_loadouts_load_state(shard, foundation, nucleus, bastion, 2)
	proof["loadouts_load_fail_mid_partial"] = rf.get("throws") == true and rf.get("ops").size() == 3 and rf.get("assignments").size() == 2 and not rf.get("assignments").has("basicNucleus")
	var r0: Dictionary = state.source_loadouts_load_state(shard, foundation, nucleus, bastion, 0)
	proof["loadouts_load_fail_first"] = r0.get("throws") == true and r0.get("ops").size() == 1 and r0.get("assignments").is_empty()
	proof["loadouts_load_no_fail_throws_false"] = r.get("throws") == false
	var rr: Dictionary = state.source_loadouts_load_state(shard, foundation, nucleus, bastion, -1)
	proof["loadouts_load_repeat"] = rr.get("ops").size() == 4 and rr.get("assignments").size() == 4
	proof["loadouts_load_result_shape"] = r.keys().size() == 3 and r.has("ops") and r.has("assignments") and r.has("throws")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadoutsLoadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
