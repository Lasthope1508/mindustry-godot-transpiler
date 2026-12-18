extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_status_effects_load_state(-1, null)
	proof["full_count_order"] = r0.get("assignments").size() == 23 and r0.get("assignments")[0] == "none" and r0.get("assignments")[22] == "dynamic" and r0.get("completed") == 23
	proof["spore_slowed_name"] = r0.get("content_names")[11] == "spore-slowed"
	proof["electrified_before_spore"] = r0.get("assignments").find("electrified") == 10 and r0.get("assignments").find("sporeSlowed") == 11
	proof["init_pairs"] = r0.get("init_pairs").size() == 11 and r0.get("init_pairs")[0] == ["burning", "opposite", ["wet", "freezing"]]
	proof["tarred_affinities"] = r0.get("init_pairs")[10] == ["tarred", "affinity", ["melting", "burning"]]
	var r1 := state.source_status_effects_load_state(0, "boom")
	proof["throw_first_leg"] = r1.get("throws") == true and r1.get("error") == "boom" and r1.get("completed") == 0 and r1.get("assignments").size() == 1
	var r2 := state.source_status_effects_load_state(22, "late")
	proof["throw_last_leg"] = r2.get("throws") == true and r2.get("completed") == 22 and r2.get("assignments").size() == 23
	var r3 := state.source_status_effects_load_state(28, null)
	proof["no_throw_past_end"] = r3.get("throws") == false and r3.get("error") == null and r3.get("completed") == 23
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STATUS_EFFECTS_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
