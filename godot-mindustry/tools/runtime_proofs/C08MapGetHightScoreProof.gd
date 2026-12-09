extends Node

const state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.getHightScore() (N2613):
	# Map.java:66-67:
	# public int getHightScore(){
	# return Core.settings.getInt("hiscore" + file.nameWithoutExtension() + tags.get("steamid", ""), 0);
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_map_get_hight_score_state("hiscoreplanet1", 12345)
	proof["hight_score_returns_stored_value"] = result.get("hight_score") == 12345
	var zero: Dictionary = state.source_map_get_hight_score_state("hiscoreplanet2", 0)
	proof["hight_score_zero_default"] = zero.get("hight_score") == 0
	proof["hight_score_is_int"] = typeof(result.get("hight_score")) == TYPE_INT
	var large: Dictionary = state.source_map_get_hight_score_state("hiscoreplanet3", 2147483647)
	proof["hight_score_large_value"] = large.get("hight_score") == 2147483647
	proof["hight_score_returns_one_key_envelope"] = result.size() == 1 and result.has("hight_score")
	proof["hight_score_result_has_hight_score_key"] = result.has("hight_score")
	var again: Dictionary = state.source_map_get_hight_score_state("hiscoreplanet1", 12345)
	proof["hight_score_deterministic"] = again == result
	var third: Dictionary = state.source_map_get_hight_score_state("hiscoreplanet1", 12345)
	proof["hight_score_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapGetHightScoreProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
