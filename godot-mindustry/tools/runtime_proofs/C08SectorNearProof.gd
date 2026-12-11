extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.near() (N2704, core/src/mindustry/type/Sector.java)
	var sectors: Array = ["s0", "s1", "s2", "s3"]
	var r: Dictionary = state.source_sector_near_state(sectors, [2, 0, 3])
	proof["sector_near_order"] = r.get("near") == ["s2", "s0", "s3"]
	proof["sector_near_values"] = r.get("near")[1] == "s0"
	proof["sector_near_count"] = r.get("count") == 3
	proof["sector_near_empty"] = state.source_sector_near_state(sectors, []).get("near") == []
	proof["sector_near_duplicates_kept"] = state.source_sector_near_state(sectors, [1, 1]).get("near") == ["s1", "s1"]
	proof["sector_near_input_not_mutated"] = sectors == ["s0", "s1", "s2", "s3"]
	proof["sector_near_result_keys"] = r.size() == 2 and r.has("near")
	proof["sector_near_deterministic"] = state.source_sector_near_state(sectors, [2, 0, 3]).get("near") == r.get("near")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorNearProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
