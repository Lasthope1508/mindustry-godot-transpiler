extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var vanilla: Dictionary = {"token": "copper"}
	var modded: Dictionary = {"token": "mymod-tin"}
	var found: Dictionary = state.source_content_parser_locate_state("item", "copper", "mymod", {"copper": vanilla})
	proof["vanilla_found"] = found.get("queried_names") == ["copper"]
	proof["vanilla_identity"] = is_same(found.get("content"), vanilla)
	var fb: Dictionary = state.source_content_parser_locate_state("item", "tin", "mymod", {"mymod-tin": modded})
	proof["fallback_found"] = is_same(fb.get("content"), modded)
	proof["fallback_queried"] = fb.get("queried_names") == ["tin", "mymod-tin"]
	proof["miss_returns_null"] = state.source_content_parser_locate_state("item", "nope", "mymod", {}).get("content") == null
	proof["no_mod_queries_twice"] = state.source_content_parser_locate_state("item", "nope", null, {}).get("queried_names") == ["nope", "nope"]
	proof["vanilla_wins"] = is_same(state.source_content_parser_locate_state("item", "copper", "mymod", {"copper": vanilla, "mymod-copper": modded}).get("content"), vanilla)
	var lookup: Dictionary = {"copper": vanilla}
	state.source_content_parser_locate_state("item", "copper", null, lookup)
	proof["lookup_not_mutated"] = lookup.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserLocateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
