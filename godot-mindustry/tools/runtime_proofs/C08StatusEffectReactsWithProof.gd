extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- StatusEffect.reactsWith(StatusEffect) (N2629):
	# StatusEffect.reactsWith(StatusEffect) (StatusEffect.java:211-212):
	#     public boolean reactsWith(StatusEffect effect){
	#         return transitions.containsKey(effect);
	# The proof drives the pure function with
	# synthetic frames (no live tick, no game
	# state). The transitions map itself is
	# never carried in -- only its membership.

	# A registered transition reacts.
	proof["reacts_with_transition_present"] = registry_state.source_status_effect_reacts_with_state(true).get("reacts_with") == true

	# No registered transition does not react.
	proof["reacts_with_transition_absent"] = registry_state.source_status_effect_reacts_with_state(false).get("reacts_with") == false

	# The value is a real bool, not an int.
	var result: Dictionary = registry_state.source_status_effect_reacts_with_state(true)
	proof["reacts_with_returns_bool_not_int"] = typeof(result.get("reacts_with")) == TYPE_BOOL

	# The result carries exactly the one envelope key.
	proof["reacts_with_returns_one_key_envelope"] = result.size() == 1 and result.has("reacts_with")

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = registry_state.source_status_effect_reacts_with_state(true)
	proof["reacts_with_deterministic"] = again == result

	# Different inputs give different outputs -- no
	# cross-call state leaks.
	proof["reacts_with_stateless_across_calls"] = registry_state.source_status_effect_reacts_with_state(true).get("reacts_with") != registry_state.source_status_effect_reacts_with_state(false).get("reacts_with")

	# The result carries the reacts_with key.
	proof["reacts_with_result_has_key"] = result.has("reacts_with")

	# The true case is a real bool type.
	proof["reacts_with_true_type_is_bool"] = typeof(registry_state.source_status_effect_reacts_with_state(true).get("reacts_with")) == TYPE_BOOL

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StatusEffectReactsWithProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
