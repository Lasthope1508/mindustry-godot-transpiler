extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var normal := state.source_fog_control_static_thread_run_state({})
	proof["wait_then_update"] = normal.get("updated") == true and normal.get("returned") == false
	var interrupted := state.source_fog_control_static_thread_run_state({"interrupted": true})
	proof["interrupted_returns"] = interrupted.get("returned") == true and interrupted.get("updated") == false and interrupted.get("loop_continues") == false
	var thrown := state.source_fog_control_static_thread_run_state({"update_throws": true})
	proof["update_throws_swallowed"] = thrown.get("updated") == true and thrown.get("loop_continues") == true and thrown.get("ops").has("swallow_exception")
	proof["no_stack_trace"] = not thrown.get("ops").has("print_stack_trace")
	proof["one_iteration_only"] = normal.get("ops").count("update_static") == 1
	proof["wait_before_update"] = normal.get("ops").find("wait_notify_static") < normal.get("ops").find("update_static")
	proof["returned_no_loop"] = interrupted.get("ops") == ["wait_notify_static", "return"]
	proof["ops_order"] = normal.get("ops") == ["wait_notify_static", "update_static"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlStaticThreadRunProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
