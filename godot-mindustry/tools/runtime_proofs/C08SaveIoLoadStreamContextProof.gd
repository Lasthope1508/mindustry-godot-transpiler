extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ok: Dictionary = state.source_save_io_load_stream_context_state(13, true, "ctx", true, "", "")
	proof["reset_header_version_ops"] = ok.get("ops")[0] == ["logic_reset"] and ok.get("ops")[1] == ["read_header"] and ok.get("ops")[2] == ["read_int", 13]
	proof["ver_read_and_event"] = ok.get("ops")[3] == ["ver_read", 13, "ctx"] and ok.get("ops")[4] == ["fire_save_load_event", true]
	proof["ok_completed"] = ok.get("completed") == true and ok.get("error") == "" and ok.get("generating") == false and ok.get("mapper_cleared") == true
	var unk: Dictionary = state.source_save_io_load_stream_context_state(99, false, "ctx", false, "", "")
	proof["unknown_version_message_exact"] = unk.get("cause") == "Unknown save version: 99. Are you trying to load a save from a newer version?"
	proof["unknown_wrapped_save_exception"] = unk.get("wrapped") == "SaveException" and unk.get("thrown") == true and unk.get("completed") == false
	var thr: Dictionary = state.source_save_io_load_stream_context_state(13, true, "ctx", false, "ver_read", "boom")
	proof["throw_finally_runs"] = thr.get("ops").has(["set_generating", false]) and thr.get("ops").has(["set_temporary_mapper", null]) and thr.get("mapper_cleared") == true
	proof["throw_stops_later_ops"] = not thr.get("ops").has(["fire_save_load_event", false]) and thr.get("cause") == "boom" and thr.get("wrapped") == "SaveException"
	proof["independent_calls"] = state.source_save_io_load_stream_context_state(1, true, null, false, "", "").get("version") == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIoLoadStreamContextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
