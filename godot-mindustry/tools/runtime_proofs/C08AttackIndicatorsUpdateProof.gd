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

	# --- AttackIndicators.update() (N2693):
	# core/src/mindustry/game/AttackIndicators.java. Frame:
	# indicators Array of packed longs (pos low 32 bits, float
	# time bits high 32), pos_to_index Dictionary, delta is the
	# precomputed Time.delta; duration is 900. Removal swaps
	# the last element into the hole and reprocesses it; when
	# the removed element was last, the stale slot re-registers
	# its pos (bug-faithful).

	var indicators: Array = [_pack(111, 10.0)]
	var pos_to_index: Dictionary = {111: 0}
	var updated: Dictionary = state.source_attack_indicators_update_state(indicators, pos_to_index, 2.5)
	proof["update_increments_time"] = indicators.size() == 1 and _time_of(indicators[0]) == 12.5
	indicators[0] = _pack(111, 899.0)
	state.source_attack_indicators_update_state(indicators, pos_to_index, 0.5)
	proof["update_below_duration_kept"] = indicators.size() == 1 and _time_of(indicators[0]) == 899.5
	indicators[0] = _pack(111, 898.0)
	state.source_attack_indicators_update_state(indicators, pos_to_index, 2.0)
	proof["update_at_duration_removed"] = indicators.is_empty() and pos_to_index.is_empty()
	var ind3: Array = [_pack(111, 899.0), _pack(222, 10.0), _pack(333, 20.0)]
	var pos3: Dictionary = {111: 0, 222: 1, 333: 2}
	state.source_attack_indicators_update_state(ind3, pos3, 2.0)
	proof["update_remove_middle_relocates"] = ind3.size() == 2 and _pos_of(ind3[0]) == 333 and _time_of(ind3[0]) == 22.0 and _pos_of(ind3[1]) == 222 and _time_of(ind3[1]) == 12.0 and pos3.get(333) == 0 and pos3.get(222) == 1 and not pos3.has(111)
	var ind2: Array = [_pack(111, 10.0), _pack(222, 899.0)]
	var pos2: Dictionary = {111: 0, 222: 1}
	state.source_attack_indicators_update_state(ind2, pos2, 2.0)
	proof["update_remove_last_bug"] = ind2.size() == 1 and _pos_of(ind2[0]) == 111 and _time_of(ind2[0]) == 12.0 and pos2.get(111) == 0 and pos2.get(222) == 1
	var ind_all: Array = [_pack(111, 899.0), _pack(222, 899.0), _pack(333, 899.0)]
	var pos_all: Dictionary = {111: 0, 222: 1, 333: 2}
	state.source_attack_indicators_update_state(ind_all, pos_all, 2.0)
	proof["update_all_expire"] = ind_all.is_empty() and pos_all.is_empty()
	var ind_f32: Array = [_pack(111, 899.5)]
	var pos_f32: Dictionary = {111: 0}
	state.source_attack_indicators_update_state(ind_f32, pos_f32, 0.00001)
	proof["update_float32_rounding"] = ind_f32.size() == 1 and _time_of(ind_f32[0]) == 899.5
	proof["update_identity_pos_preserved"] = is_same(updated.get("indicators"), indicators) and is_same(updated.get("pos_to_index"), pos_to_index)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AttackIndicatorsUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
