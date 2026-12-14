extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var current: Dictionary = {"frames": "current"}
	var loaded: Dictionary = {"frames": "loaded"}
	var null_case: Dictionary = state.source_renderer_get_fluid_frames_state(false, false, null, loaded)
	proof["renderer_get_fluid_frames_null_reloads"] = null_case.get("reloaded") == true and is_same(null_case.get("fluid_frames"), loaded)
	var disposed: Dictionary = state.source_renderer_get_fluid_frames_state(true, true, current, loaded)
	proof["renderer_get_fluid_frames_disposed_reloads"] = disposed.get("reloaded") == true and is_same(disposed.get("fluid_frames"), loaded)
	var healthy: Dictionary = state.source_renderer_get_fluid_frames_state(true, false, current, loaded)
	proof["renderer_get_fluid_frames_present_keeps_identity"] = healthy.get("reloaded") == false and is_same(healthy.get("fluid_frames"), current)
	proof["renderer_get_fluid_frames_null_short_circuit"] = null_case.get("guard_evaluated") == 1
	proof["renderer_get_fluid_frames_healthy_no_ops"] = healthy.get("ops", [1]).is_empty()
	proof["renderer_get_fluid_frames_loaded_identity"] = is_same(disposed.get("fluid_frames"), loaded) and not is_same(disposed.get("fluid_frames"), current)
	proof["renderer_get_fluid_frames_guard_two_when_present"] = healthy.get("guard_evaluated") == 2 and disposed.get("guard_evaluated") == 2
	proof["renderer_get_fluid_frames_reload_op_shape"] = null_case.get("ops") == [["load_fluid_frames"]] and disposed.get("ops") == [["load_fluid_frames"]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererGetFluidFramesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
