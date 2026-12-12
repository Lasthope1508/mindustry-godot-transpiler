extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Schematic.Stile.set(Stile) (N2720)
	var target: Dictionary = {"block": "air", "x": 0, "y": 0, "config": null, "rotation": 0, "extra": "keep"}
	var other: Dictionary = {"block": "core-shard", "x": 3, "y": -2, "config": 42, "rotation": 1}
	var r: Dictionary = state.source_schematic_stile_set_state(target, other).get("stile")
	proof["block_from_other"] = r.get("block") == "core-shard"
	proof["xy_from_other"] = r.get("x") == 3 and r.get("y") == -2
	proof["config_from_other"] = r.get("config") == 42
	proof["rotation_from_other"] = r.get("rotation") == 1
	var null_other: Dictionary = {"block": "conveyor", "x": 1, "y": 1, "config": null, "rotation": 0}
	var rn: Dictionary = state.source_schematic_stile_set_state(r, null_other).get("stile")
	proof["null_config_from_other"] = rn.get("config") == null and rn.get("block") == "conveyor"
	var neg: Dictionary = {"block": "wall", "x": -5, "y": -7, "config": "cfg", "rotation": 3}
	var rg: Dictionary = state.source_schematic_stile_set_state(target, neg).get("stile")
	proof["negative_xy_from_other"] = rg.get("x") == -5 and rg.get("y") == -7 and rg.get("rotation") == 3
	proof["extra_target_keys_preserved"] = r.get("extra") == "keep"
	proof["input_not_mutated"] = target.get("block") == "air" and other.get("x") == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicStileSetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
