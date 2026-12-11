extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _pack(pos: int, time: float) -> int:
	var buf := PackedByteArray()
	buf.resize(4)
	buf.encode_float(0, time)
	return (pos & 0xFFFFFFFF) | (buf.decode_s32(0) << 32)


func _time_of(l: int) -> float:
	var buf := PackedByteArray()
	buf.resize(4)
	buf.encode_u32(0, (l >> 32) & 0xFFFFFFFF)
	return buf.decode_float(0)


func _pos_of(l: int) -> int:
	var p: int = l & 0xFFFFFFFF
	return p - 0x100000000 if p >= 0x80000000 else p


func _ready() -> void:
	var proof: Dictionary = {}

	# --- AttackIndicators.add(int, int) (N2693):
	# core/src/mindustry/game/AttackIndicators.java. Frame:
	# indicators Array of packed longs (pos low 32 bits, float
	# time bits high 32), pos_to_index Dictionary pos -> index;
	# Point2.pack casts coordinates to shorts. In place.

	var indicators: Array = []
	var pos_to_index: Dictionary = {}
	var added: Dictionary = state.source_attack_indicators_add_state(3, 4, indicators, pos_to_index)
	proof["add_new_packed"] = indicators.size() == 1 and indicators[0] == 196612 and pos_to_index.get(196612) == 0
	indicators[0] = _pack(196612, 500.0)
	state.source_attack_indicators_add_state(3, 4, indicators, pos_to_index)
	proof["add_existing_resets_time"] = indicators.size() == 1 and _time_of(indicators[0]) == 0.0 and _pos_of(indicators[0]) == 196612
	state.source_attack_indicators_add_state(5, 6, indicators, pos_to_index)
	proof["add_second_pos"] = indicators.size() == 2 and pos_to_index.get((5 << 16) | 6) == 1 and _time_of(indicators[1]) == 0.0
	state.source_attack_indicators_add_state(-1, -2, indicators, pos_to_index)
	proof["add_negative_coords"] = indicators.size() == 3 and pos_to_index.get(-2) == 2 and _pos_of(indicators[2]) == -2
	indicators[1] = _pack((5 << 16) | 6, 42.0)
	state.source_attack_indicators_add_state(65541, 6, indicators, pos_to_index)
	proof["add_short_wrap"] = indicators.size() == 3 and _time_of(indicators[1]) == 0.0
	proof["add_identity"] = is_same(added.get("indicators"), indicators) and is_same(added.get("pos_to_index"), pos_to_index)
	var stale_indicators: Array = [_pack(111, 7.0)]
	var stale_pos: Dictionary = {222: 5}
	state.source_attack_indicators_add_state(0, 222, stale_indicators, stale_pos)
	proof["add_stale_index_noop"] = stale_indicators.size() == 1 and stale_indicators[0] == _pack(111, 7.0) and stale_pos.get(222) == 5
	proof["add_preserves_others"] = _pos_of(indicators[0]) == 196612 and _pos_of(indicators[2]) == -2 and pos_to_index.size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AttackIndicatorsAddProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
