extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_publishable_pre_publish_state()
	var r2: Dictionary = state.source_publishable_pre_publish_state()
	proof["ppp_true"] = r.get("pre_publish") == true
	proof["ppp_is_bool"] = r.get("pre_publish") is bool
	proof["ppp_repeat_true"] = r2.get("pre_publish") == true
	proof["ppp_single_key"] = r.size() == 1 and r.has("pre_publish")
	proof["ppp_no_error_key"] = not r.has("error")
	proof["ppp_result_is_dictionary"] = r is Dictionary
	proof["ppp_not_false"] = r.get("pre_publish") != false
	proof["ppp_key_present"] = r.has("pre_publish")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PublishablePrePublishProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
