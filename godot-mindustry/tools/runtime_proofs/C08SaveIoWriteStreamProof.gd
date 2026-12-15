extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ok: Dictionary = state.source_save_io_write_stream_state({"embed_assets": false}, 13, "", "")
	proof["fire_first"] = ok.get("ops")[0] == ["fire_save_write_event"]
	proof["header_and_version_ops"] = ok.get("ops")[2] == ["write_header", [77, 83, 65, 86]] and ok.get("ops")[3] == ["write_int", 13]
	proof["ver_write_options"] = ok.get("ops")[4] == ["ver_write", {"embed_assets": false}]
	proof["ok_completed_closed"] = ok.get("completed") == true and ok.get("stream_closed") == true and ok.get("error") == ""
	var thr: Dictionary = state.source_save_io_write_stream_state({}, 13, "write_int", "boom")
	proof["throw_wrapped_runtime"] = thr.get("wrapped") == "RuntimeException" and thr.get("cause") == "boom" and thr.get("thrown") == true
	proof["throw_stops_later_ops"] = thr.get("ops").size() == 5 and thr.get("completed") == false
	proof["throw_still_closes"] = thr.get("ops")[4] == ["close_stream"] and thr.get("stream_closed") == true
	proof["independent_calls"] = state.source_save_io_write_stream_state({}, 1, "", "").get("version") == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIoWriteStreamProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
