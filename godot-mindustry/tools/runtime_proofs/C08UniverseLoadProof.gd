extends Node

const state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_universe_load_state(123, 4)
	proof["universe_load_ops"] = r.get("ops") == [["settings_get_int", "utimei"], ["settings_get_int", "turn"]]
	proof["universe_load_seconds"] = r.get("seconds") == 123
	proof["universe_load_turn"] = r.get("turn") == 4
	proof["universe_load_zero"] = state.source_universe_load_state(0, 0).get("seconds") == 0
	proof["universe_load_order"] = r.get("ops", [])[0][1] == "utimei" and r.get("ops", [])[1][1] == "turn"
	proof["universe_load_keys"] = r.keys() == ["ops", "seconds", "turn"]
	proof["universe_load_repeatable"] = state.source_universe_load_state(123, 4).get("ops") == r.get("ops")
	proof["universe_load_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseLoadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
