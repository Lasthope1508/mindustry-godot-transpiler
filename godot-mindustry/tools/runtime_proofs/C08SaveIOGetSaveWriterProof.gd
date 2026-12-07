extends Node

const save_io_state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SaveIO.getSaveWriter() (N2606):
	# SaveIO.getSaveWriter() (SaveIO.java:31-33):
	#     public static SaveVersion getSaveWriter(){
	#         return versionArray.peek();
	#     }
	# versionArray (SaveIO.java:23) holds
	# Save1..Save13, so peek() is version 13.
	# The proof calls the pure function with the
	# latest version number precomputed and pins
	# the version int in a one-key envelope.
	# TRAP (int, not bool): the result is a real
	# int -- typeof checks only, never compare an
	# int against a bool.

	# The value is exactly the latest version number.
	var result: Dictionary = save_io_state.source_save_io_get_save_writer_state(13)
	proof["save_writer_returns_version"] = result.get("save_writer") == 13

	# The result is a real int.
	proof["save_writer_result_is_int"] = typeof(result.get("save_writer")) == TYPE_INT

	# The result is an int, never a bool.
	proof["save_writer_is_int_not_bool"] = typeof(result.get("save_writer")) != TYPE_BOOL

	# The result carries exactly the one envelope key.
	proof["save_writer_returns_one_key_envelope"] = result.size() == 1 and result.has("save_writer")

	# The result carries the save_writer key.
	proof["save_writer_result_has_save_writer_key"] = result.has("save_writer")

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = save_io_state.source_save_io_get_save_writer_state(13)
	proof["save_writer_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = save_io_state.source_save_io_get_save_writer_state(13)
	proof["save_writer_stateless_across_calls"] = third == result

	# The value is never null.
	proof["save_writer_not_null"] = result.get("save_writer") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIOGetSaveWriterProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
