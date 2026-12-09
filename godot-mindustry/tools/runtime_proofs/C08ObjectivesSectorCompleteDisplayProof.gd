extends Node

const game_state := preload("res://src/game/SourceObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Objectives.SectorComplete.display() (N2635):
# Objectives.SectorComplete.display() (core/src/mindustry/game/Objectives.java):
#         public String display(){
#             return Core.bundle.format("requirement.capture", preset.localizedName);
# Frame: The bundle.format call is precomputed; the frame hands the formatted display string.

	proof['objectives_sectorcomplete_display_basic'] = game_state.source_objectives_sectorcomplete_display_state("Research copper").get("display") == "Research copper"
	proof['objectives_sectorcomplete_display_second'] = game_state.source_objectives_sectorcomplete_display_state("???").get("display") == "???"
	proof['objectives_sectorcomplete_display_is_string'] = typeof(game_state.source_objectives_sectorcomplete_display_state("Research copper").get("display")) == TYPE_STRING
	proof['objectives_sectorcomplete_display_idempotent'] = game_state.source_objectives_sectorcomplete_display_state("Research copper") == game_state.source_objectives_sectorcomplete_display_state("Research copper")
	proof['objectives_sectorcomplete_display_returns_string'] = typeof(game_state.source_objectives_sectorcomplete_display_state("???").get("display")) == TYPE_STRING
	proof['objectives_sectorcomplete_display_result_has_key'] = game_state.source_objectives_sectorcomplete_display_state("Research copper").has("display")
	proof['objectives_sectorcomplete_display_result_size_one'] = game_state.source_objectives_sectorcomplete_display_state("Research copper").size() == 1
	proof['objectives_sectorcomplete_display_empty'] = game_state.source_objectives_sectorcomplete_display_state("").get("display") == ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ObjectivesSectorCompleteDisplayProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
