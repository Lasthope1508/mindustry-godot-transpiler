extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- StatusEffect.init() (N2688, core/src/mindustry/type/StatusEffect.java)
	var ran: Dictionary = state.source_status_effect_init_state(true)
	proof["status_effect_init_runs_when_present"] = ran.get("initblock_ran") == true
	proof["status_effect_init_skips_when_null"] = state.source_status_effect_init_state(false).get("initblock_ran") == false
	proof["status_effect_init_result_keys"] = ran.size() == 1
	proof["status_effect_init_bool_type"] = typeof(ran.get("initblock_ran")) == TYPE_BOOL
	proof["status_effect_init_deterministic"] = state.source_status_effect_init_state(true).get("initblock_ran") == true
	proof["status_effect_init_present_again"] = state.source_status_effect_init_state(true).get("initblock_ran") != false
	proof["status_effect_init_null_again"] = state.source_status_effect_init_state(false).get("initblock_ran") != true
	proof["status_effect_init_key_present"] = ran.has("initblock_ran")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08StatusEffectInitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
