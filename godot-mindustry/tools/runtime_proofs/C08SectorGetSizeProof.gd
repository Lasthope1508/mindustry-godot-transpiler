extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.getSize() (N2608):
	# Sector.getSize() (Sector.java:203-205):
	#     public int getSize(){
	#         return planet.generator == null ? 1 : planet.generator.getSectorSize(this);
	#     }
	# A pure branch on precomputed values: the
	# generator's sector size when the planet has
	# a generator, else 1. The virtual dispatch
	# planet.generator.getSectorSize(this) is
	# already resolved by the frame (getSectorSize
	# ported in N2593 base / N2594 subclass).
	# TRAP (int, not float): the size is a real
	# int (TYPE_INT), and the fallback is the int 1.

	# A present generator returns the precomputed size.
	proof["size_generator_present_returns_sector_size"] = registry_state.source_sector_get_size_state(true, 12).get("size") == 12

	# An absent generator returns 1.
	proof["size_generator_absent_returns_one"] = registry_state.source_sector_get_size_state(false, 12).get("size") == 1

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_sector_get_size_state(true, 12)
	proof["size_returns_one_key_envelope"] = result.size() == 1 and result.has("size")

	# The value is a real int, not a float.
	proof["size_returns_int_not_float"] = typeof(result.get("size")) == TYPE_INT

	# The present branch returns the size itself,
	# not the fallback 1.
	proof["size_present_not_one"] = registry_state.source_sector_get_size_state(true, 7).get("size") == 7

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = registry_state.source_sector_get_size_state(true, 12)
	proof["size_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = registry_state.source_sector_get_size_state(true, 12)
	proof["size_stateless_across_calls"] = third == result

	# The result carries the size key.
	proof["size_result_has_size_key"] = result.has("size")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorGetSizeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
