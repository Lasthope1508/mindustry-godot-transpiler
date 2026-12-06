extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Content.isVanilla() (N2598):
	# Content.isVanilla() (Content.java:59-61):
	#     /** @return whether this is content from the base game. */
	#     public boolean isVanilla(){
	#         return minfo.mod == null;
	#     }
	# A pure field-presence read: the frame passes
	# only the precomputed bool presence of
	# minfo.mod (ModContentInfo.mod, Content.java:
	# 80, null when the content is from the base
	# game), never a live ModContentInfo object --
	# minfo is a field of Content (Content.java:
	# 16). The GD function returns the negation of
	# that bool. The proof drives the function with
	# synthetic frames (no live game state) and pins
	# both values as real TYPE_BOOL results. TRAP
	# (Godot 4.6.2, the N2583 lesson): bool != int
	# is a script error in GDScript 4.6 -- proofs
	# compare bools with typeof, never `!=`. TRAP
	# (Godot 4.6.2, the N2492 lesson): float zero
	# constants in one script all take the sign of
	# the first zero constant in the file -- this
	# proof uses no float literal at all (all values
	# are bools).

	# No mod means the content is vanilla.
	proof["is_vanilla_no_mod_is_true"] = (
		registry_state.source_content_is_vanilla_state(false)["is_vanilla"] == true
	)

	# A mod present means the content is not vanilla.
	proof["is_vanilla_mod_present_is_false"] = (
		registry_state.source_content_is_vanilla_state(true)["is_vanilla"] == false
	)

	# The result is a real bool (TYPE_BOOL), not
	# int 1/0.
	proof["is_vanilla_result_is_bool"] = (
		typeof(registry_state.source_content_is_vanilla_state(true)["is_vanilla"]) == TYPE_BOOL
		and typeof(registry_state.source_content_is_vanilla_state(false)["is_vanilla"]) == TYPE_BOOL
	)

	# The result is the one-key envelope
	# {"is_vanilla": ...}.
	var true_envelope: Dictionary = registry_state.source_content_is_vanilla_state(false)
	var false_envelope: Dictionary = registry_state.source_content_is_vanilla_state(true)
	proof["is_vanilla_returns_one_key_envelope"] = (
		true_envelope.size() == 1
		and true_envelope.has("is_vanilla")
		and false_envelope.size() == 1
		and false_envelope.has("is_vanilla")
	)

	# The envelope carries the true value through
	# (no mod -> vanilla).
	proof["is_vanilla_envelope_true_value"] = (
		true_envelope["is_vanilla"] == true
		and typeof(true_envelope["is_vanilla"]) == TYPE_BOOL
	)

	# The envelope carries the false value through
	# (mod present -> not vanilla).
	proof["is_vanilla_envelope_false_value"] = (
		false_envelope["is_vanilla"] == false
		and typeof(false_envelope["is_vanilla"]) == TYPE_BOOL
	)

	# The true branch is deterministic across calls.
	proof["is_vanilla_true_deterministic"] = (
		registry_state.source_content_is_vanilla_state(false)["is_vanilla"] == registry_state.source_content_is_vanilla_state(false)["is_vanilla"]
	)

	# The false branch is deterministic across calls.
	proof["is_vanilla_false_deterministic"] = (
		registry_state.source_content_is_vanilla_state(true)["is_vanilla"] == registry_state.source_content_is_vanilla_state(true)["is_vanilla"]
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentIsVanillaProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
