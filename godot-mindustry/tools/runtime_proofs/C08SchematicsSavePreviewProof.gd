extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var schematic: Dictionary = {"name": "demo"}
	var result: Dictionary = state.source_schematics_save_preview_state(schematic, 64, 32, "prev/demo.png", false)
	var ops: Array = result.get("ops", [])
	var names: Array = []
	for op in ops:
		names.append(op.get("op"))
	proof["save_preview_ops_order"] = names == ["get_buffer", "draw_flush", "buffer_begin", "get_frame_buffer_pixmap", "write_png", "buffer_end"]
	proof["save_preview_pixmap_rect"] = ops[3].get("x") == 0 and ops[3].get("y") == 0 and ops[3].get("width") == 64 and ops[3].get("height") == 32
	proof["save_preview_write_png_file"] = ops[4].get("file") == "prev/demo.png" and result.get("file") == "prev/demo.png"
	proof["save_preview_buffer_end_last"] = names[names.size() - 1] == "buffer_end"
	proof["save_preview_success_no_throw"] = result.get("throws") == false
	var failed: Dictionary = state.source_schematics_save_preview_state(schematic, 64, 32, "prev/demo.png", true)
	var failed_names: Array = []
	for op in failed.get("ops", []):
		failed_names.append(op.get("op"))
	proof["save_preview_throw_skips_end"] = not failed_names.has("buffer_end") and failed_names.size() == 5
	proof["save_preview_throw_flag"] = failed.get("throws") == true
	proof["save_preview_deterministic"] = state.source_schematics_save_preview_state(schematic, 64, 32, "prev/demo.png", false) == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsSavePreviewProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
