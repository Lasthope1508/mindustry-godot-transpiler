extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var effect: Dictionary = {"name": "fx"}
	var color: Dictionary = {"rgba": [1.0, 0.5, 0.25, 1.0]}
	var r1: Dictionary = state.source_net_client_effect_reliable_state(effect, 3.0, -2.0, 45.0, color)
	proof["delegates_fired"] = r1.get("fired") == true
	var r2: Dictionary = state.source_net_client_effect_reliable_state(null, 3.0, -2.0, 45.0, color)
	proof["null_guard"] = r2.get("fired") == false and r2.get("effect") == null
	proof["color_identity"] = is_same(r1.get("color"), color)
	var r3: Dictionary = state.source_net_client_effect_state(effect, 3.0, -2.0, 45.0, color)
	proof["matches_effect"] = r3.get("fired") == r1.get("fired") and r3.get("x") == r1.get("x") and r3.get("rotation") == r1.get("rotation")
	proof["xy_kept"] = r1.get("x") == 3.0 and r1.get("y") == -2.0
	proof["effect_identity"] = is_same(r1.get("effect"), effect)
	proof["rotation_kept"] = r1.get("rotation") == 45.0
	proof["no_data_key"] = not r1.has("data")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientEffectReliableProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
