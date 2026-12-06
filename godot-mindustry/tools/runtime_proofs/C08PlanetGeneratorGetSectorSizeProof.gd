extends Node

const generator_state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PlanetGenerator.getSectorSize(Sector) (N2593):
	# PlanetGenerator.getSectorSize(Sector) (PlanetGenerator.java:177-180):
	#     public int getSectorSize(Sector sector){
	#         int res = (int)(sector.rect.radius * getSizeScl());
	#         return res % 2 == 0 ? res : res + 1;
	#     }
	# Int math on two precomputed floats: the
	# sector rect radius (Sector.java:287) and the
	# size scale (the precomputed value of the
	# virtual getSizeScl() -- this function does
	# NOT call the GD getSizeScl function). The
	# Java `(int)` cast truncates toward zero; GD
	# `int()` has the same semantics for the
	# non-negative radii in frame. The proof
	# drives the pure function with synthetic
	# frames (no live tick, no game state) and
	# pins radius 0 -> 0, an odd truncated
	# product rounding up, an even truncated
	# product unchanged, and that the size scale
	# is a precomputed input.
	# TRAP (do not call GD getSizeScl here): the
	# scale is an input because getSizeScl() is
	# virtual. TRAP (lazy ternary): GDScript uses
	# `x if cond else y`, not `cond ? a : b`.

	# Radius 0 gives 0 (even, unchanged).
	proof["get_sector_size_zero_radius"] = generator_state.source_planet_generator_get_sector_size_state(0.0, 3200.0).get("sector_size") == 0

	# Radius 0.0005 x 3200 = 1.6 -> int 1 (odd) -> 2.
	proof["get_sector_size_odd_rounds_up"] = generator_state.source_planet_generator_get_sector_size_state(0.0005, 3200.0).get("sector_size") == 2

	# Radius 0.002 x 3200 = 6.4 -> int 6 (even) -> 6.
	proof["get_sector_size_even_unchanged"] = generator_state.source_planet_generator_get_sector_size_state(0.002, 3200.0).get("sector_size") == 6

	# The scale is a precomputed input: radius 0.5
	# x 2000.0 (a subclass scale) = 1000 -> 1000,
	# not the 1600 the base 3200.0 scale would give.
	proof["get_sector_size_uses_precomputed_scl"] = generator_state.source_planet_generator_get_sector_size_state(0.5, 2000.0).get("sector_size") == 1000

	# The result carries exactly the one envelope key.
	var result: Dictionary = generator_state.source_planet_generator_get_sector_size_state(0.0005, 3200.0)
	proof["get_sector_size_returns_one_key_envelope"] = result.size() == 1 and result.has("sector_size")

	# The value is a real int, not a float.
	proof["get_sector_size_returns_int"] = typeof(result.get("sector_size")) == TYPE_INT

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = generator_state.source_planet_generator_get_sector_size_state(0.0005, 3200.0)
	proof["get_sector_size_deterministic"] = again == result

	# The value is never null.
	proof["get_sector_size_not_null"] = result.get("sector_size") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGeneratorGetSectorSizeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
