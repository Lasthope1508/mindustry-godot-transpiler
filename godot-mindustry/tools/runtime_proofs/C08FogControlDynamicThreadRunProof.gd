extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var cleared := {"bits": [true]}
	var normal := state.source_fog_control_dynamic_thread_run_state({"cleared": cleared})
	proof["wait_then_update"] = normal.get("updated") == true and normal.get("returned") == false
	var interrupted := state.source_fog_control_dynamic_thread_run_state({"interrupted": true, "cleared": cleared})
	proof["interrupted_returns"] = interrupted.get("returned") == true and interrupted.get("updated") == false and interrupted.get("loop_continues") == false
	var thrown := state.source_fog_control_dynamic_thread_run_state({"update_throws": true, "cleared": cleared})
	proof["update_throws_prints"] = thrown.get("ops").has("print_stack_trace") and thrown.get("loop_continues") == true
	proof["cleared_identity"] = is_same(normal.get("cleared"), cleared)
	proof["one_iteration_only"] = normal.get("ops").count("update_dynamic") == 1
	proof["wait_before_update"] = normal.get("ops").find("wait_notify_dynamic") < normal.get("ops").find("update_dynamic")
	proof["returned_no_loop"] = interrupted.get("ops") == ["wait_notify_dynamic", "return"]
	proof["ops_order"] = normal.get("ops") == ["wait_notify_dynamic", "update_dynamic"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlDynamicThreadRunProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
