extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- StatusEffect.init(Runnable) (N2701, core/src/mindustry/type/StatusEffect.java)
	var r: Dictionary = state.source_status_effect_init_runnable_state("run-token", "old-token")
	proof["status_effect_init_runnable_stored"] = r.get("initblock") == "run-token"
	proof["status_effect_init_runnable_replaced"] = r.get("replaced") == true
	proof["status_effect_init_runnable_first_set"] = state.source_status_effect_init_runnable_state("run", null).get("replaced") == false
	proof["status_effect_init_runnable_null_clears"] = state.source_status_effect_init_runnable_state(null, "old").get("initblock") == null
	proof["status_effect_init_runnable_null_replaced"] = state.source_status_effect_init_runnable_state(null, "old").get("replaced") == true
	proof["status_effect_init_runnable_result_keys"] = r.size() == 2 and r.has("initblock")
	proof["status_effect_init_runnable_not_invoked"] = r.get("initblock") == "run-token" and r.size() == 2
	proof["status_effect_init_runnable_deterministic"] = state.source_status_effect_init_runnable_state("run-token", "old").get("initblock") == "run-token"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StatusEffectInitRunnableProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
