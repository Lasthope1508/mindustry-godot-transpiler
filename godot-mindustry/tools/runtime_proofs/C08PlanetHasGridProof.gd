extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.hasGrid() (N2586):
	# Planet.hasGrid() (Planet.java:328-330):
	#     public boolean hasGrid(){
	#         return grid != null && generator != null && sectors.size > 0;
	#     }
	# A pure conjunction of three precomputed facts:
	# the grid is present, the generator is present,
	# and the sector count is positive. The frame
	# carries the presence of the two @Nullable
	# fields (grid Planet.java:49, generator
	# Planet.java:51) as bools plus the sector count
	# (sectors Planet.java:53) as a real int -- never
	# the live grid, generator or sectors objects.
	# The proof drives the function with synthetic
	# frames (no live game state) and pins the full
	# 8-combination truth table: only all three
	# facts true gives true.
	# TRAP (all three facts precomputed): the frame
	# must not pass the grid, the generator or the
	# sectors Seq -- only their presence/count.
	# TRAP (int, not float): sectors_size is an int.

	# No fact true: no grid.
	proof["has_grid_all_false"] = registry_state.source_planet_has_grid_state(false, false, 0).get("has_grid") == false

	# Only the grid present: still no grid.
	proof["has_grid_grid_only"] = registry_state.source_planet_has_grid_state(true, false, 0).get("has_grid") == false

	# Only the generator present: still no grid.
	proof["has_grid_generator_only"] = registry_state.source_planet_has_grid_state(false, true, 0).get("has_grid") == false

	# Only sectors present: still no grid.
	proof["has_grid_sectors_only"] = registry_state.source_planet_has_grid_state(false, false, 1).get("has_grid") == false

	# Grid and generator present, but no sectors:
	# still no grid.
	proof["has_grid_grid_and_generator"] = registry_state.source_planet_has_grid_state(true, true, 0).get("has_grid") == false

	# Grid and sectors present, but no generator:
	# still no grid.
	proof["has_grid_grid_and_sectors"] = registry_state.source_planet_has_grid_state(true, false, 1).get("has_grid") == false

	# Generator and sectors present, but no grid:
	# still no grid.
	proof["has_grid_generator_and_sectors"] = registry_state.source_planet_has_grid_state(false, true, 1).get("has_grid") == false

	# All three facts true: the planet has a grid.
	proof["has_grid_all_true"] = registry_state.source_planet_has_grid_state(true, true, 1).get("has_grid") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetHasGridProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
