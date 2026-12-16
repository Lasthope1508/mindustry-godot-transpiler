extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var a0: Dictionary = {"fluid-liquid-0": "l0", "fluid-liquid-1": "l1", "fluid-gas-0": "g0", "fluid-gas-1": "g1"}
	var r0: Dictionary = state.source_renderer_load_fluid_frames_state(a0, "err", 2)
	proof["lf_liquid_then_gas_order"] = r0.get("fluid_frames") == [["l0", "l1"], ["g0", "g1"]] and r0.get("throws") == false
	proof["lf_frame_names_exact"] = r0.get("ops") == [["atlas_find", "fluid-liquid-0"], ["atlas_find", "fluid-liquid-1"], ["atlas_find", "fluid-gas-0"], ["atlas_find", "fluid-gas-1"]]
	var r1: Dictionary = state.source_renderer_load_fluid_frames_state({"fluid-liquid-0": "l0"}, "err", 1)
	proof["lf_missing_uses_error_region"] = r1.get("fluid_frames") == [["l0"], ["err"]] and r1.get("throws") == false
	var r2: Dictionary = state.source_renderer_load_fluid_frames_state({"fluid-liquid-0": "l0", "fluid-liquid-1": "l1", "fluid-gas-0": "g0"}, null, 2)
	proof["lf_missing_no_error_throws_partial"] = r2.get("throws") == true and r2.get("error") == "IllegalArgumentException: The region \"fluid-gas-1\" does not exist!" and r2.get("fluid_frames") == [["l0", "l1"], ["g0", null]]
	var r3: Dictionary = state.source_renderer_load_fluid_frames_state({}, null, 0)
	proof["lf_zero_frames_empty_rows"] = r3.get("fluid_frames") == [[], []] and r3.get("ops").is_empty() and r3.get("throws") == false
	var r4: Dictionary = state.source_renderer_load_fluid_frames_state({}, "err", -1)
	proof["lf_negative_frames_throws"] = r4.get("throws") == true and r4.get("error") == "NegativeArraySizeException" and r4.get("fluid_frames").is_empty()
	var a5: Dictionary = {}
	for j in range(50):
		a5["fluid-liquid-" + str(j)] = "l" + str(j)
		a5["fluid-gas-" + str(j)] = "g" + str(j)
	var r5: Dictionary = state.source_renderer_load_fluid_frames_state(a5, null, 50)
	proof["lf_fifty_frames_default_size"] = r5.get("fluid_frames")[0].size() == 50 and r5.get("fluid_frames")[1][49] == "g49" and r5.get("ops").size() == 100
	proof["lf_input_not_mutated"] = a0.size() == 4 and a5.size() == 100
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererLoadFluidFramesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
