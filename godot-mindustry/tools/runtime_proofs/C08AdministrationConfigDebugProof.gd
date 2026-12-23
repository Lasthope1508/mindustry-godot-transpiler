extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_administration_config_debug_state(true)
	proof["debug_true"] = r0.get("debug") == true
	var r1 := state.source_administration_config_debug_state(false)
	proof["debug_false"] = r1.get("debug") == false
	proof["value_passthrough"] = r0.get("debug") == true and r1.get("debug") == false
	proof["idempotent"] = state.source_administration_config_debug_state(true).get("debug") == true
	proof["result_shape"] = r0.keys() == ["debug"] and r1.keys() == ["debug"]
	proof["bool_type"] = typeof(r0.get("debug")) == TYPE_BOOL and typeof(r1.get("debug")) == TYPE_BOOL
	proof["repeat_stable"] = state.source_administration_config_debug_state(false) == r1
	proof["no_ops"] = not r0.has("ops") and not r1.has("ops")
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_ADMINISTRATION_CONFIG_DEBUG_PROOF " + JSON.stringify(proof))
	get_tree().quit()
