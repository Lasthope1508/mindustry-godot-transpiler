extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var item: Dictionary = {"token": "copper-item"}
	var block: Dictionary = {"token": "copper-block"}
	var hit: Dictionary = state.source_content_parser_locate_any_state("copper", null, {"item": {"copper": item}, "block": {"copper": block}})
	proof["first_type_hit"] = hit.get("found_type") == "item" and hit.get("queried_types") == ["item"]
	proof["identity"] = is_same(hit.get("content"), item)
	var walk: Dictionary = state.source_content_parser_locate_any_state("copper", null, {"block": {"copper": block}})
	proof["enum_order_walk"] = walk.get("queried_types") == ["item", "block"] and walk.get("found_type") == "block"
	proof["stops_at_first_hit"] = hit.get("queried_types").size() == 1
	proof["mod_fallback_per_type"] = state.source_content_parser_locate_any_state("tin", "mymod", {"liquid": {"mymod-tin": block}}).get("found_type") == "liquid"
	var miss: Dictionary = state.source_content_parser_locate_any_state("nope", null, {})
	proof["miss_all_types"] = miss.get("queried_types").size() == 18 and miss.get("queried_types")[0] == "item" and miss.get("queried_types")[17] == "unitStance"
	proof["miss_null"] = miss.get("content") == null and miss.get("found_type") == null
	var lookup: Dictionary = {"item": {"copper": item}}
	state.source_content_parser_locate_any_state("copper", null, lookup)
	proof["lookup_not_mutated"] = lookup.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserLocateAnyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
