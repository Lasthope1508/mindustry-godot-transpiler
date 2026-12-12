extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var opts: Dictionary = {"embed_assets": true, "extra_tags": null}
	var r1: Dictionary = state.source_save_io_write_options_state("saves/1.msav", opts, false, "")
	proof["stream_kind"] = r1.get("stream_kind") == "FastDeflaterOutputStream"
	proof["append_false"] = r1.get("append") == false
	proof["buffer_size_8192"] = r1.get("buffer_size") == 8192
	proof["delegate_named"] = r1.get("delegate") == "write_stream_options"
	proof["options_identity"] = is_same(r1.get("options"), opts)
	proof["file_echoed"] = r1.get("file") == "saves/1.msav"
	var r2: Dictionary = state.source_save_io_write_options_state("saves/1.msav", opts, true, "disk full")
	proof["throw_passthrough"] = r2.get("throws") == true and r2.get("error") == "disk full"
	proof["success_no_error"] = r1.get("throws") == false and r1.get("error") == ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIOWriteOptionsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
