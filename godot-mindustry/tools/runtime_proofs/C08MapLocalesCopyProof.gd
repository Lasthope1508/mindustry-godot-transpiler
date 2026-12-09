extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapLocales.copy() (N2656):
	# MapLocales.java:35-44:
	# public MapLocales copy(){
	# MapLocales out = new MapLocales();
	# for(var entry : this.entries()){
	# StringMap map = new StringMap();
	# map.putAll(entry.value);
	# out.put(entry.key, map);
	# }
	# return out;
	# }
	# Frame: the locale maps precomputed as a
	# Dictionary; GD deep-copies with duplicate(true).

	var locales: Dictionary = {"en": {"greeting": "hi"}, "fr": {"greeting": "salut"}}
	var result: Dictionary = state.source_map_locales_copy_state(locales)
	proof["copy_equals_original"] = result.get("copy") == locales
	var mutated: Dictionary = state.source_map_locales_copy_state(locales).get("copy")
	mutated["en"]["greeting"] = "yo"
	proof["copy_deep_nested_mutation_safe"] = locales["en"]["greeting"] == "hi" and mutated["en"]["greeting"] == "yo"
	proof["copy_empty_is_empty"] = state.source_map_locales_copy_state({}).get("copy") == {}
	proof["copy_preserves_locale_keys"] = result.get("copy").has("en") and result.get("copy").has("fr")
	proof["copy_is_dictionary"] = typeof(result.get("copy")) == TYPE_DICTIONARY
	proof["copy_returns_one_key_envelope"] = result.size() == 1 and result.has("copy")
	var again: Dictionary = state.source_map_locales_copy_state(locales)
	proof["copy_deterministic"] = again == result
	var third: Dictionary = state.source_map_locales_copy_state(locales)
	proof["copy_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapLocalesCopyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
