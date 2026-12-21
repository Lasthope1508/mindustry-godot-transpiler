extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_logic_filter_options_state("print 1", true)
	var opts: Array = r0.get("options")
	proof["count_two"] = r0.get("count") == 2 and opts.size() == 2
	proof["code_option_first"] = opts[0].get("kind") == "custom"
	proof["pencil_button"] = opts[0].get("button_icon") == "pencil" and opts[0].get("icon_size") == "iconSmall" and opts[0].get("pad") == 4 and opts[0].get("margin") == 12.0
	proof["dialog_args"] = opts[0].get("dialog_code") == "print 1" and opts[0].get("dialog_executor") == null and opts[0].get("dialog_flag") == true and opts[0].get("dialog_setter") == "set_code"
	proof["code_label"] = opts[0].get("label") == "@filter.option.code"
	proof["toggle_loop"] = opts[1].get("kind") == "toggle" and opts[1].get("name") == "loop"
	proof["loop_value"] = opts[1].get("value") == true
	var r1 := state.source_logic_filter_options_state(null, false)
	proof["null_code"] = r1.get("options")[0].get("dialog_code") == null and r1.get("options")[1].get("value") == false
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_LOGIC_FILTER_OPTIONS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
