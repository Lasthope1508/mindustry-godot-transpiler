extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnitType.isHidden() (N2583):
	# UnitType.isHidden() (UnitType.java:783-785):
	#     @Override
	#     public boolean isHidden(){
	#         return hidden;
	#     }
	# A pure field accessor into the `hidden` field
	# (UnitType.java:237, `hidden = false,` in the
	# boolean field list), passed in as a precomputed
	# bool input and returned unchanged. The proof
	# drives the function with synthetic frames (no
	# live game state) and pins every branch.
	# TRAP (bool, not int): Dictionary equality in
	# Godot 4 is type-strict -- the value is a real
	# bool, not int 0/1. TRAP (no hidden state):
	# the pure function keeps no state between
	# calls. TRAP (not hard-coded): different
	# inputs must give different outputs. This
	# slice ports ONLY isHidden: it does not touch
	# getContentType() (N2581, same file) or
	# supportsEnv(int) (a REAL twin of N1631, twin-
	# pending) or needsBodyOutline() (a spare).

	# A hidden unit type returns true.
	var result_true: Dictionary = registry_state.source_unit_type_is_hidden_state(true)
	proof["is_hidden_true_returns_true"] = result_true.get("is_hidden") == true

	# A non-hidden unit type returns false.
	var result_false: Dictionary = registry_state.source_unit_type_is_hidden_state(false)
	proof["is_hidden_false_returns_false"] = result_false.get("is_hidden") == false

	# The value is a real bool in both cases, not
	# int 0/1 (Dictionary equality is type-strict).
	proof["is_hidden_returns_bool_not_int"] = typeof(result_true.get("is_hidden")) == TYPE_BOOL and typeof(result_false.get("is_hidden")) == TYPE_BOOL

	# Different inputs give different outputs.
	proof["is_hidden_different_inputs_differ"] = result_true.get("is_hidden") != result_false.get("is_hidden")

	# Repeated calls with the same input agree.
	var again: Dictionary = registry_state.source_unit_type_is_hidden_state(true)
	proof["is_hidden_stateless_across_calls"] = again == result_true

	# The output tracks the input across calls: a
	# third call with true agrees with the first
	# true call and differs from the false call --
	# the function does not stick at its first
	# value.
	var third: Dictionary = registry_state.source_unit_type_is_hidden_state(true)
	proof["is_hidden_input_not_hardcoded"] = third == result_true and third != result_false

	# The result is a one-key envelope in both cases.
	proof["is_hidden_returns_one_key_envelope"] = result_true.size() == 1 and result_true.has("is_hidden") and result_false.size() == 1 and result_false.has("is_hidden")

	# The output matches the input exactly, both ways.
	proof["is_hidden_matches_input_exactly"] = result_true.get("is_hidden") == true and result_false.get("is_hidden") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeIsHiddenProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
