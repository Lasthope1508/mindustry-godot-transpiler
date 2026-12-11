extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.isNear(Sector) (N2704, core/src/mindustry/type/Sector.java)
	var sectors: Array = ["s0", "s1", "s2", "s3"]
	var r: Dictionary = state.source_sector_is_near_state(sectors, [2, 0], "s0")
	proof["sector_is_near_hit"] = r.get("is_near") == true
	proof["sector_is_near_miss"] = state.source_sector_is_near_state(sectors, [2, 0], "s1").get("is_near") == false
	proof["sector_is_near_empty"] = state.source_sector_is_near_state(sectors, [], "s0").get("is_near") == false
	proof["sector_is_near_first_tile"] = state.source_sector_is_near_state(sectors, [1, 2], "s1").get("is_near") == true
	proof["sector_is_near_last_tile"] = state.source_sector_is_near_state(sectors, [1, 2], "s2").get("is_near") == true
	proof["sector_is_near_input_not_mutated"] = sectors == ["s0", "s1", "s2", "s3"]
	proof["sector_is_near_result_keys"] = r.size() == 1 and r.has("is_near")
	proof["sector_is_near_deterministic"] = state.source_sector_is_near_state(sectors, [2, 0], "s0").get("is_near") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorIsNearProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
