extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var bytes := PackedByteArray([109, 115, 99, 104, 0, 64, 9, 9])
	var result: Dictionary = state.source_schematics_write_base64_state(bytes, false, "")
	proof["write_base64_prefix"] = str(result.get("base64")).begins_with("bXNjaAB")
	proof["write_base64_exact"] = result.get("base64") == "bXNjaABACQk="
	var op_names: Array = []
	for op in result.get("ops", []):
		op_names.append(op.get("op"))
	proof["write_base64_ops_order"] = op_names == ["out_reset", "write"]
	proof["write_base64_success_no_throw"] = result.get("throws") == false and result.get("message") == ""
	proof["write_base64_empty_bytes"] = state.source_schematics_write_base64_state(PackedByteArray(), false, "").get("base64") == ""
	var failed: Dictionary = state.source_schematics_write_base64_state(bytes, true, "java.io.IOException: disk full")
	proof["write_base64_throw_flag"] = failed.get("throws") == true
	proof["write_base64_throw_message"] = failed.get("message") == "java.lang.RuntimeException: java.io.IOException: disk full"
	proof["write_base64_throw_empty_result"] = failed.get("base64") == ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsWriteBase64Proof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
