extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var sentinel := {"no_sensed": true}
	var r0 := state.source_liquid_sense_object_state("name", "water", sentinel)
	proof["name_sensor"] = r0.get("sense_object") == "water"
	var r1 := state.source_liquid_sense_object_state("color", "water", sentinel)
	proof["other_sensor_sentinel"] = is_same(r1.get("sense_object"), sentinel)
	var r2 := state.source_liquid_sense_object_state("id", "water", sentinel)
	proof["id_sensor_sentinel"] = is_same(r2.get("sense_object"), sentinel)
	var r3 := state.source_liquid_sense_object_state("", "water", sentinel)
	proof["empty_sensor_sentinel"] = is_same(r3.get("sense_object"), sentinel)
	var r4 := state.source_liquid_sense_object_state("NAME", "water", sentinel)
	proof["case_sensitive"] = is_same(r4.get("sense_object"), sentinel)
	var r5 := state.source_liquid_sense_object_state("name", null, sentinel)
	proof["null_name"] = r5.get("sense_object") == null
	var r6 := state.source_liquid_sense_object_state("name", "", sentinel)
	proof["empty_name"] = r6.get("sense_object") == ""
	var r7 := state.source_liquid_sense_object_state("liquid", "water", null)
	proof["null_sentinel"] = r7.get("sense_object") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_LIQUID_SENSE_OBJECT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
