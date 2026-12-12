extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.setLastSector(Sector) (N2736, core/src/mindustry/type/Planet.java)
	var r: Dictionary = state.source_planet_set_last_sector_state("serpulo", {"id": 15})
	proof["planet_set_last_sector_key"] = r.get("settings_ops")[0].get("key") == "serpulo-last-sector"
	proof["planet_set_last_sector_value"] = r.get("settings_ops")[0].get("value") == 15
	proof["planet_set_last_sector_null_throws"] = state.source_planet_set_last_sector_state("serpulo", null).get("throws") == true
	proof["planet_set_last_sector_null_no_ops"] = state.source_planet_set_last_sector_state("serpulo", null).get("settings_ops").is_empty()
	proof["planet_set_last_sector_zero"] = state.source_planet_set_last_sector_state("erekir", {"id": 0}).get("settings_ops")[0].get("value") == 0
	proof["planet_set_last_sector_op_shape"] = r.get("settings_ops")[0].keys() == ["op", "key", "value"]
	proof["planet_set_last_sector_suffix"] = r.get("settings_ops")[0].get("key").ends_with("-last-sector")
	proof["planet_set_last_sector_no_throw"] = r.get("throws") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetSetLastSectorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
