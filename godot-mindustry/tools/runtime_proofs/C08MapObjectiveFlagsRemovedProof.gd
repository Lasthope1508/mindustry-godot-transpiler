extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.MapObjective.flagsRemoved(String...) (N2680):
	# core/src/mindustry/game/MapObjectives.java:263-266
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var flags: Array = ["flag_a", "flag_b"]
	var result: Dictionary = state.source_map_objectives_map_objective_flags_removed_state(flags, "self_objective")
	proof["flags_removed_assigns_flags"] = result.get("flags_removed") == ["flag_a", "flag_b"]
	proof["flags_removed_returns_self_descriptor"] = result.get("objective") == "self_objective"
	proof["flags_removed_empty_flags"] = state.source_map_objectives_map_objective_flags_removed_state([], "self_objective").get("flags_removed") == []
	proof["flags_removed_order_preserved"] = state.source_map_objectives_map_objective_flags_removed_state(["z_flag", "a_flag", "m_flag"], "self_objective").get("flags_removed") == ["z_flag", "a_flag", "m_flag"]
	flags.append("flag_c")
	proof["flags_removed_aliasing_same_array"] = result.get("flags_removed") == ["flag_a", "flag_b", "flag_c"]
	proof["flags_removed_duplicate_flags_kept"] = state.source_map_objectives_map_objective_flags_removed_state(["flag_a", "flag_a"], "self_objective").get("flags_removed") == ["flag_a", "flag_a"]
	proof["flags_removed_single_flag"] = state.source_map_objectives_map_objective_flags_removed_state(["only_flag"], "self_objective").get("flags_removed") == ["only_flag"]
	proof["flags_removed_two_key_envelope"] = result.size() == 2 and result.has("flags_removed") and result.has("objective")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectiveFlagsRemovedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
