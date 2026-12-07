extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.allowLaunchSchematics() (N2604):
	# Sector.allowLaunchSchematics()
	# (Sector.java:93-95):
	#     public boolean allowLaunchSchematics(){
	#         return (preset != null && preset.overrideLaunchDefaults) ? preset.allowLaunchSchematics : planet.allowLaunchSchematics;
	#     }
	# A pure branch on precomputed bools: the
	# preset value applies exactly when a preset
	# is present AND the preset overrides launch
	# defaults; otherwise the planet value. The
	# proof drives the function with synthetic
	# frames (no live game state) and pins both
	# branches in both directions.
	# TRAP (bool, not int): Dictionary equality in
	# Godot 4 is type-strict -- the value is a real
	# bool, not int 0/1.

	# Preset present + overriding, preset true
	# beats planet false.
	proof["allow_launch_schematics_preset_branch_true"] = registry_state.source_sector_allow_launch_schematics_state(true, true, true, false).get("allow_launch_schematics") == true

	# Preset present + overriding, preset false
	# beats planet true.
	proof["allow_launch_schematics_preset_branch_false"] = registry_state.source_sector_allow_launch_schematics_state(true, true, false, true).get("allow_launch_schematics") == false

	# Preset present but NOT overriding: the
	# planet value serves (true), the preset
	# value is ignored.
	proof["allow_launch_schematics_no_override_planet_true"] = registry_state.source_sector_allow_launch_schematics_state(true, false, false, true).get("allow_launch_schematics") == true

	# Preset present but NOT overriding: the
	# planet value serves (false), the preset
	# value is ignored.
	proof["allow_launch_schematics_no_override_planet_false"] = registry_state.source_sector_allow_launch_schematics_state(true, false, true, false).get("allow_launch_schematics") == false

	# No preset at all: the planet value serves
	# (true) even with the override flag set.
	proof["allow_launch_schematics_no_preset_planet_true"] = registry_state.source_sector_allow_launch_schematics_state(false, true, true, true).get("allow_launch_schematics") == true

	# No preset at all: the planet value serves
	# (false).
	proof["allow_launch_schematics_no_preset_planet_false"] = registry_state.source_sector_allow_launch_schematics_state(false, false, true, false).get("allow_launch_schematics") == false

	# The value is a real bool, not int 1
	# (Dictionary equality is type-strict).
	var result: Dictionary = registry_state.source_sector_allow_launch_schematics_state(true, true, true, false)
	proof["allow_launch_schematics_returns_bool_not_int"] = typeof(result.get("allow_launch_schematics")) == TYPE_BOOL

	# The result carries exactly the one envelope
	# key, and a repeated call agrees exactly (the
	# function reads no state).
	var again: Dictionary = registry_state.source_sector_allow_launch_schematics_state(true, true, true, false)
	proof["allow_launch_schematics_envelope_and_deterministic"] = result.size() == 1 and result.has("allow_launch_schematics") and again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorAllowLaunchSchematicsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
