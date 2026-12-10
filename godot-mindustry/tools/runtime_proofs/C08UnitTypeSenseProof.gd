extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnitType.sense(LAccess) (N2674):
	# core/src/mindustry/type/UnitType.java:1433-1445
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.
	# Args: sensor, health, armor, max_range_tiles, hit_size,
	# tilesize, item_capacity, speed, sample_is_payloadc,
	# payload_capacity, tile_payload, logic_id.

	proof["unit_type_sense_health"] = state.source_unit_type_sense_state("health", 200.0, 3.0, 20.0, 16.0, 8.0, 30, 1.1, true, 512.0, 64.0, 5).get("sense") == 200.0 and state.source_unit_type_sense_state("maxHealth", 200.0, 3.0, 20.0, 16.0, 8.0, 30, 1.1, true, 512.0, 64.0, 5).get("sense") == 200.0
	proof["unit_type_sense_armor"] = state.source_unit_type_sense_state("armor", 200.0, 3.0, 20.0, 16.0, 8.0, 30, 1.1, true, 512.0, 64.0, 5).get("sense") == 3.0
	proof["unit_type_sense_range"] = state.source_unit_type_sense_state("range", 200.0, 3.0, 20.0, 16.0, 8.0, 30, 1.1, true, 512.0, 64.0, 5).get("sense") == 20.0
	proof["unit_type_sense_size"] = state.source_unit_type_sense_state("size", 200.0, 3.0, 20.0, 16.0, 8.0, 30, 1.1, true, 512.0, 64.0, 5).get("sense") == 2.0
	proof["unit_type_sense_item_capacity"] = state.source_unit_type_sense_state("itemCapacity", 200.0, 3.0, 20.0, 16.0, 8.0, 30, 1.1, true, 512.0, 64.0, 5).get("sense") == 30.0
	proof["unit_type_sense_speed"] = absf(state.source_unit_type_sense_state("speed", 200.0, 3.0, 20.0, 16.0, 8.0, 30, 1.1, true, 512.0, 64.0, 5).get("sense") - 8.25) < 0.000001
	proof["unit_type_sense_payload_capacity"] = state.source_unit_type_sense_state("payloadCapacity", 200.0, 3.0, 20.0, 16.0, 8.0, 30, 1.1, true, 512.0, 64.0, 5).get("sense") == 8.0 and state.source_unit_type_sense_state("payloadCapacity", 200.0, 3.0, 20.0, 16.0, 8.0, 30, 1.1, false, 512.0, 64.0, 5).get("sense") == 0.0
	proof["unit_type_sense_id_and_default_nan"] = state.source_unit_type_sense_state("id", 200.0, 3.0, 20.0, 16.0, 8.0, 30, 1.1, true, 512.0, 64.0, 5).get("sense") == 5.0 and is_nan(state.source_unit_type_sense_state("color", 200.0, 3.0, 20.0, 16.0, 8.0, 30, 1.1, true, 512.0, 64.0, 5).get("sense"))

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeSenseProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
