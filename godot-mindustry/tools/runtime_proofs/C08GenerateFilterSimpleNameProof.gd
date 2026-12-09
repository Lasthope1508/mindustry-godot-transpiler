extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- GenerateFilter.simpleName() (N2613):
	# GenerateFilter.java:76-79:
	# public String simpleName(){
	# Class c = getClass();
	# if(c.isAnonymousClass()) c = c.getSuperclass();
	# return c.getSimpleName().toLowerCase().replace("filter", "");
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_generate_filter_simple_name_state("BlendFilter", false, "")
	proof["simple_name_strips_filter_and_lowercases"] = result.get("simple_name") == "blend"
	var anon: Dictionary = state.source_generate_filter_simple_name_state("", true, "DistortFilter")
	proof["simple_name_anonymous_uses_superclass"] = anon.get("simple_name") == "distort"
	var twice: Dictionary = state.source_generate_filter_simple_name_state("FilterousFilter", false, "")
	proof["simple_name_removes_every_filter_occurrence"] = twice.get("simple_name") == "ous"
	var plain: Dictionary = state.source_generate_filter_simple_name_state("Noise", false, "")
	proof["simple_name_without_filter_unchanged"] = plain.get("simple_name") == "noise"
	proof["simple_name_is_string"] = typeof(result.get("simple_name")) == TYPE_STRING
	proof["simple_name_returns_one_key_envelope"] = result.size() == 1 and result.has("simple_name")
	var again: Dictionary = state.source_generate_filter_simple_name_state("BlendFilter", false, "")
	proof["simple_name_deterministic"] = again == result
	var third: Dictionary = state.source_generate_filter_simple_name_state("BlendFilter", false, "")
	proof["simple_name_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GenerateFilterSimpleNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
