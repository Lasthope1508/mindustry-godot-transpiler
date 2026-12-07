extends Node

const save_io_state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SaveIO.getVersion() (N2606):
	# SaveIO.getVersion() (SaveIO.java:182-184):
	#     public static SaveVersion getVersion(){
	#         return versionArray.peek();
	#     }
	# The body is identical to getSaveWriter()
	# but this is a DIFFERENT method (the C8-26
	# draft finding (3)): NOT a twin, so the
	# proof drives its own GD function with the
	# latest version number precomputed and pins
	# the version int in a one-key envelope.
	# TRAP (int, not bool): the result is a real
	# int -- typeof checks only, never compare an
	# int against a bool.

	# The value is exactly the latest version number.
	var result: Dictionary = save_io_state.source_save_io_get_version_state(13)
	proof["version_returns_version"] = result.get("version") == 13

	# The result is a real int.
	proof["version_result_is_int"] = typeof(result.get("version")) == TYPE_INT

	# The result is an int, never a bool.
	proof["version_is_int_not_bool"] = typeof(result.get("version")) != TYPE_BOOL

	# The result carries exactly the one envelope key.
	proof["version_returns_one_key_envelope"] = result.size() == 1 and result.has("version")

	# The result carries the version key.
	proof["version_result_has_version_key"] = result.has("version")

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = save_io_state.source_save_io_get_version_state(13)
	proof["version_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = save_io_state.source_save_io_get_version_state(13)
	proof["version_stateless_across_calls"] = third == result

	# The value is never null.
	proof["version_not_null"] = result.get("version") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveIOGetVersionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
