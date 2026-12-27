extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"name": "weapon"}
	d.merge(over, true)
	return state.source_weapon_to_string_state(d["name"])


func _ready() -> void:
	var proof: Dictionary = {}
	proof["null_name_returns_weapon"] = _run({"name": null}).get("result") == "Weapon"
	proof["empty_name_returns_weapon"] = _run({"name": ""}).get("result") == "Weapon"
	proof["named_returns_prefixed"] = _run({}).get("result") == "Weapon: weapon"
	proof["spaces_only_name_kept"] = _run({"name": "   "}).get("result") == "Weapon:    "
	proof["null_and_empty_flags"] = _run({"name": null}).get("name_null") == true and _run({"name": ""}).get("name_empty") == true
	proof["named_flags_clean"] = _run({}).get("name_null") == false and _run({}).get("name_empty") == false
	proof["single_char_name"] = _run({"name": "x"}).get("result") == "Weapon: x"
	proof["name_with_markup_kept_verbatim"] = _run({"name": "[red]gun[]"}).get("result") == "Weapon: [red]gun[]"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WEAPON_TO_STRING_PROOF " + JSON.stringify(proof))
	get_tree().quit()
