extends Node

const generator_state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# SerpuloPlanetGenerator.allowNumberedLaunch(Sector) (N2645):
# SerpuloPlanetGenerator.allowNumberedLaunch(Sector) (SerpuloPlanetGenerator.java:91-92):
#     public boolean allowNumberedLaunch(Sector s){
#         return s.hasBase() && !s.isAttacked() && (s.info.bestCoreType.size >= 4 || s.isBeingPlayed() && state.rules.defaultTeam.cores().contains(b -> b.block.size >= 4));
#     }
# Frame: five precomputed inputs keep the Java && / || structure and
# precedence (&& before ||); the live cores() lookup becomes the
# any_default_team_core_size_ge_4 bool.

	proof['allow_numbered_launch_value'] = generator_state.source_serpulo_planet_generator_allow_numbered_launch_state(true, false, 4, false, false).get("allow_numbered_launch") == true
	proof['allow_numbered_launch_is_bool'] = typeof(generator_state.source_serpulo_planet_generator_allow_numbered_launch_state(true, false, 4, false, false).get("allow_numbered_launch")) == TYPE_BOOL
	proof['allow_numbered_launch_idempotent'] = generator_state.source_serpulo_planet_generator_allow_numbered_launch_state(true, false, 4, false, false) == generator_state.source_serpulo_planet_generator_allow_numbered_launch_state(true, false, 4, false, false)
	proof['allow_numbered_launch_returns_bool'] = typeof(generator_state.source_serpulo_planet_generator_allow_numbered_launch_state(true, false, 4, false, false).get("allow_numbered_launch")) == TYPE_BOOL
	proof['allow_numbered_launch_result_has_key'] = generator_state.source_serpulo_planet_generator_allow_numbered_launch_state(true, false, 4, false, false).has("allow_numbered_launch")
	proof['allow_numbered_launch_result_size_one'] = generator_state.source_serpulo_planet_generator_allow_numbered_launch_state(true, false, 4, false, false).size() == 1
	proof['allow_numbered_launch_playing_core'] = generator_state.source_serpulo_planet_generator_allow_numbered_launch_state(true, false, 3, true, true).get("allow_numbered_launch") == true
	proof['allow_numbered_launch_no_core'] = generator_state.source_serpulo_planet_generator_allow_numbered_launch_state(true, false, 3, true, false).get("allow_numbered_launch") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloPlanetGeneratorAllowNumberedLaunchProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
