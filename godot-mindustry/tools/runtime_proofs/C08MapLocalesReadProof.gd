extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_map_locales_read_state([{"name": "en", "children": [{"name": "hello", "value": "Hello"}, {"name": "bye", "value": "Bye"}]}, {"name": "vi", "children": [{"name": "hello", "value": "Xin chao"}]}])
	proof["map_locales_read_basic"] = r.get("locales") == {"en": {"hello": "Hello", "bye": "Bye"}, "vi": {"hello": "Xin chao"}}
	var r0: Dictionary = state.source_map_locales_read_state([])
	proof["map_locales_read_empty"] = r0.get("locales") == {} and r0.get("count") == 0
	var rnc: Dictionary = state.source_map_locales_read_state([{"name": "en", "children": []}])
	proof["map_locales_read_no_children"] = rnc.get("locales") == {"en": {}}
	var rco: Dictionary = state.source_map_locales_read_state([{"name": "en", "children": [{"name": "a", "value": "1"}, {"name": "a", "value": "2"}]}])
	proof["map_locales_read_child_overwrite"] = rco.get("locales") == {"en": {"a": "2"}}
	var rlo: Dictionary = state.source_map_locales_read_state([{"name": "en", "children": [{"name": "a", "value": "1"}]}, {"name": "en", "children": [{"name": "b", "value": "2"}]}])
	proof["map_locales_read_locale_overwrite"] = rlo.get("locales") == {"en": {"b": "2"}}
	var rnull: Dictionary = state.source_map_locales_read_state([{"name": "en", "children": [{"name": "a", "value": null}]}])
	proof["map_locales_read_null_value"] = rnull.get("locales").get("en").has("a") and rnull.get("locales").get("en").get("a") == null
	proof["map_locales_read_count"] = r.get("count") == 2
	var again: Dictionary = state.source_map_locales_read_state([{"name": "en", "children": [{"name": "hello", "value": "Hello"}]}])
	proof["map_locales_read_fresh_maps"] = not is_same(again.get("locales").get("en"), r.get("locales").get("en"))

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapLocalesReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
