extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapLocales.containsProperty(String, String) (N2701, core/src/mindustry/type/MapLocales.java)
	var locales: Dictionary = {"en": {"hello": "Hello"}, "de": {"hallo": "Hallo"}}
	var r: Dictionary = state.source_map_locales_contains_property_locale_state(locales, "en", "hello")
	proof["map_locales_contains_property_locale_hit"] = r.get("contains") == true
	proof["map_locales_contains_property_locale_missing_key"] = state.source_map_locales_contains_property_locale_state(locales, "de", "name").get("contains") == false
	proof["map_locales_contains_property_locale_missing_locale"] = state.source_map_locales_contains_property_locale_state(locales, "fr", "hello").get("contains") == false
	proof["map_locales_contains_property_locale_empty"] = state.source_map_locales_contains_property_locale_state({}, "en", "hello").get("contains") == false
	proof["map_locales_contains_property_locale_no_english_fallback"] = state.source_map_locales_contains_property_locale_state(locales, "de", "hello").get("contains") == false
	proof["map_locales_contains_property_locale_result_keys"] = r.size() == 1 and r.has("contains")
	proof["map_locales_contains_property_locale_bool_type"] = typeof(r.get("contains")) == TYPE_BOOL
	proof["map_locales_contains_property_locale_deterministic"] = state.source_map_locales_contains_property_locale_state(locales, "en", "hello").get("contains") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapLocalesContainsPropertyLocaleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
