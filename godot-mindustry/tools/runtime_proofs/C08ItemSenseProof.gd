extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Item.sense(LAccess) (N2674):
	# core/src/mindustry/type/Item.java:149-153
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var bits: float = 123456789.25
	var color_result: Dictionary = state.source_item_sense_state("color", bits, 42)
	proof["item_sense_color_bits"] = color_result.get("sense") == bits
	proof["item_sense_color_exact"] = color_result.get("sense") == 123456789.25
	var id_result: Dictionary = state.source_item_sense_state("id", bits, 42)
	proof["item_sense_id"] = id_result.get("sense") == 42.0
	proof["item_sense_other_nan"] = is_nan(state.source_item_sense_state("health", bits, 42).get("sense"))
	proof["item_sense_name_nan"] = is_nan(state.source_item_sense_state("name", bits, 42).get("sense"))
	proof["item_sense_empty_sensor_nan"] = is_nan(state.source_item_sense_state("", bits, 42).get("sense"))
	proof["item_sense_returns_float"] = typeof(color_result.get("sense")) == TYPE_FLOAT and typeof(id_result.get("sense")) == TYPE_FLOAT
	proof["item_sense_returns_one_key_envelope"] = color_result.size() == 1 and color_result.has("sense")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSenseProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
