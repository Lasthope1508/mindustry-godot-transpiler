extends Node

const state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_universe_save_state(123, 7)
	proof["puts_order"] = r.get("settings_puts") == [["utimei", 123], ["turn", 7]]
	proof["utimei_key"] = r.get("settings_puts")[0][0] == "utimei"
	proof["turn_key"] = r.get("settings_puts")[1][0] == "turn"
	proof["values_echo"] = r.get("settings_puts")[0][1] == 123 and r.get("settings_puts")[1][1] == 7
	var neg: Dictionary = state.source_universe_save_state(-5, -2)
	proof["negative_values"] = neg.get("settings_puts") == [["utimei", -5], ["turn", -2]]
	var z: Dictionary = state.source_universe_save_state(0, 0)
	proof["zero_values"] = z.get("settings_puts") == [["utimei", 0], ["turn", 0]]
	proof["puts_count"] = r.get("settings_puts").size() == 2
	proof["value_types_int"] = typeof(r.get("settings_puts")[0][1]) == TYPE_INT and typeof(r.get("settings_puts")[1][1]) == TYPE_INT

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseSaveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
