extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_net_client_sound_state("s", 2.0, 1.5, -0.5, false, 0.5)
	proof["played_basic"] = r1.get("played") == true and r1.get("volume") == 1.0 and r1.get("pitch") == 1.5 and r1.get("pan") == -0.5 and r1.get("loop") == false and r1.get("protect") == false
	var r2: Dictionary = state.source_net_client_sound_state("s", 100.0, 1.0, 0.0, false, 1.0)
	proof["volume_clamped_high"] = r2.get("volume") == 8.0
	var r3: Dictionary = state.source_net_client_sound_state("s", 1.0, 100.0, 0.0, false, 1.0)
	proof["pitch_clamped_high"] = r3.get("pitch") == 20.0
	var r4: Dictionary = state.source_net_client_sound_state("s", 2.0, 1.0, 0.0, false, 0.25)
	proof["volume_times_sfx"] = r4.get("volume") == 0.5
	var r5: Dictionary = state.source_net_client_sound_state(null, 100.0, 100.0, 0.0, false, 1.0)
	proof["guard_null_sound"] = r5.get("played") == false and r5.get("volume") == 100.0 and r5.get("pitch") == 100.0
	var r6: Dictionary = state.source_net_client_sound_state("s", 1.0, 1.0, 0.0, true, 1.0)
	proof["guard_headless"] = r6.get("played") == false
	var r7: Dictionary = state.source_net_client_sound_state("s", -3.0, -1.0, 0.0, false, 1.0)
	proof["negative_clamped_zero"] = r7.get("volume") == 0.0 and 1.0 / r7.get("volume") > 0.0 and r7.get("pitch") == 0.0 and 1.0 / r7.get("pitch") > 0.0
	var r8: Dictionary = state.source_net_client_sound_state("s", NAN, NAN, 0.0, false, 1.0)
	proof["nan_propagates"] = is_nan(r8.get("volume")) and is_nan(r8.get("pitch"))

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientSoundProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
