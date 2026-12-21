extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var nested: Dictionary = {"x": 1}
	var fields: Dictionary = {"seed": 7, "nested": nested}
	var r0 := state.source_generate_filter_copy_state(fields, false)
	proof["shallow_copy"] = r0.get("copy") == fields and r0.get("shallow") == true
	r0["copy"]["seed"] = 9
	proof["top_level_independent"] = fields.get("seed") == 7
	r0["copy"]["nested"]["x"] = 2
	proof["nested_shared"] = nested.get("x") == 2
	var r1 := state.source_generate_filter_copy_state({}, false)
	proof["empty_fields"] = r1.get("copy") == {} and r1.get("completed") == true
	var r2 := state.source_generate_filter_copy_state(fields, true)
	proof["throw_wraps"] = r2.get("copy") == null and r2.get("completed") == false
	proof["throw_message"] = r2.get("error") == "java is the best language"
	proof["throw_cause"] = r2.get("cause") == "CloneNotSupportedException"
	proof["completed_flags"] = r0.get("completed") == true and r0.get("error") == null and r0.get("cause") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_GENERATE_FILTER_COPY_PROOF " + JSON.stringify(proof))
	get_tree().quit()
