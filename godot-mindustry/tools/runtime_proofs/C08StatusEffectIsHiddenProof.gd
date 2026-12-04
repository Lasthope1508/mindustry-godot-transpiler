extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- StatusEffect.isHidden() (N2583):
	# StatusEffect.isHidden() (StatusEffect.java:93-95):
	#     @Override
	#     public boolean isHidden(){
	#         return localizedName.equals(name) || !show;
	#     }
	# The equality of localizedName and name is a
	# precomputed bool input (String.equals compares
	# by value; the frame does not carry the two
	# strings) and `show` (StatusEffect.java:53,
	# default true) is a precomputed bool input. The
	# proof drives the function with synthetic frames
	# (no live game state) and pins the full truth
	# table of the OR.
	# TRAP (bool, not int): Dictionary equality in
	# Godot 4 is type-strict -- the value is a real
	# bool, not int 0/1. TRAP (localization is NOT
	# modelled): this slice ports ONLY the
	# precomputed equality plus `show`; the bundle
	# localization mechanism belongs to a later
	# slice (deferred N2492). This slice ports ONLY
	# isHidden: it does not touch getContentType()
	# (N2581, same file) or toString() (a spare for
	# C8-21 SLOT-B).

	# Equal name, shown: the OR is true.
	var equal_shown: Dictionary = registry_state.source_status_effect_is_hidden_state(true, true)
	proof["is_hidden_equal_name_returns_true"] = equal_shown.get("is_hidden") == true

	# Unequal name, shown: both OR operands are
	# false, so the result is false.
	var unequal_shown: Dictionary = registry_state.source_status_effect_is_hidden_state(false, true)
	proof["is_hidden_unequal_shown_returns_false"] = unequal_shown.get("is_hidden") == false

	# Unequal name, unshown: !show is true, so the
	# OR is true.
	var unequal_unshown: Dictionary = registry_state.source_status_effect_is_hidden_state(false, false)
	proof["is_hidden_unequal_unshown_returns_true"] = unequal_unshown.get("is_hidden") == true

	# Equal name, unshown: the equality alone makes
	# the OR true.
	var equal_unshown: Dictionary = registry_state.source_status_effect_is_hidden_state(true, false)
	proof["is_hidden_equal_unshown_returns_true"] = equal_unshown.get("is_hidden") == true

	# Every value is a real bool, not int 0/1
	# (Dictionary equality is type-strict).
	proof["is_hidden_returns_bool_not_int"] = typeof(equal_shown.get("is_hidden")) == TYPE_BOOL and typeof(unequal_shown.get("is_hidden")) == TYPE_BOOL and typeof(unequal_unshown.get("is_hidden")) == TYPE_BOOL and typeof(equal_unshown.get("is_hidden")) == TYPE_BOOL

	# Every result is a one-key envelope.
	proof["is_hidden_returns_one_key_envelope"] = equal_shown.size() == 1 and equal_shown.has("is_hidden") and unequal_shown.size() == 1 and unequal_shown.has("is_hidden") and unequal_unshown.size() == 1 and unequal_unshown.has("is_hidden") and equal_unshown.size() == 1 and equal_unshown.has("is_hidden")

	# With an unequal name, `show` drives the
	# output: shown -> false, unshown -> true.
	proof["is_hidden_show_drives_output"] = unequal_shown.get("is_hidden") != unequal_unshown.get("is_hidden")

	# With show on, the equality drives the output:
	# equal -> true, unequal -> false.
	proof["is_hidden_equality_drives_output"] = equal_shown.get("is_hidden") != unequal_shown.get("is_hidden")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StatusEffectIsHiddenProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
