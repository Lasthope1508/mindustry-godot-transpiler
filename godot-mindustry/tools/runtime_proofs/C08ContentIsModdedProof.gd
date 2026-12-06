extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Content.isModded() (N2598):
	# Content.isModded() (Content.java:64-66):
	#     /** @return whether this content is from a mod. */
	#     public boolean isModded(){
	#         return !isVanilla();
	#     }
	# A pure delegate into isVanilla() on the same
	# object: the GD function delegates into the GD
	# C2 function source_content_is_vanilla_state
	# and negates its is_vanilla result (the N2589
	# Map tag-chain delegate shape). The frame
	# passes only the precomputed bool presence of
	# minfo.mod (ModContentInfo.mod, Content.java:
	# 80, null when the content is from the base
	# game), never a live ModContentInfo object --
	# minfo is a field of Content (Content.java:
	# 16). The proof drives the function with
	# synthetic frames (no live game state), pins
	# both values as real TYPE_BOOL results, and
	# pins that isModded always agrees with
	# isVanilla (negation). TRAP (Godot 4.6.2, the
	# N2583 lesson): bool != int is a script error
	# in GDScript 4.6 -- proofs compare bools with
	# typeof, never `!=`. TRAP (Godot 4.6.2, the
	# N2492 lesson): float zero constants in one
	# script all take the sign of the first zero
	# constant in the file -- this proof uses no
	# float literal at all (all values are bools).

	# A mod present means the content is modded.
	proof["is_modded_mod_present_is_true"] = (
		registry_state.source_content_is_modded_state(true)["is_modded"] == true
	)

	# No mod means the content is not modded.
	proof["is_modded_no_mod_is_false"] = (
		registry_state.source_content_is_modded_state(false)["is_modded"] == false
	)

	# The result is a real bool (TYPE_BOOL), not
	# int 1/0.
	proof["is_modded_result_is_bool"] = (
		typeof(registry_state.source_content_is_modded_state(true)["is_modded"]) == TYPE_BOOL
		and typeof(registry_state.source_content_is_modded_state(false)["is_modded"]) == TYPE_BOOL
	)

	# The result is the one-key envelope
	# {"is_modded": ...}.
	var true_envelope: Dictionary = registry_state.source_content_is_modded_state(true)
	var false_envelope: Dictionary = registry_state.source_content_is_modded_state(false)
	proof["is_modded_returns_one_key_envelope"] = (
		true_envelope.size() == 1
		and true_envelope.has("is_modded")
		and false_envelope.size() == 1
		and false_envelope.has("is_modded")
	)

	# isModded is always the negation of isVanilla
	# on the same frame -- the delegate pin: had
	# C3 duplicated the bool logic instead of
	# calling C2, this would still hold, but the
	# test asserts the delegate call textually;
	# here the proof pins the semantic agreement
	# for both values.
	proof["is_modded_agrees_with_is_vanilla"] = (
		registry_state.source_content_is_modded_state(true)["is_modded"] == (not registry_state.source_content_is_vanilla_state(true)["is_vanilla"])
		and registry_state.source_content_is_modded_state(false)["is_modded"] == (not registry_state.source_content_is_vanilla_state(false)["is_vanilla"])
	)

	# The envelope carries the true value through
	# (mod present -> modded).
	proof["is_modded_envelope_true_value"] = (
		true_envelope["is_modded"] == true
		and typeof(true_envelope["is_modded"]) == TYPE_BOOL
	)

	# The envelope carries the false value through
	# (no mod -> not modded).
	proof["is_modded_envelope_false_value"] = (
		false_envelope["is_modded"] == false
		and typeof(false_envelope["is_modded"]) == TYPE_BOOL
	)

	# Both branches are deterministic across calls.
	proof["is_modded_deterministic"] = (
		registry_state.source_content_is_modded_state(true)["is_modded"] == registry_state.source_content_is_modded_state(true)["is_modded"]
		and registry_state.source_content_is_modded_state(false)["is_modded"] == registry_state.source_content_is_modded_state(false)["is_modded"]
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentIsModdedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
