extends Node

const game_state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- AttackIndicators.list() (N2634):
# AttackIndicators.list() (core/src/mindustry/game/AttackIndicators.java):
# public LongSeq list(){
# return indicators;
# Frame: LongSeq maps to Array of int; the frame hands a snapshot Array.

	proof['attack_indicators_list_basic'] = game_state.source_attack_indicators_list_state([1, 2]).get("indicators") == [1, 2]
	proof['attack_indicators_list_empty'] = game_state.source_attack_indicators_list_state([]).get("indicators") == []
	proof['attack_indicators_list_is_array'] = typeof(game_state.source_attack_indicators_list_state([1, 2]).get("indicators")) == TYPE_ARRAY
	proof['attack_indicators_list_idempotent'] = game_state.source_attack_indicators_list_state([1, 2]) == game_state.source_attack_indicators_list_state([1, 2])
	proof['attack_indicators_list_returns_array'] = typeof(game_state.source_attack_indicators_list_state([5]).get("indicators")) == TYPE_ARRAY
	proof['attack_indicators_list_result_has_key'] = game_state.source_attack_indicators_list_state([1, 2]).has("indicators")
	proof['attack_indicators_list_result_size_one'] = game_state.source_attack_indicators_list_state([1, 2]).size() == 1
	proof['attack_indicators_list_single'] = game_state.source_attack_indicators_list_state([5]).get("indicators") == [5]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AttackIndicatorsListProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
