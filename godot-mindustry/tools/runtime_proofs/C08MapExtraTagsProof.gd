extends Node

const state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Map.extraTags() (N2651):
	# maps/Map.java:
	# public Seq<String> extraTags(){
	# return Seq.with(mode.name());

	var result: Dictionary = state.source_map_extra_tags_state(true)
	proof["extra_tags_attack"] = result.get("tags") == ["attack"]
	proof["extra_tags_survival"] = state.source_map_extra_tags_state(false).get("tags") == ["survival"]
	proof["extra_tags_one_key_envelope"] = result.size() == 1 and result.has("tags")
	proof["extra_tags_result_is_array"] = typeof(result.get("tags")) == TYPE_ARRAY
	proof["extra_tags_single_element"] = (result.get("tags") as Array).size() == 1
	proof["extra_tags_attack_is_string"] = typeof((result.get("tags") as Array)[0]) == TYPE_STRING
	var again: Dictionary = state.source_map_extra_tags_state(true)
	proof["extra_tags_deterministic"] = again == result
	var third: Dictionary = state.source_map_extra_tags_state(true)
	proof["extra_tags_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapExtraTagsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
