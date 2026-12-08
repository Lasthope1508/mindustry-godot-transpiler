extends Node

const game_service_state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SStat.get() (N2628):
	#     public int get(){
	#         return service.getStat(name(), 0);
	#     }

	# TRAP: the frame carries precomputed values only -- no live object is read.

	# The resolved value passes through.
	proof["sstat_get_returns_value"] = game_service_state.source_sstat_get_state(42).get("value") == 42

	# Zero is a valid stat value.
	proof["sstat_get_returns_zero"] = game_service_state.source_sstat_get_state(0).get("value") == 0

	# A negative value passes through unchanged.
	proof["sstat_get_returns_negative"] = game_service_state.source_sstat_get_state(-7).get("value") == -7

	# The result is a real int.
	var result: Dictionary = game_service_state.source_sstat_get_state(42)
	proof["sstat_get_result_is_int"] = typeof(result.get("value")) == TYPE_INT

	# The result carries exactly the one envelope key.
	proof["sstat_get_returns_one_key_envelope"] = result.size() == 1 and result.has("value")

	# The result carries the value key.
	proof["sstat_get_result_has_value_key"] = result.has("value")

	# The function is deterministic.
	proof["sstat_get_deterministic"] = game_service_state.source_sstat_get_state(42) == result

	# The value is never null.
	proof["sstat_get_not_null"] = result.get("value") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SStatGetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
