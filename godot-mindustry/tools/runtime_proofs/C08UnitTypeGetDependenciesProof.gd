extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var blocks: Array = [{"block": "recon", "is_reconstructor": true, "upgrades": [["dagger", "mace"]]}]
	var r0 := state.source_unit_type_get_dependencies_state(blocks, [], "mace")
	proof["reconstructor_match"] = r0.get("dependencies") == ["recon"] and r0.get("error") == null
	var r1 := state.source_unit_type_get_dependencies_state([{"block": "press", "is_reconstructor": false, "upgrades": [["dagger", "mace"]]}], [], "mace")
	proof["non_reconstructor_skipped"] = r1.get("dependencies") == []
	var r2 := state.source_unit_type_get_dependencies_state(blocks, [], "dagger")
	proof["recipe_result_only"] = r2.get("dependencies") == []
	var dup: Array = [{"block": "recon", "is_reconstructor": true, "upgrades": [["a", "mace"], ["b", "mace"]]}]
	var r3 := state.source_unit_type_get_dependencies_state(dup, [], "mace")
	proof["duplicate_recipes_kept"] = r3.get("dependencies") == ["recon", "recon"]
	var r4 := state.source_unit_type_get_dependencies_state(blocks, [{"item": "copper", "amount": 10}, {"item": "lead", "amount": 5}], "mace")
	proof["research_items_after_blocks"] = r4.get("dependencies") == ["recon", "copper", "lead"] and r4.get("ops") == [["cons_get", "recon"], ["cons_get", "copper"], ["cons_get", "lead"]]
	var r5 := state.source_unit_type_get_dependencies_state([], [], "mace")
	proof["no_match_empty"] = r5.get("dependencies") == [] and r5.get("ops") == []
	var short_blocks: Array = [{"block": "recon", "is_reconstructor": true, "upgrades": [["a", "mace"], ["only"]]}]
	var r6 := state.source_unit_type_get_dependencies_state(short_blocks, [{"item": "copper"}], "mace")
	proof["short_recipe_error_prefix"] = r6.get("dependencies") == ["recon"] and str(r6.get("error")).begins_with("ArrayIndexOutOfBoundsException")
	var r7 := state.source_unit_type_get_dependencies_state(blocks, [{"item": "copper"}, null], "mace")
	proof["null_stack_error_prefix"] = r7.get("dependencies") == ["recon", "copper"] and str(r7.get("error")).begins_with("NullPointerException")
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_UNIT_TYPE_GET_DEPENDENCIES_PROOF " + JSON.stringify(proof))
	get_tree().quit()
