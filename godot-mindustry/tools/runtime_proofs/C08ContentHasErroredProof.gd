extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Content.hasErrored() (N2598):
	# Content.hasErrored() (Content.java:54-56):
	#     /** @return whether an error occurred during mod loading. */
	#     public boolean hasErrored(){
	#         return minfo.error != null;
	#     }
	# A pure field-presence read: the frame passes
	# only the precomputed bool presence of
	# minfo.error (ModContentInfo.error,
	# Content.java:83, null when no error occurred
	# during mod loading), never a live
	# ModContentInfo object -- minfo is a field of
	# Content (Content.java:16). The proof drives
	# the function with synthetic frames (no live
	# game state) and pins both values as real
	# TYPE_BOOL results. TRAP (Godot 4.6.2, the
	# N2583 lesson): bool != int is a script error
	# in GDScript 4.6 -- proofs compare bools with
	# typeof, never `!=`. TRAP (Godot 4.6.2, the
	# N2492 lesson): float zero constants in one
	# script all take the sign of the first zero
	# constant in the file -- this proof uses no
	# float literal at all (all values are bools).

	# An error present means the content errored.
	proof["has_errored_error_present_is_true"] = (
		registry_state.source_content_has_errored_state(true)["has_errored"] == true
	)

	# No error means the content did not error.
	proof["has_errored_no_error_is_false"] = (
		registry_state.source_content_has_errored_state(false)["has_errored"] == false
	)

	# The result is a real bool (TYPE_BOOL), not
	# int 1/0.
	proof["has_errored_result_is_bool"] = (
		typeof(registry_state.source_content_has_errored_state(true)["has_errored"]) == TYPE_BOOL
		and typeof(registry_state.source_content_has_errored_state(false)["has_errored"]) == TYPE_BOOL
	)

	# The result is the one-key envelope
	# {"has_errored": ...}.
	var true_envelope: Dictionary = registry_state.source_content_has_errored_state(true)
	var false_envelope: Dictionary = registry_state.source_content_has_errored_state(false)
	proof["has_errored_returns_one_key_envelope"] = (
		true_envelope.size() == 1
		and true_envelope.has("has_errored")
		and false_envelope.size() == 1
		and false_envelope.has("has_errored")
	)

	# The envelope carries the true value through.
	proof["has_errored_envelope_true_value"] = (
		true_envelope["has_errored"] == true
		and typeof(true_envelope["has_errored"]) == TYPE_BOOL
	)

	# The envelope carries the false value through.
	proof["has_errored_envelope_false_value"] = (
		false_envelope["has_errored"] == false
		and typeof(false_envelope["has_errored"]) == TYPE_BOOL
	)

	# The true branch is deterministic across calls.
	proof["has_errored_true_deterministic"] = (
		registry_state.source_content_has_errored_state(true)["has_errored"] == registry_state.source_content_has_errored_state(true)["has_errored"]
	)

	# The false branch is deterministic across calls.
	proof["has_errored_false_deterministic"] = (
		registry_state.source_content_has_errored_state(false)["has_errored"] == registry_state.source_content_has_errored_state(false)["has_errored"]
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentHasErroredProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
