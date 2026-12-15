extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var tree: Dictionary = {"id": "tree"}
	var s1: Dictionary = {"id": 1}
	var s2: Dictionary = {"id": 2}
	var full: Dictionary = state.source_planet_init_state(null, tree, true, [s1, s2], true, 10.0, 20.0, 5.0)
	proof["planet_init_full"] = full.get("ops") == [["apply_default_rules"], ["load_rules"], ["load_stats"], ["find_tech_tree_root"], ["add_database_tab"], ["add_planet"], ["load_info", s1], ["load_info", s2], ["generate_sector", s1], ["generate_sector", s2], ["update_base_coverage"]] and is_same(full.get("tech_tree"), tree)
	var preset: Dictionary = state.source_planet_init_state(tree, null, true, [], false, 0.0, 1.0, 1.0)
	proof["planet_init_preset_tree"] = not preset.get("ops").has(["find_tech_tree_root"]) and preset.get("ops").has(["add_database_tab"])
	var none: Dictionary = state.source_planet_init_state(null, null, true, [], false, 0.0, 1.0, 1.0)
	proof["planet_init_find_null"] = none.get("tech_tree") == null and not none.get("ops").has(["add_database_tab"]) and none.get("ops").has(["find_tech_tree_root"])
	var noauto: Dictionary = state.source_planet_init_state(tree, null, false, [], false, 0.0, 1.0, 1.0)
	proof["planet_init_no_auto_assign"] = not noauto.get("ops").has(["add_database_tab"]) and not noauto.get("ops").has(["add_planet"])
	var nogen: Dictionary = state.source_planet_init_state(tree, null, false, [s1], false, 0.0, 1.0, 1.0)
	proof["planet_init_no_generator"] = nogen.get("ops").has(["load_info", s1]) and not nogen.get("ops").has(["generate_sector", s1]) and not nogen.get("ops").has(["update_base_coverage"])
	var keep: Dictionary = state.source_planet_init_state(tree, null, false, [], false, 100.0, 20.0, 5.0)
	proof["planet_init_clip_keeps_larger"] = keep.get("clip_radius") == 100.0
	proof["planet_init_clip_raised"] = full.get("clip_radius") == 25.5
	var empty: Dictionary = state.source_planet_init_state(tree, null, false, [], true, 0.0, 1.0, 1.0)
	proof["planet_init_no_sectors"] = empty.get("ops") == [["apply_default_rules"], ["load_rules"], ["load_stats"], ["update_base_coverage"]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetInitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
