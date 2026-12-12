extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _schem(name: String, core: String, size: int, width: int) -> Dictionary:
	return {"name": name, "width": width, "height": width, "tiles": [{"block": core, "is_core": true, "sandbox_only": false, "unlocked": true, "size": size}]}


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Schematics.loadLoadouts() (N2720): four defaults, customSchem false.
	var shard := _schem("basic-shard", "core-shard", 3, 5)
	var foundation := _schem("basic-foundation", "core-foundation", 4, 6)
	var nucleus := _schem("basic-nucleus", "core-nucleus", 5, 7)
	var bastion := _schem("basic-bastion", "core-bastion", 4, 6)
	var r := state.source_schematics_load_loadouts_state([shard, foundation, nucleus, bastion], {}, {}, 2)
	proof["all_four_defaults_cached"] = r.get("loadouts").size() == 4 and r.get("loadouts").get("core-nucleus", []).size() == 1
	proof["defaults_become_default_loadouts"] = is_same(r.get("default_loadouts").get("core-shard"), shard) and is_same(r.get("default_loadouts").get("core-bastion"), bastion)
	var a := _schem("a", "core-shard", 3, 5)
	var b := _schem("b", "core-shard", 3, 5)
	var ordered := state.source_schematics_load_loadouts_state([a, b], {}, {}, 2)
	proof["order_preserved_per_core"] = ordered.get("loadouts").get("core-shard", []).size() == 2 and is_same(ordered.get("loadouts").get("core-shard")[0], a) and is_same(ordered.get("default_loadouts").get("core-shard"), b)
	var no_core: Dictionary = {"name": "x", "width": 3, "height": 3, "tiles": [{"block": "conveyor", "is_core": false, "sandbox_only": false, "unlocked": true, "size": 1}]}
	var skipped := state.source_schematics_load_loadouts_state([no_core, shard], {}, {}, 2)
	proof["no_core_default_skipped"] = skipped.get("loadouts").size() == 1 and skipped.get("loadouts").has("core-shard")
	var big := _schem("big", "core-shard", 3, 99)
	var big_r := state.source_schematics_load_loadouts_state([big], {}, {}, 2)
	proof["oversize_non_custom_still_cached"] = big_r.get("loadouts").get("core-shard", []).size() == 1 and is_same(big_r.get("default_loadouts").get("core-shard"), big)
	var existing: Dictionary = {"core-shard": [a]}
	var kept := state.source_schematics_load_loadouts_state([shard], existing, {}, 2)
	proof["existing_entries_preserved"] = kept.get("loadouts").get("core-shard", []).size() == 2 and is_same(kept.get("loadouts").get("core-shard")[0], a)
	var empty := state.source_schematics_load_loadouts_state([], {"core-shard": [a]}, {}, 2)
	proof["empty_defaults_noop"] = empty.get("loadouts").get("core-shard", []).size() == 1 and empty.get("default_loadouts").is_empty()
	proof["input_not_mutated"] = existing.get("core-shard", []).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsLoadLoadoutsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
