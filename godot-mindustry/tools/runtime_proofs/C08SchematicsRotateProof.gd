extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var input := {"name": "in"}
	var a := {"name": "a"}
	var b := {"name": "b"}
	var c := {"name": "c"}
	var zero: Dictionary = state.source_schematics_rotate_state(input, 0, [])
	proof["schematics_rotate_zero_identity"] = is_same(zero.get("schematic"), input) and zero.get("ops", [1]).is_empty() and zero.get("rotations") == 0
	var pos: Dictionary = state.source_schematics_rotate_state(input, 3, [a, b, c])
	proof["schematics_rotate_positive_chain"] = pos.get("sign") == true and is_same(pos.get("schematic"), c)
	var neg: Dictionary = state.source_schematics_rotate_state(input, -2, [a, b])
	proof["schematics_rotate_negative_sign"] = neg.get("sign") == false and neg.get("rotations") == 2 and is_same(neg.get("schematic"), b)
	proof["schematics_rotate_abs_count"] = pos.get("rotations") == 3 and pos.get("ops", []).size() == 3
	var minv: Dictionary = state.source_schematics_rotate_state(input, -2147483648, [])
	proof["schematics_rotate_int_min_no_loop"] = is_same(minv.get("schematic"), input) and minv.get("rotations") == 0 and minv.get("ops", [1]).is_empty()
	proof["schematics_rotate_final_identity"] = is_same(neg.get("schematic"), b) and not is_same(neg.get("schematic"), input)
	proof["schematics_rotate_ops_order"] = pos.get("ops") == [["rotated", true], ["rotated", true], ["rotated", true]] and neg.get("ops") == [["rotated", false], ["rotated", false]]
	proof["schematics_rotate_keys"] = pos.keys() == ["schematic", "ops", "sign", "rotations"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsRotateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
