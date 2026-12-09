extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapLocales.getFormatted(String, Object...) (N2656):
	# MapLocales.java:73-93:
	# public String getFormatted(String key, Object... args){
	# StringBuilder result = new StringBuilder();
	# if(!containsProperty(currentLocale(), key)){
	# if(containsProperty("en", key)){
	# result.append(getProperty("en", key));
	# }else{
	# return "???" + key + "???";
	# }
	# }else{
	# result.append(getProperty(currentLocale(), key));
	# }
	# for(var arg : args){
	# int placeholderIndex = result.indexOf("@");
	# if(placeholderIndex == -1) break;
	# result.replace(placeholderIndex, placeholderIndex + 1, arg.toString());
	# }
	# return result.toString();
	# }
	# Frame: the resolved property pattern comes in
	# as base_text; GD replaces each "@" with the
	# next arg in order, breaking when no "@" is left.

	var result: Dictionary = state.source_map_locales_get_formatted_state("Hello @!", ["World"])
	proof["formatted_one_placeholder"] = result.get("formatted") == "Hello World!"
	proof["formatted_two_placeholders"] = state.source_map_locales_get_formatted_state("@ meets @", ["A", "B"]).get("formatted") == "A meets B"
	proof["formatted_extra_args_ignored"] = state.source_map_locales_get_formatted_state("@!", ["x", "y", "z"]).get("formatted") == "x!"
	proof["formatted_no_args_unchanged"] = state.source_map_locales_get_formatted_state("plain", []).get("formatted") == "plain"
	proof["formatted_is_string"] = typeof(result.get("formatted")) == TYPE_STRING
	proof["formatted_returns_one_key_envelope"] = result.size() == 1 and result.has("formatted")
	var again: Dictionary = state.source_map_locales_get_formatted_state("Hello @!", ["World"])
	proof["formatted_deterministic"] = again == result
	var third: Dictionary = state.source_map_locales_get_formatted_state("Hello @!", ["World"])
	proof["formatted_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapLocalesGetFormattedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
