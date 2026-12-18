extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_bullets_load_state(-1, null)
	proof["full_count_order"] = r0.get("assignments").size() == 6 and r0.get("assignments")[0] == "placeholder" and r0.get("assignments")[5] == "spaceLiquid" and r0.get("completed") == 6
	proof["placeholder_name_ohno"] = r0.get("content_names")[0] == "ohno" and r0.get("content_names")[1] == null
	proof["copy_legs"] = r0.get("types")[2] == "copy:damageLightning" and r0.get("types")[3] == "copy:damageLightning"
	proof["ground_before_air"] = r0.get("assignments").find("damageLightningGround") < r0.get("assignments").find("damageLightningAir")
	proof["fireball_before_space_liquid"] = r0.get("assignments")[4] == "fireball" and r0.get("types")[4] == "FireBulletType" and r0.get("types")[5] == "SpaceLiquidBulletType"
	var r1 := state.source_bullets_load_state(0, "boom")
	proof["throw_first_leg"] = r1.get("throws") == true and r1.get("error") == "boom" and r1.get("completed") == 0 and r1.get("assignments").size() == 1
	var r2 := state.source_bullets_load_state(5, "late")
	proof["throw_last_leg"] = r2.get("throws") == true and r2.get("completed") == 5 and r2.get("assignments").size() == 6
	var r3 := state.source_bullets_load_state(11, null)
	proof["no_throw_past_end"] = r3.get("throws") == false and r3.get("error") == null and r3.get("completed") == 6
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_BULLETS_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
