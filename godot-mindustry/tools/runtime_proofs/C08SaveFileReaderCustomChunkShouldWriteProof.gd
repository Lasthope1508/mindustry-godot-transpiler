extends Node

const save_io_state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SaveFileReader.CustomChunk.shouldWrite() (N2628):
	#         default boolean shouldWrite(){
	#             return true;
	#         }

	# TRAP: the frame carries precomputed values only -- no live object is read.

	# The value is exactly the constant true.
	var result: Dictionary = save_io_state.source_save_file_reader_custom_chunk_should_write_state()
	proof["should_write_returns_true"] = result.get("should_write") == true

	# The result is a real bool.
	proof["should_write_result_is_bool"] = typeof(result.get("should_write")) == TYPE_BOOL

	# The result is a bool, never an int.
	proof["should_write_is_bool_not_int"] = typeof(result.get("should_write")) != TYPE_INT

	# The result carries exactly the one envelope key.
	proof["should_write_returns_one_key_envelope"] = result.size() == 1 and result.has("should_write")

	# The result carries the should_write key.
	proof["should_write_result_has_should_write_key"] = result.has("should_write")

	# The function reads no state, so repeated calls agree exactly.
	var again: Dictionary = save_io_state.source_save_file_reader_custom_chunk_should_write_state()
	proof["should_write_deterministic"] = again == result

	# A further call agrees as well -- the function keeps no state between calls.
	var third: Dictionary = save_io_state.source_save_file_reader_custom_chunk_should_write_state()
	proof["should_write_stateless_across_calls"] = third == result

	# The value is never null.
	proof["should_write_not_null"] = result.get("should_write") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveFileReaderCustomChunkShouldWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
