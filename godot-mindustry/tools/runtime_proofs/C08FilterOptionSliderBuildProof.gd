extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var label_base: Dictionary = state.source_filter_option_slider_build_state("radius", false, 2.5, 0.0, 10.0, 0.05, true)
	proof["slider_build_label_branch"] = label_base.get("base_kind") == "label" and label_base.get("ops")[0] == ["label_new", "@filter.option.radius"] and label_base.get("ops")[1] == ["label_wrap", true] and label_base.get("ops")[2] == ["label_style", "outlineLabel"]
	var table_base: Dictionary = state.source_filter_option_slider_build_state("radius", true, 2.5, 0.0, 10.0, 0.05, false)
	proof["slider_build_table_branch"] = table_base.get("base_kind") == "table" and table_base.get("ops")[0] == ["table_new", 11.0, 11.0] and table_base.get("ops")[2] == ["table_label_auto_fixed", 2.5, 2, "outlineLabel", "right", "right", 6]
	proof["slider_build_getter_count"] = label_base.get("getter_evaluations") == 1 and table_base.get("getter_evaluations") == 2
	proof["slider_build_slider_ops"] = label_base.get("ops").has(["base_touchable", "disabled"]) and label_base.get("ops").has(["slider_new", 0.0, 10.0, 0.05, false]) and label_base.get("ops").has(["slider_moved", "setter"]) and label_base.get("ops").has(["slider_set_value", 2.5])
	proof["slider_build_changed_branch"] = label_base.get("ops").has(["slider_changed", "changed"]) and not label_base.get("ops").has(["slider_released", "changed"])
	proof["slider_build_released_branch"] = table_base.get("ops").has(["slider_released", "changed"]) and not table_base.get("ops").has(["slider_changed", "changed"])
	var last_label: Array = label_base.get("ops")[label_base.get("ops").size() - 1]
	var last_table: Array = table_base.get("ops")[table_base.get("ops").size() - 1]
	proof["slider_build_stack_op"] = last_label == ["table_stack", "slider", "base", 2, 3, true, true] and last_table == last_label
	proof["slider_build_keys"] = label_base.keys() == ["ops", "base_kind", "getter_evaluations"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FilterOptionSliderBuildProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
