extends Node

const game_state := preload("res://src/game/SourceObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Objectives.SectorComplete.toString() (N2635):
# Objectives.SectorComplete.toString() (core/src/mindustry/game/Objectives.java):
#         public String toString(){
#             return "sectorComplete: " + preset;
# Frame: The preset is passed as its display string; SectorPreset.toString is NOT ported here.

	proof['objectives_sectorcomplete_to_string_basic'] = game_state.source_objectives_sectorcomplete_to_string_state("Copper").get("to_string") == "sectorComplete: Copper"
	proof['objectives_sectorcomplete_to_string_second'] = game_state.source_objectives_sectorcomplete_to_string_state("Titanium").get("to_string") == "sectorComplete: Titanium"
	proof['objectives_sectorcomplete_to_string_is_string'] = typeof(game_state.source_objectives_sectorcomplete_to_string_state("Copper").get("to_string")) == TYPE_STRING
	proof['objectives_sectorcomplete_to_string_idempotent'] = game_state.source_objectives_sectorcomplete_to_string_state("Copper") == game_state.source_objectives_sectorcomplete_to_string_state("Copper")
	proof['objectives_sectorcomplete_to_string_returns_string'] = typeof(game_state.source_objectives_sectorcomplete_to_string_state("Titanium").get("to_string")) == TYPE_STRING
	proof['objectives_sectorcomplete_to_string_result_has_key'] = game_state.source_objectives_sectorcomplete_to_string_state("Copper").has("to_string")
	proof['objectives_sectorcomplete_to_string_result_size_one'] = game_state.source_objectives_sectorcomplete_to_string_state("Copper").size() == 1
	proof['objectives_sectorcomplete_to_string_empty'] = game_state.source_objectives_sectorcomplete_to_string_state("").get("to_string") == "sectorComplete: "

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ObjectivesSectorCompleteToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
