extends Node

const world_state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.isInvalidMap() (N2600):
	# World.isInvalidMap() (World.java:60-62):
	#     public boolean isInvalidMap(){
	#         return invalidMap;
	#     }
	# A pure field read: the frame passes only the
	# precomputed bool presence of the field
	# invalidMap (World.java:37, `private boolean
	# generating, invalidMap;`), never a live World
	# object. The proof drives the function with
	# synthetic frames (no live game state) and
	# pins both values as real TYPE_BOOL results.
	# TRAP (Godot 4.6.2, the N2583 lesson): bool
	# != int is a script error in GDScript 4.6 --
	# proofs compare bools with typeof, never `!=`.
	# TRAP (Godot 4.6.2, the N2492 lesson): float
	# zero constants in one script all take the
	# sign of the first zero constant in the file
	# -- this proof uses no float literal at all
	# (all values are bools). This is a DIFFERENT
	# field from World.isGenerating() (N2580, the
	# `generating` field declared on the same
	# line).

	# An invalid map means the map is invalid.
	proof["is_invalid_map_invalid_is_true"] = (
		world_state.source_world_is_invalid_map_state(true)["is_invalid_map"] == true
	)

	# A valid map means the map is not invalid.
	proof["is_invalid_map_valid_is_false"] = (
		world_state.source_world_is_invalid_map_state(false)["is_invalid_map"] == false
	)

	# The result is a real bool (TYPE_BOOL), not
	# int 1/0.
	proof["is_invalid_map_result_is_bool"] = (
		typeof(world_state.source_world_is_invalid_map_state(true)["is_invalid_map"]) == TYPE_BOOL
		and typeof(world_state.source_world_is_invalid_map_state(false)["is_invalid_map"]) == TYPE_BOOL
	)

	# The result is the one-key envelope
	# {"is_invalid_map": ...}.
	var true_envelope: Dictionary = world_state.source_world_is_invalid_map_state(true)
	var false_envelope: Dictionary = world_state.source_world_is_invalid_map_state(false)
	proof["is_invalid_map_returns_one_key_envelope"] = (
		true_envelope.size() == 1
		and true_envelope.has("is_invalid_map")
		and false_envelope.size() == 1
		and false_envelope.has("is_invalid_map")
	)

	# The envelope carries the true value through.
	proof["is_invalid_map_envelope_true_value"] = (
		true_envelope["is_invalid_map"] == true
		and typeof(true_envelope["is_invalid_map"]) == TYPE_BOOL
	)

	# The envelope carries the false value through.
	proof["is_invalid_map_envelope_false_value"] = (
		false_envelope["is_invalid_map"] == false
		and typeof(false_envelope["is_invalid_map"]) == TYPE_BOOL
	)

	# The true branch is deterministic across calls.
	proof["is_invalid_map_true_deterministic"] = (
		world_state.source_world_is_invalid_map_state(true)["is_invalid_map"] == world_state.source_world_is_invalid_map_state(true)["is_invalid_map"]
	)

	# The false branch is deterministic across calls.
	proof["is_invalid_map_false_deterministic"] = (
		world_state.source_world_is_invalid_map_state(false)["is_invalid_map"] == world_state.source_world_is_invalid_map_state(false)["is_invalid_map"]
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldIsInvalidMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
