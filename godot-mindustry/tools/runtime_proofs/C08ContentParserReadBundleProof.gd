extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var v0: Dictionary = {"name": "Foo", "description": "Bar", "health": 10}
	var r0: Dictionary = state.source_content_parser_read_bundle_state("block", "foo", v0, false, null, "mymod", {}, 2)
	proof["read_bundle_entry_name_mod"] = r0.get("entry_name") == "block.mymod-foo." and r0.get("bundle_hops") == 2
	var cont: Dictionary = {"name": "vanilla-foo", "is_unlockable": true}
	var r1: Dictionary = state.source_content_parser_read_bundle_state("block", "foo", {"name": "Foo"}, true, cont, "mymod", {}, 0)
	proof["read_bundle_entry_name_cont"] = r1.get("entry_name") == "block.vanilla-foo."
	proof["read_bundle_put_name_description"] = r0.get("properties") == {"block.mymod-foo.name": "Foo", "block.mymod-foo.description": "Bar"}
	var r2: Dictionary = state.source_content_parser_read_bundle_state("block", "foo", {"name": "Foo", "description": "Bar"}, true, cont, "mymod", {"name": true, "description": true}, 0)
	proof["read_bundle_existing_bundle_skips_put"] = r2.get("properties").is_empty()
	proof["read_bundle_removes_value_keys"] = r0.get("value") == {"health": 10} and r2.get("value").is_empty()
	proof["read_bundle_localized_only_on_put"] = r1.get("localized_name") == "Foo" and r2.get("localized_name") == null and r2.get("description") == null
	var r3: Dictionary = state.source_content_parser_read_bundle_state("item", "x", {"health": 1}, false, null, "m", {}, 1)
	proof["read_bundle_no_keys_no_put"] = r3.get("properties").is_empty() and r3.get("value") == {"health": 1}
	proof["read_bundle_input_not_mutated"] = v0 == {"name": "Foo", "description": "Bar", "health": 10}
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserReadBundleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
