extends Node

const state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_universe_set_seconds_state(12.75, 3)
	proof["trunc_positive"] = r.get("seconds") == 12
	proof["counter_fraction"] = r.get("second_counter") == 0.75
	var neg: Dictionary = state.source_universe_set_seconds_state(-1.5, 3)
	proof["trunc_negative"] = neg.get("seconds") == -1 and neg.get("second_counter") == -0.5
	var z: Dictionary = state.source_universe_set_seconds_state(0.0, 0)
	proof["zero"] = z.get("seconds") == 0 and z.get("second_counter") == 0.0
	var nan_value: float = 0.0
	nan_value = nan_value / nan_value
	var nn: Dictionary = state.source_universe_set_seconds_state(nan_value, 1)
	proof["nan_zero"] = nn.get("seconds") == 0 and is_nan(nn.get("second_counter"))
	var inf_value: float = 1.0
	inf_value = inf_value / 0.0
	var inf_r: Dictionary = state.source_universe_set_seconds_state(inf_value, 1)
	var neg_inf_r: Dictionary = state.source_universe_set_seconds_state(-inf_value, 1)
	proof["inf_clamp"] = inf_r.get("seconds") == 2147483647 and neg_inf_r.get("seconds") == -2147483648
	proof["settings_puts_order"] = r.get("settings_puts") == [["utimei", 12], ["turn", 3]]
	var exact: Dictionary = state.source_universe_set_seconds_state(42.0, 2)
	proof["exact_int_counter_zero"] = exact.get("seconds") == 42 and exact.get("second_counter") == 0.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseSetSecondsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
