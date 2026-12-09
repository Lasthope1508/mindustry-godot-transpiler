extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.getSector(Ptile) (N2613):
	# Planet.java:494-495:
	# public Sector getSector(Ptile tile){
	# return sectors.get(tile.id);
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var sectors: Array = [10, 11, 12]
	var result: Dictionary = state.source_planet_get_sector_state(sectors, 1)
	proof["sector_returns_first"] = state.source_planet_get_sector_state(sectors, 0).get("sector") == 10
	proof["sector_returns_middle"] = result.get("sector") == 11
	proof["sector_returns_last"] = state.source_planet_get_sector_state(sectors, 2).get("sector") == 12
	proof["sector_is_int"] = typeof(result.get("sector")) == TYPE_INT
	proof["sector_returns_one_key_envelope"] = result.size() == 1 and result.has("sector")
	proof["sector_result_has_sector_key"] = result.has("sector")
	var again: Dictionary = state.source_planet_get_sector_state(sectors, 1)
	proof["sector_deterministic"] = again == result
	var third: Dictionary = state.source_planet_get_sector_state(sectors, 1)
	proof["sector_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGetSectorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
