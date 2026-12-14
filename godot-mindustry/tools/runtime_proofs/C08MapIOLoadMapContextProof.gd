extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ctx: Dictionary = {"kind": "world"}
	var r: Dictionary = state.source_map_io_load_map_context_state("maps/x.msav", ctx)
	var ops: Array = r.get("ops", [])
	proof["load_context_op_kind"] = ops.size() == 1 and ops[0].get("op") == "save_io_load"
	proof["load_context_file_verbatim"] = ops[0].get("file") == "maps/x.msav"
	proof["load_context_identity"] = is_same(ops[0].get("context"), ctx)
	var null_ctx: Dictionary = state.source_map_io_load_map_context_state("maps/x.msav", null)
	proof["load_context_null_context"] = null_ctx.get("ops", [])[0].get("context") == null
	proof["load_context_single_op"] = ops.size() == 1
	var empty: Dictionary = state.source_map_io_load_map_context_state("", ctx)
	proof["load_context_empty_file"] = empty.get("ops", [])[0].get("file") == ""
	proof["load_context_context_not_copied"] = ctx.size() == 1 and ctx.get("kind") == "world"
	var again: Dictionary = state.source_map_io_load_map_context_state("maps/x.msav", ctx)
	proof["load_context_deterministic"] = again.get("ops", [])[0].get("file") == "maps/x.msav" and is_same(again.get("ops", [])[0].get("context"), ctx)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapIOLoadMapContextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
