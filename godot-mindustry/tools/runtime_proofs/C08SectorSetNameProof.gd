extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.setName(String) (N2736, core/src/mindustry/type/Sector.java)
	var info: Dictionary = {"name": "old", "waves": true}
	var r: Dictionary = state.source_sector_set_name_state(info, "new")
	proof["sector_set_name_value"] = r.get("info").get("name") == "new"
	proof["sector_set_name_null"] = state.source_sector_set_name_state(info, null).get("info").get("name") == null
	proof["sector_set_name_preserves"] = r.get("info").get("waves") == true
	proof["sector_set_name_input_untouched"] = info.get("name") == "old"
	proof["sector_set_name_save_info"] = r.get("save_info_called") == true
	proof["sector_set_name_empty"] = state.source_sector_set_name_state(info, "").get("info").get("name") == ""
	proof["sector_set_name_overwrites"] = state.source_sector_set_name_state({"name": "a"}, "b").get("info") == {"name": "b"}
	proof["sector_set_name_not_same"] = not is_same(r.get("info"), info)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorSetNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
