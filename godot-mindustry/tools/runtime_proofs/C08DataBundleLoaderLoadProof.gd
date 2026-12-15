extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var bundles: Array = [
		{"locale": "de", "properties": {"hello": "Hallo"}},
		{"locale": "", "properties": {"hello": "Hello", "bye": "Bye"}},
		{"locale": "fr", "properties": {"hello": "Bonjour"}},
	]
	var assets: Array = [
		{"name": "bundle", "cache_file": "bundle.properties", "loaded_properties": {"hello": "Hello2", "new": "New"}},
		{"name": "bundle_de", "cache_file": null, "loaded_properties": {"hello": "Skip"}},
		{"name": "bundle_de", "cache_file": "bundle_de.properties", "load_throws": true},
		{"name": "bundle_de", "cache_file": "bundle_de2.properties", "loaded_properties": {"hello": "Hallo2"}},
	]
	var empty: Dictionary = state.source_data_bundle_loader_load_state([], bundles)
	proof["empty_assets_early_return"] = empty.get("ops").is_empty() and empty.get("original_properties").is_empty() and empty.get("properties")[1] == {"hello": "Hello", "bye": "Bye"}
	var r: Dictionary = state.source_data_bundle_loader_load_state(assets, bundles)
	var ops: Array = r.get("ops")
	proof["null_cache_skipped"] = r.get("locale_to_bundles").get("bundle_de").size() == 2
	proof["locale_grouping"] = r.get("locale_to_bundles") == {"bundle": ["bundle"], "bundle_de": ["bundle_de", "bundle_de"]}
	proof["root_bundle_target"] = ops.has(["load_properties", "bundle", "bundle"]) and r.get("properties")[1] == {"hello": "Hello2", "bye": "Bye", "new": "New"}
	proof["locale_suffix_target"] = ops.has(["save_original", "bundle_de"]) and r.get("properties")[0] == {"hello": "Hallo2"}
	proof["original_saved_before_load"] = r.get("original_properties").get("1") == {"hello": "Hello", "bye": "Bye"} and r.get("original_properties").get("0") == {"hello": "Hallo"}
	proof["load_throw_logged_continues"] = ops.has(["log_err", "Error loading bundles", "bundle_de"]) and ops.find(["log_err", "Error loading bundles", "bundle_de"]) < ops.find(["load_properties", "bundle_de", "bundle_de"])
	proof["unmatched_locale_untouched"] = r.get("properties")[2] == {"hello": "Bonjour"} and not r.get("original_properties").has("2")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataBundleLoaderLoadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
