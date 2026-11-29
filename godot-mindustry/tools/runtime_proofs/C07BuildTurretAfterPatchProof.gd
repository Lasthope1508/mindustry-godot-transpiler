extends Node

const build_turret_state := preload("res://src/game/SourceBuildTurretBuildState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BuildTurret.afterPatch() (N2500):
	# BuildTurret.afterPatch() (BuildTurret.java:72-78):
	#     super.afterPatch();
	#     unitType.rotateSpeed = rotateSpeed;
	#     unitType.buildBeamOffset = buildBeamOffset;
	#     unitType.buildRange = range;
	#     unitType.buildSpeed = buildSpeed;
	# on `public class BuildTurret extends BaseTurret{`
	# (BuildTurret.java:27) -- a BLOCK method, standing
	# before the inner class BuildTurretBuild (:92).
	# TRAP: the 4 assignments OVERWRITE the anonymous
	# UnitType init values (BuildTurret.java:63-66) --
	# afterPatch is a sync point, so the result carries
	# the live BLOCK field values. TRAP: `unitType` is
	# @Nullable (:37) with NO null-guard -- init()
	# (:50-58) assigns it first, so the proof always
	# passes a real unit-type dict. TRAP: `range` is the
	# Block field, assigned straight to buildRange.
	# TRAP: `buildSpeed` is the BuildTurret block field
	# (:33) -- NOT Rules.buildSpeed (N2472). The super
	# leg is Block.afterPatch (N1703), passed in as a
	# precomputed frame and returned unchanged. The
	# stale unit-type dict below is the init() product
	# (N2426) with drifted synced values, so only a real
	# overwrite passes.

	var stale_unit_type: Dictionary = {"hidden": true, "internal": true, "speed": 0.0, "hit_size": 0.0, "health": 1, "item_capacity": 0, "rotate_speed": 5.0, "build_beam_offset": 3.0, "build_range": 150.0, "build_speed": 1.0}
	var super_frame: Dictionary = {"bar_map_cleared": true, "set_bars_called": true}

	# KEY TRAP: all four synced fields are overwritten
	# by the live block values (build-tower def:
	# rotateSpeed 10 from the ctor :45, buildBeamOffset
	# 5, range 200, buildSpeed 1.5) -- none of the stale
	# unit-type values (5 / 3 / 150 / 1) survives.
	var synced: Dictionary = build_turret_state.source_build_turret_after_patch_state(10.0, 5.0, 200.0, 1.5, stale_unit_type, super_frame).get("unit_type")
	proof["syncs_all_four_fields"] = synced.get("rotate_speed") == 10.0 and synced.get("build_beam_offset") == 5.0 and synced.get("build_range") == 200.0 and synced.get("build_speed") == 1.5

	# The unsynced unit-type fields (the N2426 init
	# constants) survive untouched.
	proof["preserves_unsynced_fields"] = synced.get("hidden") == true and synced.get("internal") == true and synced.get("speed") == 0.0 and synced.get("hit_size") == 0.0 and synced.get("health") == 1 and synced.get("item_capacity") == 0 and synced.size() == 10

	# TRAP: build_range comes from the Block `range`
	# field input (260), not from the stale unit-type
	# build_range (150) and not from any formula.
	proof["range_comes_from_block_range"] = build_turret_state.source_build_turret_after_patch_state(10.0, 5.0, 260.0, 1.5, stale_unit_type, super_frame).get("unit_type").get("build_range") == 260.0

	# TRAP: build_speed comes from the BuildTurret
	# block field input (2.25) -- not the field default
	# 1f, not a rules multiplier.
	proof["build_speed_comes_from_block_field"] = build_turret_state.source_build_turret_after_patch_state(10.0, 5.0, 200.0, 2.25, stale_unit_type, super_frame).get("unit_type").get("build_speed") == 2.25

	# The precomputed super.afterPatch() frame (N1703)
	# is passed through unchanged.
	proof["super_after_patch_frame_passed_through"] = build_turret_state.source_build_turret_after_patch_state(10.0, 5.0, 200.0, 1.5, stale_unit_type, super_frame).get("super_after_patch") == super_frame

	# The result has exactly two keys.
	proof["returns_only_two_keys"] = build_turret_state.source_build_turret_after_patch_state(10.0, 5.0, 200.0, 1.5, stale_unit_type, super_frame).size() == 2

	# The caller's unit-type dict is not mutated -- the
	# transform returns a new state.
	proof["input_unit_type_not_mutated"] = stale_unit_type.get("rotate_speed") == 5.0 and stale_unit_type.get("build_range") == 150.0 and stale_unit_type.get("build_speed") == 1.0

	# A second afterPatch over the synced state with the
	# same block values gives the same unit type.
	var second: Dictionary = build_turret_state.source_build_turret_after_patch_state(10.0, 5.0, 200.0, 1.5, synced, super_frame).get("unit_type")
	proof["idempotent_second_call"] = second == synced

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C07BuildTurretAfterPatchProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
