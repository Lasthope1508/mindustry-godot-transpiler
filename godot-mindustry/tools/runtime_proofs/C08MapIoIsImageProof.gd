extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapIO.isImage(Fi) (N2698): core/src/mindustry/io/MapIO.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var png: Array = [0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A]
	proof["png_header_true"] = state.source_map_io_is_image_state(png, false).get("is_image") == true
	proof["wrong_byte_false"] = state.source_map_io_is_image_state([0x89, 0x50, 0x4E, 0x48, 0x0D, 0x0A, 0x1A, 0x0A], false).get("is_image") == false
	proof["short_file_false"] = state.source_map_io_is_image_state([0x89, 0x50, 0x4E], false).get("is_image") == false
	proof["empty_false"] = state.source_map_io_is_image_state([], false).get("is_image") == false
	proof["io_exception_false"] = state.source_map_io_is_image_state(png, true).get("is_image") == false
	proof["extra_bytes_ignored"] = state.source_map_io_is_image_state(png + [1, 2, 3], false).get("is_image") == true
	proof["last_byte_wrong_false"] = state.source_map_io_is_image_state([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0B], false).get("is_image") == false
	proof["result_is_bool"] = typeof(state.source_map_io_is_image_state(png, false).get("is_image")) == TYPE_BOOL

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapIoIsImageProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
