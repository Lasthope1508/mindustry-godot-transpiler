extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Category.next() (N2599):
	# Category.next() (Category.java:31-33):
	#     public Category next(){
	#         return all[(ordinal() + 1) % all.length];
	#     }
	# A pure enum step-forward over exactly 10
	# values in declaration order
	# (Category.java:4-22): turret=0,
	# production=1, distribution=2, liquid=3,
	# power=4, defense=5, crafting=6, units=7,
	# effect=8, logic=9; all = values()
	# (Category.java:24). The proof drives the
	# function with synthetic ordinals (no live
	# game state) and pins the wrap at both ends
	# plus the result NAME as a real TYPE_STRING
	# (the ContentType string precedent -- never
	# the ordinal int).

	# Ordinal 9 wraps forward to turret (0).
	proof["next_ordinal_nine_is_turret"] = (
		registry_state.source_category_next_state(9)["next"] == "turret"
	)

	# Ordinal 0 steps forward to production (1).
	proof["next_ordinal_zero_is_production"] = (
		registry_state.source_category_next_state(0)["next"] == "production"
	)

	# Ordinal 4 (power) steps forward to defense (5).
	proof["next_ordinal_four_is_defense"] = (
		registry_state.source_category_next_state(4)["next"] == "defense"
	)

	# Ordinal 8 (effect) steps forward to logic (9).
	proof["next_ordinal_eight_is_logic"] = (
		registry_state.source_category_next_state(8)["next"] == "logic"
	)

	# The result is a real string (TYPE_STRING),
	# not an int ordinal.
	proof["next_result_is_string"] = (
		typeof(registry_state.source_category_next_state(6)["next"]) == TYPE_STRING
	)

	# The result is the one-key envelope
	# {"next": ...}.
	var envelope: Dictionary = registry_state.source_category_next_state(6)
	proof["next_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("next")
	)

	# The envelope carries the value through:
	# ordinal 6 (crafting) steps forward to
	# units (7).
	proof["next_envelope_value"] = (
		envelope["next"] == "units"
		and typeof(envelope["next"]) == TYPE_STRING
	)

	# The step-forward is deterministic across calls.
	proof["next_deterministic"] = (
		registry_state.source_category_next_state(2)["next"] == registry_state.source_category_next_state(2)["next"]
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08CategoryNextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
