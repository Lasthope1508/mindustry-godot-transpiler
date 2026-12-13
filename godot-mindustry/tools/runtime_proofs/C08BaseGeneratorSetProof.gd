extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BaseGenerator.set(Tile, Item) (N2749, core/src/mindustry/maps/generators/BaseGenerator.java)
	var overlay: Dictionary = {"block": "ore-copper"}
	var floor: Dictionary = {"block": "ore-copper-floor"}
	var r: Dictionary = state.source_base_generator_set_state("copper", {"copper": overlay}, {})
	proof["set_overlay_leg"] = r.get("ops") == [["set_overlay", overlay]]
	var f: Dictionary = state.source_base_generator_set_state("copper", {}, {"copper": floor})
	proof["set_floor_leg"] = f.get("ops") == [["set_floor", floor]]
	var both: Dictionary = state.source_base_generator_set_state("copper", {"copper": overlay}, {"copper": floor})
	proof["set_overlay_precedence"] = both.get("ops").size() == 1 and both.get("ops")[0][0] == "set_overlay"
	proof["set_none"] = state.source_base_generator_set_state("lead", {"copper": overlay}, {"copper": floor}).get("ops").is_empty()
	proof["set_null_overlay_value"] = state.source_base_generator_set_state("copper", {"copper": null}, {"copper": floor}).get("ops") == [["set_overlay", null]]
	proof["set_null_floor_value"] = state.source_base_generator_set_state("copper", {}, {"copper": null}).get("ops") == [["set_floor", null]]
	proof["set_token_identity"] = is_same(r.get("ops")[0][1], overlay)
	proof["set_result_keys"] = r.keys() == ["ops"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BaseGeneratorSetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
