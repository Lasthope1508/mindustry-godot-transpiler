extends Node

const save_io_state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SaveIO.fileFor(int) (N2606):
	# SaveIO.fileFor(int) (SaveIO.java:110-112):
	#     public static Fi fileFor(int slot){
	#         return saveDirectory.child(slot + "." + Vars.saveExtension);
	#     }
	# Fi.child joins with "/" (the Map path trio
	# N2595 precedent) and Vars.saveExtension is
	# "msav" (Vars.java:256). The proof drives
	# the pure function with ("saves", 3, "msav")
	# and pins the joined path "saves/3.msav" as
	# a real string in a one-key envelope.

	# The value is exactly the joined path.
	var result: Dictionary = save_io_state.source_save_io_file_for_state("saves", 3, "msav")
	proof["file_for_joins_directory_slot_extension"] = result.get("file") == "saves/3.msav"

	# The result is a real string.
	proof["file_for_result_is_string"] = typeof(result.get("file")) == TYPE_STRING

	# The result is a string, never an int.
	proof["file_for_is_string_not_int"] = typeof(result.get("file")) != TYPE_INT

	# The result carries exactly the one envelope key.
	proof["file_for_returns_one_key_envelope"] = result.size() == 1 and result.has("file")

	# The result carries the file key.
	proof["file_for_result_has_file_key"] = result.has("file")

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = save_io_state.source_save_io_file_for_state("saves", 3, "msav")
	proof["file_for_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = save_io_state.source_save_io_file_for_state("saves", 3, "msav")
	proof["file_for_stateless_across_calls"] = third == result

	# The value is never null.
	proof["file_for_not_null"] = result.get("file") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIOFileForProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
