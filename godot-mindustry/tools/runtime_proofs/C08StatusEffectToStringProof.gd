extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- StatusEffect.toString() (N2584):
	# StatusEffect.toString() (StatusEffect.java:244-246):
	#     public String toString(){
	#         return localizedName;
	#     }
	# A pure accessor into the `localizedName` field
	# (inherited from UnlockableContent,
	# UnlockableContent.java:30, `public String
	# localizedName;`), passed in as a precomputed
	# String input and returned unchanged. The proof
	# drives the function with synthetic frames (no
	# live game state) and pins every branch.
	# TRAP (String, not int): Dictionary equality in
	# Godot 4 is type-strict -- the value is a real
	# String, not int. TRAP (name never read): the
	# body never reads the `name` field, so any
	# input -- empty, equal to name, different from
	# name -- is returned unchanged. TRAP (no
	# localization model): the bundle lookup that
	# fills localizedName is NOT modeled here. This
	# slice ports ONLY toString: it does not touch
	# getContentType() (N2581, same file) or
	# isHidden() (N2583, same file).

	# The empty string in gives the empty string out.
	var result_empty: Dictionary = registry_state.source_status_effect_to_string_state("")
	proof["to_string_empty_returns_empty"] = result_empty.get("to_string") == ""

	# The internal name in gives the name out
	# (burning is a real status effect:
	# StatusEffects.burning, name "burning").
	var result_name: Dictionary = registry_state.source_status_effect_to_string_state("burning")
	proof["to_string_name_returns_name"] = result_name.get("to_string") == "burning"

	# A different localized name in gives it out
	# unchanged ("Burning" is the bundle-localized
	# display name of burning).
	var result_other: Dictionary = registry_state.source_status_effect_to_string_state("Burning")
	proof["to_string_other_returns_other"] = result_other.get("to_string") == "Burning"

	# The value is a real String in all cases, not
	# int (Dictionary equality is type-strict).
	proof["to_string_returns_string_not_int"] = typeof(result_empty.get("to_string")) == TYPE_STRING and typeof(result_name.get("to_string")) == TYPE_STRING and typeof(result_other.get("to_string")) == TYPE_STRING

	# Different inputs give different outputs.
	proof["to_string_different_inputs_differ"] = result_name.get("to_string") != result_other.get("to_string")

	# Repeated calls with the same input agree.
	var again: Dictionary = registry_state.source_status_effect_to_string_state("Burning")
	proof["to_string_stateless_across_calls"] = again == result_other

	# The output tracks the input across calls: a
	# third call with "Burning" agrees with the first
	# "Burning" call and differs from the "burning"
	# call -- the function does not stick at its
	# first value.
	var third: Dictionary = registry_state.source_status_effect_to_string_state("Burning")
	proof["to_string_input_not_hardcoded"] = third == result_other and third != result_name

	# The result is a one-key envelope in all cases.
	proof["to_string_returns_one_key_envelope"] = result_empty.size() == 1 and result_empty.has("to_string") and result_name.size() == 1 and result_name.has("to_string") and result_other.size() == 1 and result_other.has("to_string")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StatusEffectToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
