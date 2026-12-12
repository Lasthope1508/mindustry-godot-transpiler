extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_save_io_is_save_valid_stream_state(false)
	proof["valid_when_no_throw"] = r1.get("valid") == true
	var r2: Dictionary = state.source_save_io_is_save_valid_stream_state(true)
	proof["invalid_when_throws"] = r2.get("valid") == false
	proof["caught_flag_set"] = r2.get("caught_throwable") == true
	proof["caught_flag_clear"] = r1.get("caught_throwable") == false
	proof["meta_always_checked"] = r1.get("meta_checked") == true and r2.get("meta_checked") == true
	var f1: Dictionary = state.source_save_io_is_save_file_valid_state("saves/1.msav", true)
	proof["matches_file_variant"] = f1.get("valid") == r2.get("valid")
	var r3: Dictionary = state.source_save_io_is_save_valid_stream_state(false)
	proof["deterministic_repeat"] = r3.get("valid") == r1.get("valid") and r3.get("caught_throwable") == r1.get("caught_throwable")
	proof["valid_is_bool"] = typeof(r1.get("valid")) == TYPE_BOOL and typeof(r2.get("valid")) == TYPE_BOOL

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIOIsSaveValidStreamProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
