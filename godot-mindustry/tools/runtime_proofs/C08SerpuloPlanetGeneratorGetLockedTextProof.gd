extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SerpuloPlanetGenerator.getLockedText(Sector, StringBuilder) (N2657):
	# SerpuloPlanetGenerator.java:114-122:
	# public void getLockedText(Sector hovered, StringBuilder out){
	# if((hovered.preset == null || !hovered.preset.requireUnlock) && hovered.near().contains(Sector::hasBase)){
	# if(hovered.isShielded()){
	# out.append("[red]").append(Iconc.defense).append("[]").append(Core.bundle.get("sector.shielded"));
	# }else{
	# out.append("[red]").append(Iconc.cancel).append("[]").append(Blocks.coreFoundation.emoji()).append(Core.bundle.get("sector.foundationrequired"));
	# }
	# }else{
	# super.getLockedText(hovered, out);
	# }
	# }
	# VOID in Java -- GD returns the built
	# string. Frame: the preset gate, the
	# near-has-base check and isShielded as
	# precomputed bools; the defense/cancel
	# icons, the core-foundation emoji and both
	# bundle strings precomputed; the super
	# result precomputed as base_locked_text for
	# the else branch.

	var result: Dictionary = state.source_serpulo_planet_generator_get_locked_text_state(true, true, true, "D", "C", "F", "Shielded", "Foundation required", "[gray]🔒 Locked")
	proof["locked_text_shielded_branch"] = result.get("locked_text") == "[red]D[]Shielded"
	proof["locked_text_foundation_branch"] = state.source_serpulo_planet_generator_get_locked_text_state(true, true, false, "D", "C", "F", "Shielded", "Foundation required", "[gray]🔒 Locked").get("locked_text") == "[red]C[]FFoundation required"
	proof["locked_text_super_fallback_preset_locked"] = state.source_serpulo_planet_generator_get_locked_text_state(false, true, true, "D", "C", "F", "Shielded", "Foundation required", "[gray]🔒 Locked").get("locked_text") == "[gray]🔒 Locked"
	proof["locked_text_super_fallback_no_near_base"] = state.source_serpulo_planet_generator_get_locked_text_state(true, false, true, "D", "C", "F", "Shielded", "Foundation required", "[gray]🔒 Locked").get("locked_text") == "[gray]🔒 Locked"
	proof["locked_text_shielded_needs_both_conditions"] = state.source_serpulo_planet_generator_get_locked_text_state(false, true, true, "D", "C", "F", "Shielded", "Foundation required", "[gray]🔒 Locked").get("locked_text") != "[red]D[]Shielded"
	proof["locked_text_returns_one_key_envelope"] = result.size() == 1 and result.has("locked_text")
	var again: Dictionary = state.source_serpulo_planet_generator_get_locked_text_state(true, true, true, "D", "C", "F", "Shielded", "Foundation required", "[gray]🔒 Locked")
	proof["locked_text_deterministic"] = again == result
	var third: Dictionary = state.source_serpulo_planet_generator_get_locked_text_state(true, true, true, "D", "C", "F", "Shielded", "Foundation required", "[gray]🔒 Locked")
	proof["locked_text_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloPlanetGeneratorGetLockedTextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
