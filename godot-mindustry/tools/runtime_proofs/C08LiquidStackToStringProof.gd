extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LiquidStack.toString() (N2601):
	# LiquidStack.toString() (LiquidStack.java:74-78):
	#     public String toString(){
	#         return "LiquidStack{" +
	#         "liquid=" + liquid +
	#         ", amount=" + amount +
	#         '}';
	#     }
	# The liquid prints through Liquid.toString() =
	# localizedName (Liquid.java:184-186, ported in
	# N2584), so the frame carries the precomputed
	# localized name plus the float amount -- the
	# proof drives the function with synthetic frames
	# (no live game state) and pins every branch.
	# TRAP (float rendering): Java Float.toString and
	# GD str(float) diverge at extreme magnitudes
	# (scientific notation thresholds and format), so
	# this proof pins ONLY ordinary values where both
	# agree -- never an extreme magnitude.

	# One and a half renders as 1.5 on both sides.
	proof["to_string_water_one_point_five"] = registry_state.source_liquid_stack_to_string_state("Water", 1.5).get("to_string") == "LiquidStack{liquid=Water, amount=1.5}"

	# A whole float keeps the trailing .0 on both
	# sides (Float.toString(2.0) is "2.0", and GD
	# str(2.0) is "2.0").
	proof["to_string_amount_two_renders_point_zero"] = registry_state.source_liquid_stack_to_string_state("Oil", 2.0).get("to_string") == "LiquidStack{liquid=Oil, amount=2.0}"

	# A quarter renders as 0.25.
	proof["to_string_amount_quarter"] = registry_state.source_liquid_stack_to_string_state("Slag", 0.25).get("to_string") == "LiquidStack{liquid=Slag, amount=0.25}"

	# A half renders as 0.5.
	proof["to_string_amount_half"] = registry_state.source_liquid_stack_to_string_state("Cryofluid", 0.5).get("to_string") == "LiquidStack{liquid=Cryofluid, amount=0.5}"

	# The result is a real String (Dictionary
	# equality is type-strict, so check the type).
	proof["to_string_result_is_string"] = typeof(registry_state.source_liquid_stack_to_string_state("Water", 1.5).get("to_string")) == TYPE_STRING

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = registry_state.source_liquid_stack_to_string_state("Water", 1.5)
	proof["to_string_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("to_string")

	# Repeated calls with the same input agree.
	proof["to_string_stateless_across_calls"] = registry_state.source_liquid_stack_to_string_state("Water", 1.5) == one_key_result

	# A larger ordinary amount stays in plain decimal
	# notation on both sides (no scientific notation).
	proof["to_string_large_ordinary_amount"] = registry_state.source_liquid_stack_to_string_state("Water", 1234.5).get("to_string") == "LiquidStack{liquid=Water, amount=1234.5}"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LiquidStackToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
