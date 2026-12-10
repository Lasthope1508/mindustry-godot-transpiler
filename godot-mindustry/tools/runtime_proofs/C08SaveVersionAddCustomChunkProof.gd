extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SaveVersion.addCustomChunk(String, CustomChunk) (N2684): core/src/mindustry/io/SaveVersion.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var base: Dictionary = {"existing": "chunk_a"}
	var result: Dictionary = state.source_save_version_add_custom_chunk_state(base, "mod_chunk", "chunk_b")
	proof["add_custom_chunk_registered"] = result.get("custom_chunks", {}).get("mod_chunk") == "chunk_b"
	var overwritten: Dictionary = state.source_save_version_add_custom_chunk_state(base, "existing", "chunk_c")
	proof["add_custom_chunk_overwrite"] = overwritten.get("custom_chunks", {}).get("existing") == "chunk_c"
	proof["add_custom_chunk_size_kept_on_overwrite"] = overwritten.get("custom_chunks", {}).size() == 1
	proof["add_custom_chunk_input_unmutated"] = base.size() == 1 and base.get("existing") == "chunk_a"
	var null_chunk: Dictionary = state.source_save_version_add_custom_chunk_state(base, "null_chunk", null)
	proof["add_custom_chunk_null_chunk_stored"] = null_chunk.get("custom_chunks", {}).has("null_chunk") and null_chunk.get("custom_chunks", {}).get("null_chunk") == null
	proof["add_custom_chunk_other_entries_kept"] = result.get("custom_chunks", {}).get("existing") == "chunk_a"
	proof["add_custom_chunk_empty_map"] = state.source_save_version_add_custom_chunk_state({}, "only", "chunk_d").get("custom_chunks", {}).size() == 1
	proof["add_custom_chunk_one_key_envelope"] = result.size() == 1 and result.has("custom_chunks")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionAddCustomChunkProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
