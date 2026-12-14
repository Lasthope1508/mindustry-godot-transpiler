extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var read_result: Dictionary = {"name": "demo"}
	var result: Dictionary = state.source_schematics_read_base64_state("  bXNjaABACQk=\n", read_result, false, "")
	proof["read_base64_trim_decode"] = result.get("decoded_bytes") == [109, 115, 99, 104, 0, 64, 9, 9]
	proof["read_base64_result_identity"] = is_same(result.get("schematic"), read_result)
	var written: Dictionary = state.source_schematics_write_base64_state(PackedByteArray([109, 115, 99, 104, 0, 64, 9, 9]), false, "")
	var round_trip: Dictionary = state.source_schematics_read_base64_state(written.get("base64"), read_result, false, "")
	proof["read_base64_round_trip"] = round_trip.get("decoded_bytes") == [109, 115, 99, 104, 0, 64, 9, 9]
	proof["read_base64_success_no_throw"] = result.get("throws") == false and result.get("message") == ""
	var failed: Dictionary = state.source_schematics_read_base64_state("bXNjaABACQk=", read_result, true, "java.io.IOException: bad header")
	proof["read_base64_throw_flag"] = failed.get("throws") == true
	proof["read_base64_throw_message"] = failed.get("message") == "java.lang.RuntimeException: java.io.IOException: bad header"
	proof["read_base64_throw_empty_result"] = failed.get("schematic", {"x": 1}).is_empty()
	proof["read_base64_deterministic"] = state.source_schematics_read_base64_state("  bXNjaABACQk=\n", read_result, false, "") == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsReadBase64Proof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
