extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- GenerateFilter.name() (N2613):
	# GenerateFilter.java:83-84:
	# public String name(){
	# return Core.bundle.get("filter." + simpleName());
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_generate_filter_name_state("blend", "Blend")
	proof["name_returns_localized_value"] = result.get("name") == "Blend"
	var other: Dictionary = state.source_generate_filter_name_state("mirror", "Mirror")
	proof["name_passes_through_other_localized"] = other.get("name") == "Mirror"
	var empty: Dictionary = state.source_generate_filter_name_state("noise", "")
	proof["name_empty_localized_stays_empty"] = empty.get("name") == ""
	proof["name_is_string"] = typeof(result.get("name")) == TYPE_STRING
	proof["name_returns_one_key_envelope"] = result.size() == 1 and result.has("name")
	proof["name_result_has_name_key"] = result.has("name")
	var again: Dictionary = state.source_generate_filter_name_state("blend", "Blend")
	proof["name_deterministic"] = again == result
	var third: Dictionary = state.source_generate_filter_name_state("blend", "Blend")
	proof["name_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GenerateFilterNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
