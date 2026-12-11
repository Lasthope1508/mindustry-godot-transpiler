extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- AttackIndicators.clear() (N2693):
	# core/src/mindustry/game/AttackIndicators.java. Frame:
	# indicators Array of packed longs, pos_to_index Dictionary;
	# both are cleared in place, as in Java.

	var indicators: Array = [111, 222, 333]
	var pos_to_index: Dictionary = {111: 0, 222: 1, 333: 2}
	var cleared: Dictionary = state.source_attack_indicators_clear_state(indicators, pos_to_index)
	proof["clear_empties_indicators"] = indicators.is_empty()
	proof["clear_empties_pos"] = pos_to_index.is_empty()
	proof["clear_identity_indicators"] = is_same(cleared.get("indicators"), indicators)
	proof["clear_identity_pos"] = is_same(cleared.get("pos_to_index"), pos_to_index)
	var again: Dictionary = state.source_attack_indicators_clear_state(indicators, pos_to_index)
	proof["clear_empty_noop"] = indicators.is_empty() and pos_to_index.is_empty() and is_same(again.get("indicators"), indicators)
	state.source_attack_indicators_add_state(3, 4, indicators, pos_to_index)
	proof["clear_then_add"] = indicators.size() == 1 and indicators[0] == 196612 and pos_to_index.get(196612) == 0
	proof["clear_result_keys"] = cleared.size() == 2
	var many: Array = []
	var many_pos: Dictionary = {}
	for i in 50:
		many.append(i)
		many_pos[i] = i
	state.source_attack_indicators_clear_state(many, many_pos)
	proof["clear_many_entries"] = many.is_empty() and many_pos.is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AttackIndicatorsClearProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
