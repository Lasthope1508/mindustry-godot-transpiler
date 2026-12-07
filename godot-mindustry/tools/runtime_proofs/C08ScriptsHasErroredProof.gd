extends Node

const scripts_state := preload("res://src/game/SourceScriptsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Scripts.hasErrored() (N2610):
	# Scripts.hasErrored() (Scripts.java:40-42):
	#     public boolean hasErrored(){
	#         return errored;
	#     }
	# The errored field (Scripts.java:21) is the
	# precomputed frame input; the GD function
	# returns it in a one-key envelope.
	# TRAP (bool, not int): the result is a real
	# bool -- typeof checks only, never compare a
	# bool against an int.

	# The true branch returns true.
	var errored: Dictionary = scripts_state.source_scripts_has_errored_state(true)
	proof["has_errored_returns_true_when_errored"] = errored.get("has_errored") == true

	# The false branch returns false.
	var clean: Dictionary = scripts_state.source_scripts_has_errored_state(false)
	proof["has_errored_returns_false_when_not_errored"] = clean.get("has_errored") == false

	# The result is a real bool.
	proof["has_errored_result_is_bool"] = typeof(errored.get("has_errored")) == TYPE_BOOL

	# The result is a bool, never an int.
	proof["has_errored_is_bool_not_int"] = typeof(errored.get("has_errored")) != TYPE_INT

	# The result carries exactly the one envelope key.
	proof["has_errored_returns_one_key_envelope"] = errored.size() == 1 and errored.has("has_errored")

	# The result carries the has_errored key.
	proof["has_errored_result_has_has_errored_key"] = errored.has("has_errored")

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = scripts_state.source_scripts_has_errored_state(true)
	proof["has_errored_deterministic"] = again == errored

	# The value is never null.
	proof["has_errored_not_null"] = errored.get("has_errored") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ScriptsHasErroredProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
