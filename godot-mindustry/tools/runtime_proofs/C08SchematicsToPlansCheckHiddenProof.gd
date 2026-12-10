extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Schematics.toPlans(Schematic, int, int, boolean) (N2659):
	# Schematics.java:287-289:
	# public Seq<BuildPlan> toPlans(Schematic schem, int x, int y, boolean checkHidden){
	# return schem.tiles.map(t -> new BuildPlan(t.x + x - schem.width/2, t.y + y - schem.height/2, t.rotation, t.block, t.config))
	# .removeAll(s -> (checkHidden && !s.block.isVisible() && !(s.block instanceof CoreBlock)) || !s.block.unlockedNow()).sort(Structs.comparingInt(s -> -s.block.schematicPriority));
	# }
	# Frame: per-tile dicts carry the precomputed
	# visibility / core / unlocked / priority.
	# Schem 4 wide, 2 high, centered on (10, 10).

	var tiles: Array = [
		{"x": 0, "y": 0, "rotation": 0, "block": "first-wall", "config": null, "is_visible": true, "is_core_block": false, "unlocked_now": true, "schematic_priority": 5},
		{"x": 1, "y": 0, "rotation": 0, "block": "second-wall", "config": null, "is_visible": true, "is_core_block": false, "unlocked_now": true, "schematic_priority": 5},
		{"x": 2, "y": 0, "rotation": 0, "block": "hidden-wall", "config": null, "is_visible": false, "is_core_block": false, "unlocked_now": true, "schematic_priority": 3},
		{"x": 3, "y": 0, "rotation": 0, "block": "core", "config": null, "is_visible": false, "is_core_block": true, "unlocked_now": true, "schematic_priority": 9},
		{"x": 0, "y": 1, "rotation": 0, "block": "locked-wall", "config": null, "is_visible": true, "is_core_block": false, "unlocked_now": false, "schematic_priority": 7},
	]
	var unchecked: Dictionary = state.source_schematics_to_plans_check_hidden_state(tiles, 4, 2, 10, 10, false)
	var unchecked_blocks: Array = []
	for plan in unchecked.get("plans", []):
		unchecked_blocks.append(plan["block"])
	proof["plans_check_hidden_false_keeps_hidden"] = unchecked_blocks.has("hidden-wall")
	var checked: Dictionary = state.source_schematics_to_plans_check_hidden_state(tiles, 4, 2, 10, 10, true)
	var checked_blocks: Array = []
	for plan in checked.get("plans", []):
		checked_blocks.append(plan["block"])
	proof["plans_check_hidden_true_removes_hidden"] = not checked_blocks.has("hidden-wall")
	proof["plans_core_kept_when_hidden"] = checked_blocks.has("core") and unchecked_blocks.has("core")
	proof["plans_locked_removed_even_when_visible"] = not checked_blocks.has("locked-wall") and not unchecked_blocks.has("locked-wall")
	proof["plans_sorted_by_priority_desc"] = checked_blocks == ["core", "first-wall", "second-wall"]
	proof["plans_tie_keeps_tile_order"] = checked_blocks[1] == "first-wall" and checked_blocks[2] == "second-wall"
	proof["plans_returns_one_key_envelope"] = checked.size() == 1 and checked.has("plans")
	var again: Dictionary = state.source_schematics_to_plans_check_hidden_state(tiles, 4, 2, 10, 10, true)
	proof["plans_deterministic"] = again == checked

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsToPlansCheckHiddenProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
