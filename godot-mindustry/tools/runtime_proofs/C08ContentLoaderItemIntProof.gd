extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["key_1"] = state.source_content_loader_item_int_state(1, [["copper", "lead"]], null).get("content") == "lead"
	proof["key_2"] = state.source_content_loader_item_int_state(0, [["copper", "lead"]], null).get("content") == "copper"
	proof["key_3"] = state.source_content_loader_item_int_state(2, [["copper", "lead"]], null).get("content") == null
	proof["key_4"] = state.source_content_loader_item_int_state(-1, [["copper", "lead"]], null).get("content") == null
	proof["key_5"] = state.source_content_loader_item_int_state(-1, [["copper"]], [["mapped"]]).get("content") == null
	proof["key_6"] = state.source_content_loader_item_int_state(0, [["copper"]], [["mapped"]]).get("content") == "mapped"
	proof["key_7"] = state.source_content_loader_item_int_state(5, [["copper"]], [["mapped"]]).get("content") == "copper"
	proof["key_8"] = state.source_content_loader_item_int_state(0, [["copper"]], [[]]).get("content") == "copper"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_CONTENT_LOADER_ITEM_INT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
