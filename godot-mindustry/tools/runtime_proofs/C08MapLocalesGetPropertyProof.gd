extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapLocales.getProperty(String) (N2656):
	# MapLocales.java:47-53:
	# public String getProperty(String key){
	# if(!containsProperty(currentLocale(), key)){
	# if(containsProperty("en", key)) return get("en").get(key);
	# if(bundle.has(key)) return bundle.get(key);
	# return "???" + key + "???";
	# }
	# return get(currentLocale()).get(key);
	# }
	# Frame: the locale-fallback chain on
	# precomputed strings -- current locale, then
	# English, then the bundle, else "???" + key +
	# "???".

	var result: Dictionary = state.source_map_locales_get_property_state(true, "bonjour", false, "", false, "", "greeting")
	proof["property_current_locale_hit"] = result.get("property") == "bonjour"
	proof["property_english_fallback"] = state.source_map_locales_get_property_state(false, "", true, "hello", false, "", "greeting").get("property") == "hello"
	proof["property_bundle_fallback"] = state.source_map_locales_get_property_state(false, "", false, "", true, "bundled", "greeting").get("property") == "bundled"
	proof["property_missing_marker"] = state.source_map_locales_get_property_state(false, "", false, "", false, "", "nope").get("property") == "???nope???"
	proof["property_is_string"] = typeof(result.get("property")) == TYPE_STRING
	proof["property_returns_one_key_envelope"] = result.size() == 1 and result.has("property")
	var again: Dictionary = state.source_map_locales_get_property_state(true, "bonjour", false, "", false, "", "greeting")
	proof["property_deterministic"] = again == result
	var third: Dictionary = state.source_map_locales_get_property_state(true, "bonjour", false, "", false, "", "greeting")
	proof["property_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapLocalesGetPropertyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
