extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapIO.writeMap(Fi, Map) (N2761, research C8-37 SLOT-B4):
	# MapIO.java:49-51. Frame: pure delegate -- GD calls the sibling map_io_write_map_embed_state with embed=true verbatim (writeMap(file, map, true)); file/tags/throw descriptor forwarded unchanged.

	var tags: Dictionary = {"name": "demo"}
	var result: Dictionary = state.source_map_io_write_map_state("maps/demo.msav", tags, false, "")
	var options: Dictionary = result.get("options", {})
	proof["write_map_embed_always_true"] = options.get("embed_assets") == true
	proof["write_map_extra_tags_identity"] = is_same(options.get("extra_tags"), tags)
	var ops: Array = result.get("ops", [])
	proof["write_map_ops_save_io_write"] = ops.size() == 1 and ops[0].get("op") == "save_io_write" and ops[0].get("file") == "maps/demo.msav"
	proof["write_map_success_no_throw"] = result.get("throws") == false and result.get("message") == ""
	var failed: Dictionary = state.source_map_io_write_map_state("f", tags, true, "java.io.IOException: disk full")
	proof["write_map_throw_wrapped"] = failed.get("throws") == true and failed.get("options", {"x": 1}).is_empty()
	proof["write_map_throw_message"] = failed.get("message") == "java.io.IOException: disk full"
	proof["write_map_throw_no_ops"] = failed.get("ops", [1]).is_empty()
	proof["write_map_deterministic"] = state.source_map_io_write_map_state("maps/demo.msav", tags, false, "") == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapIOWriteMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
