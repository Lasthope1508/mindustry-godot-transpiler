extends Node

const universe_state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Universe.secondsf() (N2633):
# Universe.secondsf() (core/src/mindustry/game/Universe.java):
# public float secondsf(){
# return seconds() + secondCounter;
# Frame: seconds() is NOT called live: it calls net.client() (Universe.java:278), twin-pending via N804 -- the frame hands the precomputed seconds value.

	proof["universe_secondsf_basic"] = universe_state.source_universe_secondsf_state(100, 0.5).get("secondsf") == 100.5
	proof["universe_secondsf_zero"] = universe_state.source_universe_secondsf_state(0, 0.0).get("secondsf") == 0.0
	proof["universe_secondsf_is_float"] = typeof(universe_state.source_universe_secondsf_state(100, 0.5).get("secondsf")) == TYPE_FLOAT
	proof["universe_secondsf_idempotent"] = universe_state.source_universe_secondsf_state(100, 0.5) == universe_state.source_universe_secondsf_state(100, 0.5)
	proof["universe_secondsf_returns_float"] = typeof(universe_state.source_universe_secondsf_state(100, 0.5).get("secondsf")) == TYPE_FLOAT
	proof["universe_secondsf_result_has_key"] = universe_state.source_universe_secondsf_state(100, 0.5).has("secondsf")
	proof["universe_secondsf_result_size_one"] = universe_state.source_universe_secondsf_state(100, 0.5).size() == 1
	proof["universe_secondsf_counter_fraction"] = universe_state.source_universe_secondsf_state(10, 0.25).get("secondsf") == 10.25

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseSecondsfProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
