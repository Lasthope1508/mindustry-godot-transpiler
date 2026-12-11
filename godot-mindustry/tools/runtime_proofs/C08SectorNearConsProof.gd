extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.near(Cons<Sector>) (N2704, core/src/mindustry/type/Sector.java)
	var sectors: Array = ["s0", "s1", "s2", "s3"]
	var r: Dictionary = state.source_sector_near_cons_state(sectors, [3, 1])
	proof["sector_near_cons_order"] = r.get("visited") == ["s3", "s1"]
	proof["sector_near_cons_values"] = r.get("visited")[0] == "s3"
	proof["sector_near_cons_count"] = r.get("count") == 2
	proof["sector_near_cons_empty"] = state.source_sector_near_cons_state(sectors, []).get("visited") == []
	proof["sector_near_cons_duplicates_kept"] = state.source_sector_near_cons_state(sectors, [2, 2, 2]).get("count") == 3
	proof["sector_near_cons_input_not_mutated"] = sectors == ["s0", "s1", "s2", "s3"]
	proof["sector_near_cons_result_keys"] = r.size() == 2 and r.has("visited")
	proof["sector_near_cons_deterministic"] = state.source_sector_near_cons_state(sectors, [3, 1]).get("visited") == r.get("visited")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorNearConsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
