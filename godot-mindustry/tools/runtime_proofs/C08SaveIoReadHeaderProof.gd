extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SaveIO.readHeader(DataInput) (N2698): core/src/mindustry/io/SaveIO.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var good: Dictionary = state.source_save_io_read_header_state([77, 83, 65, 86])
	proof["msav_ok"] = good.get("ok") == true
	proof["msav_error_empty"] = good.get("error") == ""
	var bad: Dictionary = state.source_save_io_read_header_state([77, 83, 65, 87])
	proof["wrong_byte_not_ok"] = bad.get("ok") == false
	proof["error_message_exact"] = bad.get("error") == "Incorrect header! Expecting: [77, 83, 65, 86]; Actual: [77, 83, 65, 87]"
	proof["negative_byte_format"] = state.source_save_io_read_header_state([-1, 0, 65, 86]).get("error") == "Incorrect header! Expecting: [77, 83, 65, 86]; Actual: [-1, 0, 65, 86]"
	proof["short_bytes_not_ok"] = state.source_save_io_read_header_state([77, 83]).get("ok") == false
	proof["empty_bytes_format"] = state.source_save_io_read_header_state([]).get("error") == "Incorrect header! Expecting: [77, 83, 65, 86]; Actual: []"
	proof["ok_is_bool"] = typeof(good.get("ok")) == TYPE_BOOL

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIoReadHeaderProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
