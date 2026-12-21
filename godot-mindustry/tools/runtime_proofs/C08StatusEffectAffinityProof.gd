extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_status_effect_affinity_state("burning", "wet", "handler1", [], [], {})
	proof["both_directions_added"] = r0.get("affinities") == ["wet"] and r0.get("effect_affinities") == ["burning"] and r0.get("error") == null
	proof["trans_handler_stored"] = r0.get("transitions") == {"wet": "handler1"}
	var r1 := state.source_status_effect_affinity_state("burning", "wet", "handler2", ["wet"], ["burning"], {"wet": "handler1"})
	proof["duplicate_add_noop"] = r1.get("affinities") == ["wet"] and r1.get("effect_affinities") == ["burning"]
	proof["handler_overwritten"] = r1.get("transitions") == {"wet": "handler2"}
	var r2 := state.source_status_effect_affinity_state("burning", null, "handler1", [], null, {})
	proof["null_effect_error"] = r2.get("affinities") == [] and str(r2.get("error")).begins_with("NullPointerException")
	proof["null_trans_not_reached"] = r2.get("transitions") == {}
	var r3 := state.source_status_effect_affinity_state("burning", "wet", null, [], [], {})
	proof["null_handler_stored"] = r3.get("transitions").has("wet") and r3.get("transitions").get("wet") == null
	var inp: Array = []
	var inp_t: Dictionary = {}
	var r4 := state.source_status_effect_affinity_state("burning", "wet", "h", inp, [], inp_t)
	proof["input_not_mutated"] = inp == [] and inp_t == {}
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STATUS_EFFECT_AFFINITY_PROOF " + JSON.stringify(proof))
	get_tree().quit()
