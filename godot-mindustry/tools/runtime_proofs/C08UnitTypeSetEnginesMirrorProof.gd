extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnitType.setEnginesMirror(UnitEngine...) (N2687, core/src/mindustry/type/UnitType.java)
	var base: Dictionary = {"x": 2.0, "y": -1.0, "radius": 3.0, "rotation": 30.0}
	var result: Dictionary = state.source_unit_type_set_engines_mirror_state([], [base])
	var engines: Array = result.get("engines")
	proof["unit_type_set_engines_mirror_pair_appended"] = engines.size() == 2
	proof["unit_type_set_engines_mirror_base_aliased"] = is_same(engines[0], base)
	proof["unit_type_set_engines_mirror_copy_distinct"] = not is_same(engines[1], base) and engines[1].get("y") == -1.0 and engines[1].get("radius") == 3.0
	proof["unit_type_set_engines_mirror_x_negated"] = engines[1].get("x") == -2.0 and base.get("x") == 2.0
	var zero_base: Dictionary = {"x": 0.0, "y": 0.0, "radius": 1.0, "rotation": 180.0}
	var zero_engines: Array = state.source_unit_type_set_engines_mirror_state([], [zero_base]).get("engines")
	proof["unit_type_set_engines_mirror_x_neg_zero_sign"] = atan2(zero_engines[1].get("x"), -1.0) < 0.0 and zero_engines[1].get("rotation") == 0.0
	proof["unit_type_set_engines_mirror_rotation_mirror"] = engines[1].get("rotation") == 150.0
	var wrap_base: Dictionary = {"x": 1.0, "y": 0.0, "radius": 1.0, "rotation": 270.0}
	var wrap_engines: Array = state.source_unit_type_set_engines_mirror_state([], [wrap_base]).get("engines")
	proof["unit_type_set_engines_mirror_rotation_wrap"] = wrap_engines[1].get("rotation") == 270.0
	var existing: Dictionary = {"x": 5.0, "y": 5.0, "radius": 2.0, "rotation": 0.0}
	var prefixed: Array = state.source_unit_type_set_engines_mirror_state([existing], [base]).get("engines")
	proof["unit_type_set_engines_mirror_existing_prefix_kept"] = prefixed.size() == 3 and is_same(prefixed[0], existing) and is_same(prefixed[1], base)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeSetEnginesMirrorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
