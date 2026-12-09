extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PlanetGenerator.getLockedText(Sector, StringBuilder) (N2657):
	# PlanetGenerator.java:46-47:
	# public void getLockedText(Sector hovered, StringBuilder out){
	# out.append("[gray]").append(Iconc.lock).append(" ").append(Core.bundle.get("locked"));
	# }
	# VOID in Java -- GD returns the built
	# string. Frame: the lock icon (Iconc.lock)
	# and the bundle "locked" string precomputed;
	# GD only concatenates "[gray]" + icon + " "
	# + text.

	var result: Dictionary = state.source_planet_generator_get_locked_text_state("🔒", "Locked")
	proof["locked_text_gray_prefix"] = result.get("locked_text").begins_with("[gray]")
	proof["locked_text_includes_icon"] = result.get("locked_text").contains("🔒")
	proof["locked_text_includes_bundle"] = result.get("locked_text").contains("Locked")
	proof["locked_text_exact_format"] = result.get("locked_text") == "[gray]🔒 Locked"
	proof["locked_text_is_string"] = typeof(result.get("locked_text")) == TYPE_STRING
	proof["locked_text_returns_one_key_envelope"] = result.size() == 1 and result.has("locked_text")
	var again: Dictionary = state.source_planet_generator_get_locked_text_state("🔒", "Locked")
	proof["locked_text_deterministic"] = again == result
	var third: Dictionary = state.source_planet_generator_get_locked_text_state("🔒", "Locked")
	proof["locked_text_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGeneratorGetLockedTextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
