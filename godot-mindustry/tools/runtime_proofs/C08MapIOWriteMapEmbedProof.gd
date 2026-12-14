extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapIO.writeMap(Fi, Map, boolean) (N2761, research C8-37 SLOT-B4):
	# MapIO.java:54-63. Frame: SaveOptions descriptor {extra_tags: tags by identity, embed_assets: embed} + save_io_write descriptor op; IOException wrap -- a precomputed write-throws flag yields throws=true with the cause message, no ops.

	var tags: Dictionary = {"name": "demo"}
	var result: Dictionary = state.source_map_io_write_map_embed_state("maps/demo.msav", tags, true, false, "")
	proof["write_map_embed_flag_true"] = result.get("options", {}).get("embed_assets") == true
	proof["write_map_embed_flag_false"] = state.source_map_io_write_map_embed_state("f", tags, false, false, "").get("options", {}).get("embed_assets") == false
	proof["write_map_embed_extra_tags_identity"] = is_same(result.get("options", {}).get("extra_tags"), tags)
	var ops: Array = result.get("ops", [])
	proof["write_map_embed_ops_save_io_write"] = ops.size() == 1 and ops[0].get("op") == "save_io_write" and ops[0].get("file") == "maps/demo.msav"
	proof["write_map_embed_success_no_throw"] = result.get("throws") == false and result.get("message") == ""
	var failed: Dictionary = state.source_map_io_write_map_embed_state("f", tags, true, true, "java.lang.RuntimeException: boom")
	proof["write_map_embed_throw_wrapped"] = failed.get("throws") == true and failed.get("options", {"x": 1}).is_empty()
	proof["write_map_embed_throw_message"] = failed.get("message") == "java.lang.RuntimeException: boom"
	proof["write_map_embed_throw_no_ops"] = failed.get("ops", [1]).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapIOWriteMapEmbedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
