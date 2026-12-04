extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SectorPreset.isHidden() (N2583):
	# SectorPreset.isHidden() (SectorPreset.java:123-125):
	#     @Override
	#     public boolean isHidden(){
	#         return description == null;
	#     }
	# The `description` field is @Nullable, inherited
	# from UnlockableContent (UnlockableContent.java:32);
	# its presence is a precomputed bool input -- the
	# frame models the PRESENCE of the description,
	# not its string content. The proof drives the
	# function with synthetic frames (no live game
	# state) and pins both branches.
	# TRAP (bool, not int): Dictionary equality in
	# Godot 4 is type-strict -- the value is a real
	# bool, not int 0/1. TRAP (no hidden state):
	# the pure function keeps no state between
	# calls. TRAP (not hard-coded): different
	# inputs must give different outputs. This
	# slice ports ONLY isHidden: it does not touch
	# getContentType() (N2582, same file) or the
	# sector-preset loading path.

	# No description present: the preset is hidden.
	var absent: Dictionary = registry_state.source_sector_preset_is_hidden_state(false)
	proof["is_hidden_true_when_no_description"] = absent.get("is_hidden") == true

	# A description present: the preset is not hidden.
	var present: Dictionary = registry_state.source_sector_preset_is_hidden_state(true)
	proof["is_hidden_false_when_description_present"] = present.get("is_hidden") == false

	# The value is a real bool in both cases, not
	# int 0/1 (Dictionary equality is type-strict).
	proof["is_hidden_returns_bool_not_int"] = typeof(absent.get("is_hidden")) == TYPE_BOOL and typeof(present.get("is_hidden")) == TYPE_BOOL

	# Different inputs give different outputs.
	proof["is_hidden_different_inputs_differ"] = absent.get("is_hidden") != present.get("is_hidden")

	# Repeated calls with the same input agree.
	var again: Dictionary = registry_state.source_sector_preset_is_hidden_state(false)
	proof["is_hidden_stateless_across_calls"] = again == absent

	# The output tracks the input across calls: a
	# third call with a description present agrees
	# with the first present call and differs from
	# the absent call -- the function does not stick
	# at its first value.
	var third: Dictionary = registry_state.source_sector_preset_is_hidden_state(true)
	proof["is_hidden_input_not_hardcoded"] = third == present and third != absent

	# The result is a one-key envelope in both cases.
	proof["is_hidden_returns_one_key_envelope"] = absent.size() == 1 and absent.has("is_hidden") and present.size() == 1 and present.has("is_hidden")

	# The output negates the description presence
	# exactly: absent -> true, present -> false.
	proof["is_hidden_negates_description_presence"] = absent.get("is_hidden") == (not false) and present.get("is_hidden") == (not true)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorPresetIsHiddenProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
