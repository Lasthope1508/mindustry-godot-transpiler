extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_status_effect_draw_state(null)
	proof["null_unit_no_op"] = r1.get("ops") == [] and r1.get("thrown_error") == null and r1.get("thrown_stage") == null
	var r2: Dictionary = state.source_status_effect_draw_state("unit_token")
	proof["token_unit_no_op"] = r2.get("ops") == [] and r2.get("thrown_error") == null
	proof["ops_always_empty"] = r1.get("ops") == [] and r2.get("ops") == []
	proof["never_throws"] = r1.get("thrown_stage") == null and r2.get("thrown_stage") == null
	var r3: Dictionary = state.source_status_effect_draw_timed_state(null, 1.5, true)
	proof["asymmetry_vs_timed_delegate"] = r3.get("thrown_error") == "DrawThrow" and r1.get("thrown_error") == null
	proof["unit_ignored"] = r1 == r2
	proof["empty_body_no_reset"] = not r2.get("ops").has(["draw_reset"])
	proof["matches_shape"] = r1.has("ops") and r1.has("thrown_error") and r1.has("thrown_stage")
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STATUS_EFFECT_DRAW_PROOF " + JSON.stringify(proof))
	get_tree().quit()
