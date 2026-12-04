extends Node

const world_state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.isGenerating() (N2580):
	# World.isGenerating() (World.java:248-250):
	#     public boolean isGenerating(){
	#         return generating;
	#     }
	# A pure field accessor into the private
	# boolean field `generating` (World.java:37,
	# `private boolean generating, invalidMap;`),
	# passed in as a precomputed bool input and
	# returned unchanged. The proof drives the
	# function with synthetic frames (no live
	# game state) and pins every branch.
	# TRAP (outer vs inner): the decl
	# `isGenerating()` appears twice -- the
	# outer method at 248 (this slot) and the
	# inner `Context` override at 612 (`return
	# World.this.isGenerating();`, a delegate
	# back to the outer method, a different
	# method of the inner class) -- only the
	# outer body is ported; the proof drives
	# this function directly, never through
	# any Context. TRAP (lifecycle not
	# modelled): `generating` is lifecycle
	# state, set true/false in several places
	# (World.java:209, 236, 245 via
	# setGenerating) -- this slice ports ONLY
	# the accessor, no load/generate is run.
	# TRAP (bool, not int): Dictionary
	# equality in Godot 4 is type-strict --
	# the value is a real bool, not int 0/1.
	# TRAP (no hidden state): the pure
	# function keeps no state between calls.
	# TRAP (conv/toTile are not this slice):
	# World.conv(float) (World.java:165-167)
	# is a twin of N638/N1078/N2284/N2293 and
	# World.toTile (World.java:174-176) is a
	# twin of N918/N1401-N1404 -- only
	# isGenerating is ported here;
	# World.isInvalidMap() (World.java:60-62)
	# is the pair of this method (same field
	# line) and is NOT ported here -- it is a
	# later slice.

	# A world that is generating returns true.
	proof["is_generating_true_returns_true"] = (
		world_state.source_world_is_generating_state(true)["is_generating"] == true
	)

	# A world that is not generating returns
	# false.
	proof["is_generating_false_returns_false"] = (
		world_state.source_world_is_generating_state(false)["is_generating"] == false
	)

	# The value is a real bool, not int 0/1:
	# Dictionary equality in Godot 4 is
	# type-strict, so the proof pins the type
	# itself, not just the truth value.
	var true_value: Variant = world_state.source_world_is_generating_state(true)["is_generating"]
	var false_value: Variant = world_state.source_world_is_generating_state(false)["is_generating"]
	proof["is_generating_returns_bool_not_int"] = (
		true_value is bool
		and false_value is bool
		and typeof(true_value) == TYPE_BOOL
		and typeof(false_value) == TYPE_BOOL
	)

	# The input is a precomputed bool, not a
	# hard-coded value: true and false inputs
	# return different values.
	proof["is_generating_different_inputs_differ"] = (
		world_state.source_world_is_generating_state(true)["is_generating"] != world_state.source_world_is_generating_state(false)["is_generating"]
	)

	# No hidden state: the pure function keeps
	# nothing between calls -- calling true,
	# false, true in sequence returns true,
	# false, true.
	proof["is_generating_stateless_across_calls"] = (
		world_state.source_world_is_generating_state(true)["is_generating"] == true
		and world_state.source_world_is_generating_state(false)["is_generating"] == false
		and world_state.source_world_is_generating_state(true)["is_generating"] == true
		and world_state.source_world_is_generating_state(false)["is_generating"] == false
	)

	# The input is not hard-coded: neither
	# constant true nor constant false -- both
	# inputs pass through unchanged.
	proof["is_generating_input_not_hardcoded"] = (
		world_state.source_world_is_generating_state(true)["is_generating"] == true
		and world_state.source_world_is_generating_state(false)["is_generating"] == false
		and world_state.source_world_is_generating_state(true)["is_generating"] != world_state.source_world_is_generating_state(false)["is_generating"]
	)

	# The result is the one-key envelope
	# {"is_generating": ...} with a bool value.
	var envelope: Dictionary = world_state.source_world_is_generating_state(true)
	var false_envelope: Dictionary = world_state.source_world_is_generating_state(false)
	proof["is_generating_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("is_generating")
		and envelope["is_generating"] is bool
		and envelope["is_generating"] == true
		and false_envelope.size() == 1
		and false_envelope.has("is_generating")
		and false_envelope["is_generating"] is bool
		and false_envelope["is_generating"] == false
	)

	# The pure accessor returns its input
	# exactly, for every input in the sequence
	# -- no lifecycle, no Context, no other
	# behavior is modelled.
	var inputs: Array[bool] = [true, false, true, false, false, true]
	var matches_input: bool = true
	for input_value in inputs:
		if world_state.source_world_is_generating_state(input_value)["is_generating"] != input_value:
			matches_input = false
	proof["is_generating_matches_input_exactly"] = matches_input

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldIsGeneratingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
