extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var result: Dictionary = state.source_renderer_dispose_state()
	var again: Dictionary = state.source_renderer_dispose_state()
	proof["renderer_dispose_fires_event"] = result.get("ops") == [["fire_event", "DisposeEvent"]]
	proof["renderer_dispose_event_name"] = result.get("event") == "DisposeEvent"
	proof["renderer_dispose_single_op"] = result.get("ops", []).size() == 1
	proof["renderer_dispose_op_shape"] = result.get("ops", []).front() == ["fire_event", "DisposeEvent"]
	proof["renderer_dispose_repeat_same"] = again.get("ops") == result.get("ops") and again.get("event") == result.get("event")
	proof["renderer_dispose_fresh_array"] = not is_same(result.get("ops"), again.get("ops"))
	proof["renderer_dispose_two_keys"] = result.size() == 2 and result.has("ops") and result.has("event")
	proof["renderer_dispose_no_other_ops"] = result.get("ops", []).size() == 1 and result.get("ops", []).front()[0] == "fire_event"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererDisposeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
