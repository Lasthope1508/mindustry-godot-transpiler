extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var vanilla: Dictionary = {"token": "copper"}
	var modded: Dictionary = {"token": "mymod-copper"}
	var lookup: Dictionary = {"copper": vanilla, "mymod-copper": modded}
	var found: Dictionary = state.source_content_parser_find_state("item", "copper", "mymod", lookup)
	proof["vanilla_found"] = found.get("error") == null and found.get("queried_names") == ["copper"]
	proof["vanilla_identity"] = is_same(found.get("content"), vanilla)
	var fb: Dictionary = state.source_content_parser_find_state("item", "tin", "mymod", {"mymod-tin": modded})
	proof["fallback_found"] = is_same(fb.get("content"), modded) and fb.get("error") == null
	proof["fallback_queried"] = fb.get("queried_names") == ["tin", "mymod-tin"]
	var miss: Dictionary = state.source_content_parser_find_state("block", "nope", "mymod", {})
	proof["miss_throws_exact"] = miss.get("content") == null and miss.get("error") == "No block found with name 'nope'" and miss.get("queried_names") == ["nope", "mymod-nope"]
	proof["miss_no_mod_single_query"] = state.source_content_parser_find_state("block", "nope", null, {}).get("queried_names") == ["nope"]
	proof["vanilla_wins_over_fallback"] = is_same(state.source_content_parser_find_state("item", "copper", "mymod", lookup).get("content"), vanilla)
	proof["lookup_not_mutated"] = lookup.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserFindProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
