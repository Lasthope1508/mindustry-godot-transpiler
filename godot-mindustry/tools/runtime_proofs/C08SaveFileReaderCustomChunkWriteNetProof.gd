extends Node

const save_io_state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SaveFileReader.CustomChunk.writeNet() (N2628):
	#         default boolean writeNet(){
	#             return true;
	#         }

	# TRAP: the frame carries precomputed values only -- no live object is read.

	# The value is exactly the constant true.
	var result: Dictionary = save_io_state.source_save_file_reader_custom_chunk_write_net_state()
	proof["write_net_returns_true"] = result.get("write_net") == true

	# The result is a real bool.
	proof["write_net_result_is_bool"] = typeof(result.get("write_net")) == TYPE_BOOL

	# The result is a bool, never an int.
	proof["write_net_is_bool_not_int"] = typeof(result.get("write_net")) != TYPE_INT

	# The result carries exactly the one envelope key.
	proof["write_net_returns_one_key_envelope"] = result.size() == 1 and result.has("write_net")

	# The result carries the write_net key.
	proof["write_net_result_has_write_net_key"] = result.has("write_net")

	# The function reads no state, so repeated calls agree exactly.
	var again: Dictionary = save_io_state.source_save_file_reader_custom_chunk_write_net_state()
	proof["write_net_deterministic"] = again == result

	# A further call agrees as well -- the function keeps no state between calls.
	var third: Dictionary = save_io_state.source_save_file_reader_custom_chunk_write_net_state()
	proof["write_net_stateless_across_calls"] = third == result

	# The value is never null.
	proof["write_net_not_null"] = result.get("write_net") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveFileReaderCustomChunkWriteNetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
