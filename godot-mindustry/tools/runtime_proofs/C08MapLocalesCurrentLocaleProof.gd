extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapLocales.currentLocale() (N2651):
	# type/MapLocales.java:
	# public static String currentLocale(){
	# return locale;

	var result: Dictionary = state.source_map_locales_current_locale_state("en", "fr")
	proof["current_locale_uses_setting"] = result.get("locale") == "en"
	proof["current_locale_default_uses_language"] = state.source_map_locales_current_locale_state("default", "fr").get("locale") == "fr"
	proof["current_locale_empty_setting_kept"] = state.source_map_locales_current_locale_state("", "de").get("locale") == ""
	proof["current_locale_default_case_sensitive"] = state.source_map_locales_current_locale_state("Default", "fr").get("locale") == "Default"
	proof["current_locale_one_key_envelope"] = result.size() == 1 and result.has("locale")
	proof["current_locale_result_is_string"] = typeof(result.get("locale")) == TYPE_STRING
	var again: Dictionary = state.source_map_locales_current_locale_state("en", "fr")
	proof["current_locale_deterministic"] = again == result
	var third: Dictionary = state.source_map_locales_current_locale_state("en", "fr")
	proof["current_locale_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapLocalesCurrentLocaleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
