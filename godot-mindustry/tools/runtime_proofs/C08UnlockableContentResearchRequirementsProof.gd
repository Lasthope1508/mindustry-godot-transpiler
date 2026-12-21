extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	proof["key_1"] = state.source_unlockable_content_research_requirements_state([]).get("requirements") == []
	proof["key_2"] = state.source_unlockable_content_research_requirements_state([]).get("requirements").size() == 0
	var e: Array = []
	proof["key_3"] = is_same(state.source_unlockable_content_research_requirements_state(e).get("requirements"), e)
	proof["key_4"] = state.source_unlockable_content_research_requirements_state(["x"]).get("requirements") == ["x"]
	proof["key_5"] = state.source_unlockable_content_research_requirements_state([]).keys() == ["requirements"]
	proof["key_6"] = state.source_unlockable_content_research_requirements_state([]).get("requirements") is Array
	proof["key_7"] = state.source_unlockable_content_research_requirements_state([1, 2]).get("requirements").size() == 2
	proof["key_8"] = state.source_unlockable_content_research_requirements_state([]).get("missing") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNLOCKABLE_CONTENT_RESEARCH_REQUIREMENTS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
