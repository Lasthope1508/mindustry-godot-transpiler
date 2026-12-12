extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_net_client_sound_at_state("s", 10.0, -4.0, 2.0, 1.5, false)
	proof["played_basic"] = r1.get("played") == true and r1.get("volume") == 2.0 and r1.get("pitch") == 1.5
	var r2: Dictionary = state.source_net_client_sound_at_state("s", 0.0, 0.0, 100.0, 1.0, false)
	proof["volume_clamped_4"] = r2.get("volume") == 4.0
	var r3: Dictionary = state.source_net_client_sound_at_state("s", 0.0, 0.0, 1.0, 100.0, false)
	proof["pitch_clamped_20"] = r3.get("pitch") == 20.0
	var r4: Dictionary = state.source_net_client_sound_at_state(null, 0.0, 0.0, 100.0, 100.0, false)
	proof["guard_null_sound"] = r4.get("played") == false and r4.get("volume") == 100.0 and r4.get("pitch") == 100.0
	var r5: Dictionary = state.source_net_client_sound_at_state("s", 0.0, 0.0, 1.0, 1.0, true)
	proof["guard_headless"] = r5.get("played") == false
	var r6: Dictionary = state.source_net_client_sound_at_state("s", 0.0, 0.0, -3.0, -1.0, false)
	proof["negative_clamped_zero"] = r6.get("volume") == 0.0 and 1.0 / r6.get("volume") > 0.0 and r6.get("pitch") == 0.0 and 1.0 / r6.get("pitch") > 0.0
	proof["xy_kept"] = r1.get("x") == 10.0 and r1.get("y") == -4.0
	var r7: Dictionary = state.source_net_client_sound_at_state("s", 0.0, 0.0, NAN, NAN, false)
	proof["nan_propagates"] = is_nan(r7.get("volume")) and is_nan(r7.get("pitch"))

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientSoundAtProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
