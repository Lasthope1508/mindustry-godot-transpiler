extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var entry: Dictionary = {"effect": "burning", "time": 10.0}
	var r0 := state.source_status_effect_apply_transition_state("unit1", "wet", entry, 3.5, {"wet": "handler1"})
	proof["handler_runs"] = r0.get("applied") == true and r0.get("handler") == "handler1"
	proof["handle_args_order"] = r0.get("ops") == [["handle", "unit1", entry, 3.5]]
	var r1 := state.source_status_effect_apply_transition_state("unit1", "wet", entry, 3.5, {})
	proof["absent_returns_false"] = r1.get("applied") == false and r1.get("ops") == [] and r1.get("handler") == null
	var r2 := state.source_status_effect_apply_transition_state("unit1", "wet", entry, 3.5, {"wet": null})
	proof["stored_null_returns_false"] = r2.get("applied") == false and r2.get("ops") == []
	var r3 := state.source_status_effect_apply_transition_state("unit1", "wet", entry, 3.5, {"freezing": "handler2"})
	proof["other_key_ignored"] = r3.get("applied") == false
	var r4 := state.source_status_effect_apply_transition_state("unit1", "wet", entry, -2.25, {"wet": "h"})
	proof["time_verbatim"] = r4.get("ops") == [["handle", "unit1", entry, -2.25]]
	proof["entry_identity"] = is_same(r0.get("ops")[0][2], entry)
	var inp: Dictionary = {"wet": "handler1"}
	var r5 := state.source_status_effect_apply_transition_state("unit1", "wet", entry, 1.0, inp)
	proof["transitions_not_mutated"] = inp == {"wet": "handler1"}
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STATUS_EFFECT_APPLY_TRANSITION_PROOF " + JSON.stringify(proof))
	get_tree().quit()
