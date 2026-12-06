extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Category.prev() (N2599):
	# Category.prev() (Category.java:27-29):
	#     public Category prev(){
	#         return all[(ordinal() - 1 + all.length) % all.length];
	#     }
	# A pure enum step-back over exactly 10 values
	# in declaration order (Category.java:4-22):
	# turret=0, production=1, distribution=2,
	# liquid=3, power=4, defense=5, crafting=6,
	# units=7, effect=8, logic=9; all = values()
	# (Category.java:24). The proof drives the
	# function with synthetic ordinals (no live
	# game state) and pins the wrap at both ends
	# plus the result NAME as a real TYPE_STRING
	# (the ContentType string precedent -- never
	# the ordinal int).

	# Ordinal 0 wraps back to logic (9).
	proof["prev_ordinal_zero_is_logic"] = (
		registry_state.source_category_prev_state(0)["prev"] == "logic"
	)

	# Ordinal 9 steps back to effect (8).
	proof["prev_ordinal_nine_is_effect"] = (
		registry_state.source_category_prev_state(9)["prev"] == "effect"
	)

	# Ordinal 5 (defense) steps back to power (4).
	proof["prev_ordinal_five_is_power"] = (
		registry_state.source_category_prev_state(5)["prev"] == "power"
	)

	# Ordinal 1 (production) steps back to turret (0).
	proof["prev_ordinal_one_is_turret"] = (
		registry_state.source_category_prev_state(1)["prev"] == "turret"
	)

	# The result is a real string (TYPE_STRING),
	# not an int ordinal.
	proof["prev_result_is_string"] = (
		typeof(registry_state.source_category_prev_state(3)["prev"]) == TYPE_STRING
	)

	# The result is the one-key envelope
	# {"prev": ...}.
	var envelope: Dictionary = registry_state.source_category_prev_state(3)
	proof["prev_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("prev")
	)

	# The envelope carries the value through:
	# ordinal 3 (liquid) steps back to
	# distribution (2).
	proof["prev_envelope_value"] = (
		envelope["prev"] == "distribution"
		and typeof(envelope["prev"]) == TYPE_STRING
	)

	# The step-back is deterministic across calls.
	proof["prev_deterministic"] = (
		registry_state.source_category_prev_state(7)["prev"] == registry_state.source_category_prev_state(7)["prev"]
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08CategoryPrevProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
