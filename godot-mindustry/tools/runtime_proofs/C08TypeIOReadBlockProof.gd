extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readBlock(Reads) (N2622):
	# TypeIO.java:468-471:
	# public static Block readBlock(Reads read){
	# short id = read.s();
	# return id == -1 ? null : content.block(id);
	# Frame: the GD function receives the values
	# the Java Reads stream would have produced,
	# already read -- there is no stream in GD.

	var result: Dictionary = state.source_type_io_read_block_state(5, "copper-wall")
	proof["block_minus_one_is_null"] = state.source_type_io_read_block_state(-1, null).get("block") == null
	proof["block_value_is_name"] = result.get("block") == "copper-wall"
	proof["block_is_variant"] = typeof(result.get("block")) == TYPE_STRING
	proof["block_returns_one_key_envelope"] = result.size() == 1 and result.has("block")
	proof["block_result_has_block_key"] = result.has("block")
	var again: Dictionary = state.source_type_io_read_block_state(5, "copper-wall")
	proof["block_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_block_state(5, "copper-wall")
	proof["block_stateless_across_calls"] = third == result
	proof["block_zero_is_name"] = state.source_type_io_read_block_state(0, "air").get("block") == "air"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadBlockProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
