extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var blocks: Array = [{"name": "stone", "is_floor": true, "in_editor": true, "floor_name": "stone", "decoration_name": "stone-boulder"}, {"name": "wall", "is_floor": false, "in_editor": true, "floor_name": "wall", "decoration_name": "x"}, {"name": "hidden", "is_floor": true, "in_editor": false, "floor_name": "hidden", "decoration_name": "y"}, {"name": "plain", "is_floor": true, "in_editor": true, "floor_name": "plain", "decoration_name": "air"}]
	var r: Dictionary = state.source_maps_read_filters_state(false, "", blocks, null, false, [{"type": "ore", "ore": "copper"}])
	proof["read_filters_default_scatter"] = r.get("filters").size() == 2 and r.get("filters")[0].get("type") == "scatter" and r.get("filters")[0].get("flooronto") == "stone" and r.get("filters")[0].get("block") == "stone-boulder"
	proof["read_filters_short_circuit"] = r.get("floor_checked") == 4 and r.get("editor_checked") == 3 and r.get("decoration_checked") == 2
	proof["read_filters_empty_string_default"] = state.source_maps_read_filters_state(true, "", blocks, ["json"], false, []).get("source") == "default"
	var j: Dictionary = state.source_maps_read_filters_state(true, "[{}]", blocks, ["json-filter"], false, [])
	proof["read_filters_json_result"] = j.get("source") == "json" and j.get("filters") == ["json-filter"] and j.get("floor_checked") == 0
	var t: Dictionary = state.source_maps_read_filters_state(true, "bad", blocks, null, true, [])
	proof["read_filters_json_throw_default"] = t.get("source") == "default_after_error" and t.get("ops").has(["print_stack_trace"]) and t.get("filters").size() == 1
	proof["read_filters_null_skips_json"] = not r.get("ops").has(["jsonio_read"])
	proof["read_filters_ores_appended"] = r.get("filters")[1].get("type") == "ore" and r.get("ops").has(["add_default_ores"])
	proof["read_filters_keys"] = r.keys() == ["filters", "ops", "source", "floor_checked", "editor_checked", "decoration_checked"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsReadFiltersProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
