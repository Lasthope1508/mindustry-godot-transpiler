extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r0: Dictionary = state.source_content_parser_resolve_warn_state("", "Item", true, {}, true, {}, {}, null, null)
	proof["resolve_warn_empty_base_def"] = r0.get("resolved") == "Item" and r0.get("ops").is_empty()
	var r1: Dictionary = state.source_content_parser_resolve_warn_state("item", null, true, {"Item": "ItemClass"}, true, {}, {}, null, null)
	proof["resolve_warn_capitalize_key"] = r1.get("key") == "Item"
	proof["resolve_warn_mapped_hit"] = r1.get("resolved") == "ItemClass" and not r1.get("throws")
	var r2: Dictionary = state.source_content_parser_resolve_warn_state("com.example.Thing", null, true, {}, true, {"com.example.Thing": "ThingClass"}, {}, null, null)
	proof["resolve_warn_for_name"] = r2.get("resolved") == "ThingClass"
	var r3: Dictionary = state.source_content_parser_resolve_warn_state("com.example.Thing", null, true, {}, true, {}, {"com.example.Thing": "ModThingClass"}, null, null)
	proof["resolve_warn_main_loader"] = r3.get("resolved") == "ModThingClass"
	var r4: Dictionary = state.source_content_parser_resolve_warn_state("bogus", "Item", true, {}, true, {}, {}, "file.json", null)
	proof["resolve_warn_default_warns"] = r4.get("resolved") == "Item" and r4.get("ops").back() == ["warn", "[@] No type 'bogus' found, defaulting to type 'Item'", "file.json"]
	var r5: Dictionary = state.source_content_parser_resolve_warn_state("bogus", "Item", false, {}, true, {}, {}, null, null)
	proof["resolve_warn_no_warn_flag"] = r5.get("resolved") == "Item" and r5.get("ops").size() == 1
	var r6: Dictionary = state.source_content_parser_resolve_warn_state("bogus", null, true, {}, true, {}, {}, null, null)
	proof["resolve_warn_not_found_throws"] = r6.get("throws") and r6.get("error_message") == "Type not found: bogus"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserResolveWarnProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
