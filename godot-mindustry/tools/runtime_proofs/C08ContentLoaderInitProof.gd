extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_content_loader_init_state(true)
	proof["content_loader_init_ops"] = r.get("ops") == [["initialize", "init"], ["initialize", "post_init"], ["logic_vars_init"], ["fire", "ContentInitEvent"]]
	var r2: Dictionary = state.source_content_loader_init_state(false)
	proof["content_loader_init_no_logic_vars"] = r2.get("ops") == [["initialize", "init"], ["initialize", "post_init"], ["fire", "ContentInitEvent"]]
	proof["content_loader_init_init_before_post_init"] = r.get("ops", [])[0] == ["initialize", "init"] and r.get("ops", [])[1] == ["initialize", "post_init"]
	proof["content_loader_init_fire_last"] = r.get("ops", []).back() == ["fire", "ContentInitEvent"]
	proof["content_loader_init_keys"] = r.keys() == ["ops"]
	proof["content_loader_init_repeatable"] = state.source_content_loader_init_state(true).get("ops") == r.get("ops")
	proof["content_loader_init_op_count"] = r.get("ops", []).size() == 4 and r2.get("ops", []).size() == 3
	proof["content_loader_init_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderInitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
