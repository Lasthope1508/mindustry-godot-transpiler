extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var option := {"name": "radius", "display": false, "min": 1.0}
	var shown: Dictionary = state.source_filter_option_slider_display_state(option)
	proof["slider_display_sets_true"] = shown.get("display") == true and option.get("display") == true
	proof["slider_display_returns_same"] = is_same(shown.get("option"), option)
	var already := {"name": "x", "display": true}
	var shown2: Dictionary = state.source_filter_option_slider_display_state(already)
	proof["slider_display_already_true"] = shown2.get("display") == true and is_same(shown2.get("option"), already)
	proof["slider_display_keeps_fields"] = option.get("name") == "radius" and option.get("min") == 1.0
	var fresh := {"display": false}
	var shown3: Dictionary = state.source_filter_option_slider_display_state(fresh)
	proof["slider_display_mutates_in_place"] = fresh.get("display") == true and is_same(shown3.get("option"), fresh)
	proof["slider_display_keys"] = shown.keys() == ["option", "display"]
	var bare := {}
	var shown4: Dictionary = state.source_filter_option_slider_display_state(bare)
	proof["slider_display_false_to_true"] = bare.get("display") == true and shown4.get("display") == true
	var twice: Dictionary = state.source_filter_option_slider_display_state(option)
	proof["slider_display_idempotent"] = twice.get("display") == true and is_same(twice.get("option"), option)
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FilterOptionSliderDisplayProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
