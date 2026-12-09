extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapLocales.getProperty(String, String) (N2656):
	# MapLocales.java:56-61:
	# private String getProperty(String locale, String key){
	# if(!containsProperty(locale, key)){
	# if(containsProperty("en", key)) return get("en").get(key);
	# return "???" + key + "???";
	# }
	# return get(locale).get(key);
	# }
	# Frame: the explicit-locale fallback chain on
	# precomputed strings -- the given locale, then
	# English, else "???" + key + "???". No bundle
	# branch, unlike the 1-arg overload.

	var result: Dictionary = state.source_map_locales_get_property_locale_state(true, "salut", false, "", "greeting")
	proof["property_locale_hit"] = result.get("property") == "salut"
	proof["property_english_fallback"] = state.source_map_locales_get_property_locale_state(false, "", true, "hello", "greeting").get("property") == "hello"
	proof["property_missing_marker"] = state.source_map_locales_get_property_locale_state(false, "", false, "", "nope").get("property") == "???nope???"
	proof["property_is_string"] = typeof(result.get("property")) == TYPE_STRING
	proof["property_returns_one_key_envelope"] = result.size() == 1 and result.has("property")
	proof["property_result_has_property_key"] = result.has("property")
	var again: Dictionary = state.source_map_locales_get_property_locale_state(true, "salut", false, "", "greeting")
	proof["property_deterministic"] = again == result
	var third: Dictionary = state.source_map_locales_get_property_locale_state(true, "salut", false, "", "greeting")
	proof["property_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapLocalesGetPropertyLocaleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
