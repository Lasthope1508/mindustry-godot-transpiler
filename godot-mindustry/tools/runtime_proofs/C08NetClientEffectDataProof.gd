extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var effect: Dictionary = {"name": "fx"}
	var color: Dictionary = {"rgba": [1.0, 0.5, 0.25, 1.0]}
	var data: Dictionary = {"payload": 7}
	var r1: Dictionary = state.source_net_client_effect_data_state(effect, 3.0, -2.0, 45.0, color, data)
	proof["fired_basic"] = r1.get("fired") == true
	var r2: Dictionary = state.source_net_client_effect_data_state(null, 3.0, -2.0, 45.0, color, data)
	proof["null_guard"] = r2.get("fired") == false and r2.get("effect") == null
	proof["data_identity"] = is_same(r1.get("data"), data)
	proof["color_identity"] = is_same(r1.get("color"), color)
	var r3: Dictionary = state.source_net_client_effect_data_state(effect, 3.0, -2.0, 45.0, color, null)
	proof["null_data_fires"] = r3.get("fired") == true and r3.get("data") == null
	proof["xy_kept"] = r1.get("x") == 3.0 and r1.get("y") == -2.0
	proof["effect_identity"] = is_same(r1.get("effect"), effect)
	proof["rotation_kept"] = r1.get("rotation") == 45.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientEffectDataProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
