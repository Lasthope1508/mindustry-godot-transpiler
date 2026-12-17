extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var cached := {"id": "cached"}
	var schem := {"width": 2, "height": 1, "tiles": [{"x": 0, "y": 0, "size": 2, "rotation": 1, "block": "duo", "config": null}, {"x": 1, "y": 0, "size": 1, "rotation": 0, "block": "wall", "config": 7}]}
	var hit: Dictionary = state.source_schematics_get_buffer_state(false, 99999, {"a": cached}, ["a"], 1, "a", schem, 2, 4, 8, 16, 12, {"id": "new"}, 5000, 100)
	proof["schematics_get_buffer_cached_identity"] = is_same(hit.get("buffer"), cached) and hit.get("ops", [1]).is_empty() and hit.get("cleared_count") == 0 and hit.get("last_clear_time") == 100
	var b1 := {"id": "b1"}
	var b2 := {"id": "b2"}
	var b3 := {"id": "b3"}
	var cleared: Dictionary = state.source_schematics_get_buffer_state(true, 2001, {"a": b1, "b": b2, "c": b3}, ["a", "b", "c"], 1, "c", schem, 2, 4, 8, 16, 12, {"id": "new"}, 5000, 100)
	proof["schematics_get_buffer_clear_disposes_oldest"] = cleared.get("cleared_count") == 2 and cleared.get("ops") == [["dispose", "a"], ["dispose", "b"]] and is_same(cleared.get("buffer"), b3) and cleared.get("last_clear_time") == 5000 and cleared.get("previews", {}).size() == 1
	var at_limit: Dictionary = state.source_schematics_get_buffer_state(true, 2000, {"a": b1, "b": b2}, ["a", "b"], 1, "b", schem, 2, 4, 8, 16, 12, {"id": "new"}, 5000, 100)
	var at_cap: Dictionary = state.source_schematics_get_buffer_state(true, 99999, {"a": b1}, ["a"], 1, "a", schem, 2, 4, 8, 16, 12, {"id": "new"}, 5000, 100)
	var desktop: Dictionary = state.source_schematics_get_buffer_state(false, 99999, {"a": b1, "b": b2}, ["a", "b"], 1, "b", schem, 2, 4, 8, 16, 12, {"id": "new"}, 5000, 100)
	proof["schematics_get_buffer_clear_guards"] = at_limit.get("cleared_count") == 0 and at_cap.get("cleared_count") == 0 and desktop.get("cleared_count") == 0 and at_limit.get("last_clear_time") == 100 and desktop.get("last_clear_time") == 100
	var fresh := {"id": "fresh"}
	var miss: Dictionary = state.source_schematics_get_buffer_state(false, 0, {}, [], 1, "s", schem, 2, 4, 8, 16, 12, fresh, 5000, 100)
	var ops: Array = miss.get("ops", [])
	proof["schematics_get_buffer_miss_dims"] = ops[3] == ["new_buffer", 16, 12] and ops[6] == ["proj_ortho", 0, 0, 16, 12] and ops.has(["tr1_set", 0, 0, 4, 3]) and ops.has(["rect", 8.0, 6.0, 16, -12])
	var squares: Array = ops.filter(func(op): return op[0] == "fill_square")
	proof["schematics_get_buffer_shadow_squares"] = squares == [["fill_square", 1.5, 1.5, 0.5], ["fill_square", 1.5, 2.5, 0.5], ["fill_square", 2.5, 1.5, 0.5], ["fill_square", 2.5, 2.5, 0.5], ["fill_square", 2.5, 1.5, 0.5]]
	var region_at: int = ops.find(["plan_region", 0, 1.0, false])
	var top_at: int = ops.find(["plan_config_top", 0])
	proof["schematics_get_buffer_plan_order"] = region_at > 0 and ops.find(["plan_region", 1, 1.0, false]) == region_at + 1 and top_at == region_at + 2 and ops.has(["trans_scale_translate", 0.5, 0.5, 12.0, 12.0]) and ops[0] == ["blend"] and ops[1] == ["reset"]
	proof["schematics_get_buffer_put_and_return"] = is_same(miss.get("buffer"), fresh) and is_same(miss.get("previews", {}).get("s"), fresh) and ops[ops.size() - 1] == ["put", "s"] and ops[ops.size() - 2] == ["restore_proj_trans"]
	proof["schematics_get_buffer_keys"] = miss.keys() == ["buffer", "ops", "previews", "last_clear_time", "cleared_count"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsGetBufferProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
