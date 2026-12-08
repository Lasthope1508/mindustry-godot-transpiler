extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.getSectorFile(Sector) (N2633):
# Saves.getSectorFile(Sector) (core/src/mindustry/game/Saves.java):
# public Fi getSectorFile(Sector sector){
# return saveDirectory.child("sector-" + sector.planet.name + "-" + sector.id + "." + saveExtension);
# Frame: Fi.child() is modeled by plain path concatenation; saveDirectory and saveExtension arrive precomputed.

	proof["saves_get_sector_file_basic"] = saves_state.source_saves_get_sector_file_state("saves", "Serpulo", 3, "msav").get("sector_file") == "saves/sector-Serpulo-3.msav"
	proof["saves_get_sector_file_id_zero"] = saves_state.source_saves_get_sector_file_state("saves", "Serpulo", 0, "msav").get("sector_file") == "saves/sector-Serpulo-0.msav"
	proof["saves_get_sector_file_idempotent"] = saves_state.source_saves_get_sector_file_state("saves", "Serpulo", 3, "msav") == saves_state.source_saves_get_sector_file_state("saves", "Serpulo", 3, "msav")
	proof["saves_get_sector_file_result_has_key"] = saves_state.source_saves_get_sector_file_state("saves", "Serpulo", 3, "msav").has("sector_file")
	proof["saves_get_sector_file_result_size_one"] = saves_state.source_saves_get_sector_file_state("saves", "Serpulo", 3, "msav").size() == 1
	proof["saves_get_sector_file_is_string"] = typeof(saves_state.source_saves_get_sector_file_state("saves", "Serpulo", 3, "msav").get("sector_file")) == TYPE_STRING
	proof["saves_get_sector_file_extension_other"] = saves_state.source_saves_get_sector_file_state("saves", "Serpulo", 3, "json").get("sector_file") == "saves/sector-Serpulo-3.json"
	proof["saves_get_sector_file_planet_other"] = saves_state.source_saves_get_sector_file_state("saves", "Erekir", 0, "msav").get("sector_file") == "saves/sector-Erekir-0.msav"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesGetSectorFileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
