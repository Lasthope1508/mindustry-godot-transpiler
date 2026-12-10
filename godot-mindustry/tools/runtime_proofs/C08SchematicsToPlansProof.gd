extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Schematics.toPlans(Schematic, int, int) (N2659):
	# Schematics.java:282-283:
	# public Seq<BuildPlan> toPlans(Schematic schem, int x, int y){
	# return toPlans(schem, x, y, true);
	# }
	# Frame: delegates to the 4-arg form with
	# checkHidden=true. Schem 4 wide, 2 high,
	# centered on (10, 10): tile (0, 0) lands at
	# (8, 9); the hidden core tile (3, 0) lands at
	# (11, 9) and sorts first on priority 9.

	var tiles: Array = [
		{"x": 0, "y": 0, "rotation": 0, "block": "copper-wall", "config": null, "is_visible": true, "is_core_block": false, "unlocked_now": true, "schematic_priority": 5},
		{"x": 1, "y": 0, "rotation": 1, "block": "lead-wall", "config": 5, "is_visible": true, "is_core_block": false, "unlocked_now": true, "schematic_priority": 3},
		{"x": 2, "y": 0, "rotation": 0, "block": "titanium-wall", "config": null, "is_visible": false, "is_core_block": false, "unlocked_now": true, "schematic_priority": 1},
		{"x": 3, "y": 0, "rotation": 0, "block": "core", "config": null, "is_visible": false, "is_core_block": true, "unlocked_now": true, "schematic_priority": 9},
		{"x": 0, "y": 1, "rotation": 0, "block": "locked-wall", "config": null, "is_visible": true, "is_core_block": false, "unlocked_now": false, "schematic_priority": 7},
	]
	var result: Dictionary = state.source_schematics_to_plans_state(tiles, 4, 2, 10, 10)
	var plans: Array = result.get("plans", [])
	var blocks: Array = []
	for plan in plans:
		blocks.append(plan["block"])
	proof["plans_centered_coordinates"] = plans.size() == 3 and plans[0]["x"] == 11 and plans[0]["y"] == 9 and plans[1]["x"] == 8 and plans[1]["y"] == 9
	proof["plans_hidden_tile_removed"] = not blocks.has("titanium-wall")
	proof["plans_core_kept_when_hidden"] = blocks.has("core")
	proof["plans_locked_tile_removed"] = not blocks.has("locked-wall")
	proof["plans_sorted_by_priority_desc"] = blocks == ["core", "copper-wall", "lead-wall"]
	proof["plans_config_preserved"] = plans[2]["config"] == 5 and plans[2]["rotation"] == 1
	proof["plans_returns_one_key_envelope"] = result.size() == 1 and result.has("plans")
	var again: Dictionary = state.source_schematics_to_plans_state(tiles, 4, 2, 10, 10)
	proof["plans_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsToPlansProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
