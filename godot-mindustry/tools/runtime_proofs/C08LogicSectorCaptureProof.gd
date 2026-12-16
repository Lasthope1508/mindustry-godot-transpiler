extends Node

const state := preload("res://src/game/SourceGameLoopRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_logic_sector_capture_state(null, false, false)
	proof["sc_null_sector_early_return"] = r0.get("disable_world_processors") == false and r0.get("saved") == false and not r0.get("ops").has(["clear_objectives"])
	proof["sc_waves_off_always"] = r0.get("waves") == false and r0.get("attack_mode") == false
	var r1: Dictionary = state.source_logic_sector_capture_state({"name": "groundZero", "was_captured": false}, false, false)
	proof["sc_initial_first_capture"] = r1.get("initial") == true and r1.get("was_captured") == true
	var r2: Dictionary = state.source_logic_sector_capture_state({"name": "groundZero", "was_captured": true}, false, false)
	proof["sc_initial_recapture"] = r2.get("initial") == false
	proof["sc_event_before_attack_off"] = r1.get("ops").find(["fire_sector_capture_event", "groundZero", true]) < r1.get("ops").find(["attack_mode", false]) and r1.get("ops").find(["attack_mode", false]) < r1.get("ops").find(["clear_objectives"])
	proof["sc_processors_disabled"] = r1.get("disable_world_processors") == true
	var r3: Dictionary = state.source_logic_sector_capture_state({"name": "s", "was_captured": false}, true, false)
	proof["sc_save_headless_skip"] = r3.get("saved") == false and r3.get("net_client_checked") == false
	var r4: Dictionary = state.source_logic_sector_capture_state({"name": "s", "was_captured": false}, false, true)
	proof["sc_save_client_skip"] = r4.get("saved") == false and r4.get("net_client_checked") == true and r1.get("saved") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LogicSectorCaptureProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
