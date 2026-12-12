extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_save_io_write_state("saves/1.msav", false, "")
	var o: Dictionary = r1.get("options")
	proof["default_options"] = o.get("embed_assets") == false and o.get("extra_tags") == null
	proof["options_default_flag"] = r1.get("options_default") == true
	var r2: Dictionary = state.source_save_io_write_options_state("saves/1.msav", {"embed_assets": false, "extra_tags": null}, false, "")
	proof["matches_options_variant"] = r1.get("stream_kind") == r2.get("stream_kind") and r1.get("buffer_size") == r2.get("buffer_size") and r1.get("delegate") == r2.get("delegate") and r1.get("file") == r2.get("file")
	proof["stream_kind"] = r1.get("stream_kind") == "FastDeflaterOutputStream" and r1.get("append") == false
	proof["buffer_size_8192"] = r1.get("buffer_size") == 8192
	proof["file_echoed"] = r1.get("file") == "saves/1.msav"
	var r3: Dictionary = state.source_save_io_write_state("saves/1.msav", true, "disk full")
	proof["throw_passthrough"] = r3.get("throws") == true and r3.get("error") == "disk full"
	proof["success_no_error"] = r1.get("throws") == false and r1.get("error") == ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIOWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
