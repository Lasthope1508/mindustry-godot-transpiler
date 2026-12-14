extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapIO.loadMap(Map) (N2761, research C8-37 SLOT-B4):
	# MapIO.java:65-67. Frame: delegate descriptor op -- SaveIO.load(Fi) sibling (research C8-37 SLOT-C1) is not yet ported, so GD emits a save_io_load descriptor op carrying map.file verbatim.

	var result: Dictionary = state.source_map_io_load_map_state("maps/demo.msav")
	var ops: Array = result.get("ops", [])
	proof["load_map_one_op"] = ops.size() == 1
	proof["load_map_op_name"] = ops.size() == 1 and ops[0].get("op") == "save_io_load"
	proof["load_map_file_carried"] = ops.size() == 1 and ops[0].get("file") == "maps/demo.msav"
	var empty_ops: Array = state.source_map_io_load_map_state("").get("ops", [])
	proof["load_map_empty_file_carried"] = empty_ops.size() == 1 and empty_ops[0].get("file") == ""
	proof["load_map_returns_one_key_envelope"] = result.size() == 1 and result.has("ops")
	proof["load_map_deterministic"] = state.source_map_io_load_map_state("maps/demo.msav") == result
	proof["load_map_stateless_across_calls"] = state.source_map_io_load_map_state("other.msav").get("ops", [])[0].get("file") == "other.msav" and result.get("ops", [])[0].get("file") == "maps/demo.msav"
	var again: Dictionary = state.source_map_io_load_map_state("maps/demo.msav")
	proof["load_map_ops_fresh_each_call"] = not is_same(again.get("ops"), result.get("ops"))

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapIOLoadMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
