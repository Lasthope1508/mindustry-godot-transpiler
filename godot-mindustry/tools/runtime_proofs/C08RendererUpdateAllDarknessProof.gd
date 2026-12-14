extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var result: Dictionary = state.source_renderer_update_all_darkness_state()
	var again: Dictionary = state.source_renderer_update_all_darkness_state()
	proof["renderer_update_all_darkness_ops_order"] = result.get("ops") == [["blocks_update_darkness"], ["minimap_update_all"]]
	proof["renderer_update_all_darkness_blocks_first"] = result.get("ops", []).front() == ["blocks_update_darkness"]
	proof["renderer_update_all_darkness_minimap_second"] = result.get("ops", []).back() == ["minimap_update_all"]
	proof["renderer_update_all_darkness_two_ops"] = result.get("ops", []).size() == 2
	proof["renderer_update_all_darkness_repeat_same"] = again.get("ops") == result.get("ops")
	proof["renderer_update_all_darkness_fresh_array"] = not is_same(result.get("ops"), again.get("ops"))
	proof["renderer_update_all_darkness_single_key"] = result.size() == 1 and result.has("ops")
	proof["renderer_update_all_darkness_op_shapes"] = result.get("ops", [])[0].size() == 1 and result.get("ops", [])[1].size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererUpdateAllDarknessProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
