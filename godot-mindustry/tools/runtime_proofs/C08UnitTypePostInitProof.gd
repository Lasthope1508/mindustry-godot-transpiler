extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnitType.postInit() (N2687, core/src/mindustry/type/UnitType.java)
	var air: Dictionary = state.source_unit_type_post_init_state(null, true, false, null, "unit", ["serpulo"], [])
	proof["unit_type_post_init_air_tag"] = air.get("database_tag") == "unit-air"
	var naval: Dictionary = state.source_unit_type_post_init_state(null, false, true, null, "unit", [], [])
	proof["unit_type_post_init_naval_tag"] = naval.get("database_tag") == "unit-naval"
	var ground: Dictionary = state.source_unit_type_post_init_state(null, false, false, null, "unit", [], [])
	proof["unit_type_post_init_ground_tag"] = ground.get("database_tag") == "unit-ground"
	var kept: Dictionary = state.source_unit_type_post_init_state("custom", true, false, null, "unit", [], [])
	proof["unit_type_post_init_tag_kept"] = kept.get("database_tag") == "custom"
	var empty: Dictionary = state.source_unit_type_post_init_state("", false, true, null, "unit", [], [])
	proof["unit_type_post_init_empty_tag_defaults"] = empty.get("database_tag") == "unit-naval"
	proof["unit_type_post_init_category_default"] = air.get("database_category") == "unit"
	proof["unit_type_post_init_tabs_union_super"] = air.get("database_tabs") == ["serpulo"]
	var both_flags: Dictionary = state.source_unit_type_post_init_state(null, true, true, null, "unit", [], [])
	proof["unit_type_post_init_flying_beats_naval"] = both_flags.get("database_tag") == "unit-air"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypePostInitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
