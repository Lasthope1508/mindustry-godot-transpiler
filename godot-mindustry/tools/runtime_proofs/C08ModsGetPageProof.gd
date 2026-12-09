extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.getPage(Fi) (N2651):
	# mod/Mods.java:
	# private PageType getPage(Fi file){
	# path.contains("sprites/blocks/environment") || path.contains("sprites-override/blocks/environment") ? PageType.environment :

	var result: Dictionary = state.source_mods_get_page_state("mods/x/sprites/blocks/environment/a.png")
	proof["get_page_environment"] = result.get("page") == "environment"
	proof["get_page_override_environment"] = state.source_mods_get_page_state("mods/x/sprites-override/blocks/environment/a.png").get("page") == "environment"
	proof["get_page_rubble"] = state.source_mods_get_page_state("mods/x/sprites/rubble/a.png").get("page") == "rubble"
	proof["get_page_ui"] = state.source_mods_get_page_state("mods/x/sprites/ui/a.png").get("page") == "ui"
	proof["get_page_main"] = state.source_mods_get_page_state("mods/x/sprites/blocks/a.png").get("page") == "main"
	proof["get_page_environment_first"] = state.source_mods_get_page_state("mods/x/sprites/blocks/environment/sprites/ui/a.png").get("page") == "environment"
	proof["get_page_one_key_envelope"] = result.size() == 1 and result.has("page")
	var again: Dictionary = state.source_mods_get_page_state("mods/x/sprites/blocks/environment/a.png")
	proof["get_page_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsGetPageProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
