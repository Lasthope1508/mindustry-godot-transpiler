extends Node

const content_parser := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- ContentParser.parser() (N2649):
# ContentParser.parser(ContentType, Func)
# (core/src/mindustry/mod/ContentParser.java:923-935).
# Frame (main-thread decision, factory frame): GD ports
# the factory act of CREATING a parser -- the returned
# dict binds the ContentType name and the constructor
# name. The lambda body (locate/readBundle/construct/
# readFields) is an anonymous method with no own jm;
# it belongs to the ContentParser C pool for later
# batches and is NOT ported here. The constructor
# arrives as its precomputed name; GD never calls it.

	var item: Dictionary = content_parser.source_content_parser_parser_state("item", "Item").get("parser")
	var block: Dictionary = content_parser.source_content_parser_parser_state("block", "Block").get("parser")
	var liquid: Dictionary = content_parser.source_content_parser_parser_state("liquid", "Liquid").get("parser")
	proof['content_parser_parser_binds_type'] = item.get("content_type") == "item" and block.get("content_type") == "block" and liquid.get("content_type") == "liquid"
	proof['content_parser_parser_binds_constructor'] = item.get("constructor") == "Item" and block.get("constructor") == "Block" and liquid.get("constructor") == "Liquid"
	var result: Dictionary = content_parser.source_content_parser_parser_state("item", "Item")
	proof['content_parser_parser_returns_dict'] = typeof(result) == TYPE_DICTIONARY and result.has("parser") and result.size() == 1 and typeof(result.get("parser")) == TYPE_DICTIONARY
	proof['content_parser_parser_block_type'] = block.get("content_type") == "block" and block.get("constructor") == "Block"
	proof['content_parser_parser_liquid_type'] = liquid.get("content_type") == "liquid" and liquid.get("constructor") == "Liquid"
	proof['content_parser_parser_distinct_types'] = item != block and block != liquid and item != liquid
	proof['content_parser_parser_parser_keys'] = item.size() == 2 and item.has("content_type") and item.has("constructor")
	proof['content_parser_parser_idempotent'] = content_parser.source_content_parser_parser_state("item", "Item") == content_parser.source_content_parser_parser_state("item", "Item") and content_parser.source_content_parser_parser_state("unit", "UnitType") == content_parser.source_content_parser_parser_state("unit", "UnitType")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserParserProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
