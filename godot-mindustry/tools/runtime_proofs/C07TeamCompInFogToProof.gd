extends Node

const rules_state := preload("res://src/game/SourceRulesRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TeamComp.inFogTo(Team) (N2495):
	# TeamComp.inFogTo(Team) (TeamComp.java:21-23):
	#     /** @return whether the center of this entity is visible to the viewing team. */
	#     boolean inFogTo(Team viewer){
	#         return this.team != viewer && !fogControl.isVisible(viewer, x, y);
	#     }
	# Package-private; the last TeamComp method. The
	# callee FogControl.isVisible(viewer, x, y)
	# (FogControl.java:113-115) is NOT ported, so its
	# result arrives as the precomputed is_visible
	# input. Short-circuit `&&`: team == viewer
	# returns false WITHOUT calling isVisible. Teams
	# are compared by team_id. The proof calls the
	# pure function with synthetic inputs (no live
	# tick, no game state); visibility is a plain
	# bool (or null in the short-circuit branch)
	# because the function never runs the fog
	# lookup -- it only negates the precomputed
	# value when the teams differ.

	# Teams differ and the center is visible to the
	# viewer -> not in fog.
	proof["in_fog_to_visible"] = rules_state.source_team_comp_in_fog_to_state(100.0, 200.0, 1, 2, true).get("in_fog_to") == false

	# Teams differ and the center is hidden from the
	# viewer -> in fog.
	proof["in_fog_to_hidden"] = rules_state.source_team_comp_in_fog_to_state(100.0, 200.0, 1, 2, false).get("in_fog_to") == true

	# TRAP: short-circuit && -- same team -> false
	# even when the center IS visible to the viewer.
	proof["in_fog_to_same_team"] = rules_state.source_team_comp_in_fog_to_state(100.0, 200.0, 1, 1, true).get("in_fog_to") == false

	# TRAP: same team ignores the visibility value
	# entirely -- false stays false when the value
	# flips.
	proof["in_fog_to_same_team_ignores_visibility"] = rules_state.source_team_comp_in_fog_to_state(100.0, 200.0, 1, 1, false).get("in_fog_to") == false

	# TRAP: same team never consults isVisible -- a
	# null (missing) visibility value still returns
	# false, proving the input is not read in that
	# branch at all.
	proof["in_fog_to_same_team_null_visibility"] = rules_state.source_team_comp_in_fog_to_state(100.0, 200.0, 1, 1, null).get("in_fog_to") == false

	# The result does not depend on the query position:
	# the same teams/visibility at different x/y gives
	# the same result -- x/y are evidence of the call,
	# the fog lookup is the unported callee's job.
	proof["in_fog_to_ignores_position"] = rules_state.source_team_comp_in_fog_to_state(0.0, 0.0, 1, 2, false).get("in_fog_to") == rules_state.source_team_comp_in_fog_to_state(999.0, -50.0, 1, 2, false).get("in_fog_to")

	# Calling twice with the same inputs gives the same
	# result.
	proof["in_fog_to_idempotent"] = rules_state.source_team_comp_in_fog_to_state(100.0, 200.0, 1, 2, false).get("in_fog_to") == rules_state.source_team_comp_in_fog_to_state(100.0, 200.0, 1, 2, false).get("in_fog_to")

	# The result carries exactly the one key.
	var one_key_result: Dictionary = rules_state.source_team_comp_in_fog_to_state(100.0, 200.0, 1, 2, false)
	proof["in_fog_to_returns_only_one_key"] = one_key_result.size() == 1 and one_key_result.has("in_fog_to")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C07TeamCompInFogToProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
