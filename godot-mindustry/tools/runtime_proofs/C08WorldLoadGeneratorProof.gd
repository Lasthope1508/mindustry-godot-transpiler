extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var t0: Dictionary = {"width": 2, "height": 2, "tiles": [null, null, null, null]}
	var r0: Dictionary = state.source_world_load_generator_state(3, 2, t0, false, null)
	proof["lg_ops_order"] = r0.get("ops") == [["begin_map_load"], ["resize", 3, 2], ["generator_get", 3, 2], ["end_map_load"]] and r0.get("end_called") == true and r0.get("generating") == false
	proof["lg_resize_new_grid"] = r0.get("tiles").get("width") == 3 and r0.get("tiles").get("tiles").size() == 6
	var r1: Dictionary = state.source_world_load_generator_state(2, 2, t0, false, null)
	proof["lg_same_dims_no_resize"] = r1.get("tiles").get("tiles").size() == 4 and r1.get("throws") == false
	var r2: Dictionary = state.source_world_load_generator_state(2, 2, t0, true, "genfail")
	proof["lg_generator_throw_skips_end"] = r2.get("throws") == true and r2.get("end_called") == false and not r2.get("ops").has(["end_map_load"])
	var r3: Dictionary = state.source_world_load_generator_state(-1, 2, t0, false, null)
	proof["lg_resize_throw_skips_generator"] = r3.get("throws") == true and r3.get("ops") == [["begin_map_load"], ["resize", -1, 2]]
	proof["lg_generating_stays_on_throw"] = r2.get("generating") == true and r3.get("generating") == true
	proof["lg_error_passthrough"] = r2.get("error") == "genfail" and r0.get("error") == null
	proof["lg_tiles_identity_dims"] = r1.get("tiles").get("width") == 2 and r1.get("tiles").get("height") == 2
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldLoadGeneratorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
