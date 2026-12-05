extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Liquid.canExtinguish() (N2587):
	# Liquid.canExtinguish() (Liquid.java:115-117):
	#     public boolean canExtinguish(){
	#         return flammability < 0.1f && temperature <= 0.5f;
	#     }
	# A pure predicate on two precomputed floats:
	# the liquid can extinguish fire exactly when
	# its flammability is below 0.1 and its
	# temperature is at most 0.5. The frame
	# carries both fields (flammability
	# Liquid.java:38, temperature Liquid.java:40,
	# default 0.5f) as real floats -- never the
	# live Liquid. The proof drives the function
	# with synthetic frames (no live game state)
	# and pins the 4-combination truth table of
	# the two precomputed floats plus the boundary
	# edge of each threshold.
	# TRAP (two different thresholds): flammability
	# uses strict `< 0.1f` while temperature uses
	# `<= 0.5f` -- at exactly 0.1 flammability the
	# result is false, at exactly 0.5 temperature
	# the result is true.
	# TRAP (float32): Java compares float32 values,
	# GD compares doubles -- the proof pins values
	# away from the ULP gap between the 0.1 double
	# and 0.1f (0.099 / 0.101, never a value
	# between them).

	# Both low: can extinguish.
	proof["can_extinguish_both_low"] = registry_state.source_liquid_can_extinguish_state(0.05, 0.25).get("can_extinguish") == true

	# Flammability just below 0.1, temperature at
	# the 0.5 edge: can extinguish.
	proof["can_extinguish_flam_below_boundary"] = registry_state.source_liquid_can_extinguish_state(0.099, 0.5).get("can_extinguish") == true

	# Flammability exactly 0.1: strict `<` fails --
	# cannot extinguish, even at room temperature.
	proof["can_extinguish_flam_at_boundary"] = registry_state.source_liquid_can_extinguish_state(0.1, 0.5).get("can_extinguish") == false

	# Flammability just above 0.1: cannot
	# extinguish.
	proof["can_extinguish_flam_above_boundary"] = registry_state.source_liquid_can_extinguish_state(0.101, 0.5).get("can_extinguish") == false

	# Temperature exactly 0.5: `<=` holds -- can
	# extinguish.
	proof["can_extinguish_temp_at_boundary"] = registry_state.source_liquid_can_extinguish_state(0.05, 0.5).get("can_extinguish") == true

	# Temperature just above 0.5: cannot
	# extinguish.
	proof["can_extinguish_temp_above_boundary"] = registry_state.source_liquid_can_extinguish_state(0.05, 0.51).get("can_extinguish") == false

	# Flammability high, temperature low: cannot
	# extinguish.
	proof["can_extinguish_flam_high"] = registry_state.source_liquid_can_extinguish_state(0.2, 0.25).get("can_extinguish") == false

	# Both high: cannot extinguish.
	proof["can_extinguish_both_high"] = registry_state.source_liquid_can_extinguish_state(0.2, 0.6).get("can_extinguish") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LiquidCanExtinguishProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
