extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r0: Dictionary = state.source_item_create_icons_state("copper", 3, 0, ["a", "b", "c"])
	proof["item_create_icons_super_only"] = r0.get("ops") == [{"op": "super_create_icons"}] and r0.get("transitions") == []
	var r: Dictionary = state.source_item_create_icons_state("copper", 2, 2, ["a", "b"])
	var ops: Array = r.get("ops")
	proof["item_create_icons_gets_first"] = ops[1] == {"op": "packer_get", "name": "copper1"} and ops[2] == {"op": "packer_get", "name": "copper2"} and ops[3].get("op") == "blend"
	proof["item_create_icons_blend_fraction"] = is_equal_approx(ops[3].get("f"), 1.0 / 3.0) and is_equal_approx(r.get("transitions")[1].get("f"), 2.0 / 3.0)
	proof["item_create_icons_wrap_next"] = r.get("transitions")[2].get("from") == "b" and r.get("transitions")[2].get("to") == "a"
	proof["item_create_icons_add_names"] = ops[4] == {"op": "packer_add", "page": "main", "name": "copper-t1"} and r.get("transitions")[3].get("name") == "copper-t5"
	proof["item_create_icons_dispose_after_add"] = ops[5] == {"op": "dispose"} and ops[ops.size() - 1] == {"op": "dispose"}
	proof["item_create_icons_guard_both"] = state.source_item_create_icons_state("copper", 0, 2, []).get("ops").size() == 1 and state.source_item_create_icons_state("copper", 2, -1, ["a", "b"]).get("ops").size() == 1
	proof["item_create_icons_result_shape"] = r.keys().size() == 2 and r.has("ops") and r.has("transitions")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemCreateIconsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
