extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_control_load_async_state(2.0, 305419896)
	proof["la_scl_reciprocal"] = r0.get("draw_scl") == 0.5
	var r1: Dictionary = state.source_control_load_async_state(4.0, 7)
	proof["la_scl_fraction"] = r1.get("draw_scl") == 0.25
	proof["la_set_catch_back"] = r0.get("ops")[1] == ["set_catch_back", true]
	proof["la_defaults_exact"] = r0.get("defaults") == [["ip", "localhost"], ["color-0", 305419896], ["name", ""], ["lastBuild", 0]]
	proof["la_defaults_order"] = r0.get("defaults")[0][0] == "ip" and r0.get("defaults")[3][0] == "lastBuild"
	proof["la_saves_load_last"] = r0.get("ops")[r0.get("ops").size() - 1] == ["saves_load"]
	proof["la_ops_order"] = r0.get("ops") == [["draw_scl", 0.5], ["set_catch_back", true], ["settings_defaults", r0.get("defaults")], ["saves_load"]]
	proof["la_rgba_passthrough"] = r1.get("defaults")[1] == ["color-0", 7]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlLoadAsyncProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
