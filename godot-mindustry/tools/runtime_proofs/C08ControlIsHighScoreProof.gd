extends Node

const game_headless_state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Control.isHighScore() (N2610):
	# Control.isHighScore() (Control.java:589-591):
	#     public boolean isHighScore(){
	#         return hiscore;
	#     }
	# The hiscore field (Control.java:58) is the
	# precomputed frame input; the GD function
	# returns it in a one-key envelope.
	# TRAP (bool, not int): the result is a real
	# bool -- typeof checks only, never compare a
	# bool against an int.

	# The true branch returns true.
	var high: Dictionary = game_headless_state.source_control_is_high_score_state(true)
	proof["is_high_score_returns_true_when_hiscore"] = high.get("is_high_score") == true

	# The false branch returns false.
	var low: Dictionary = game_headless_state.source_control_is_high_score_state(false)
	proof["is_high_score_returns_false_when_not_hiscore"] = low.get("is_high_score") == false

	# The result is a real bool.
	proof["is_high_score_result_is_bool"] = typeof(high.get("is_high_score")) == TYPE_BOOL

	# The result is a bool, never an int.
	proof["is_high_score_is_bool_not_int"] = typeof(high.get("is_high_score")) != TYPE_INT

	# The result carries exactly the one envelope key.
	proof["is_high_score_returns_one_key_envelope"] = high.size() == 1 and high.has("is_high_score")

	# The result carries the is_high_score key.
	proof["is_high_score_result_has_is_high_score_key"] = high.has("is_high_score")

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = game_headless_state.source_control_is_high_score_state(true)
	proof["is_high_score_deterministic"] = again == high

	# The value is never null.
	proof["is_high_score_not_null"] = high.get("is_high_score") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlIsHighScoreProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
