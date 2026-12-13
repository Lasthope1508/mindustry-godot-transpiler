extends Node

const state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var loaded: Dictionary = state.source_game_service_init_state(true)
	proof["init_loaded_registers_now"] = loaded.get("registered_now") == true
	proof["init_loaded_no_wait"] = loaded.get("waits_for_client_load") == false
	proof["init_loaded_calls"] = loaded.get("calls") == [["register_events"]]
	var waiting: Dictionary = state.source_game_service_init_state(false)
	proof["init_not_loaded_waits"] = waiting.get("waits_for_client_load") == true
	proof["init_not_loaded_not_registered"] = waiting.get("registered_now") == false
	proof["init_not_loaded_calls"] = waiting.get("calls") == [["events_on", "ClientLoadEvent", "register_events"]]
	proof["init_echoes_flag_loaded"] = loaded.get("client_loaded") == true
	proof["init_echoes_flag_not_loaded"] = waiting.get("client_loaded") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GameServiceInitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
