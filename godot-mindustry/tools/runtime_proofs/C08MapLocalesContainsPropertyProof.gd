extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapLocales.containsProperty(String) (N2629):
	# MapLocales.containsProperty(String) (MapLocales.java:64-65):
	#     public boolean containsProperty(String key){
	#         return containsProperty(currentLocale(), key) || containsProperty("en", key);
	# The proof drives the pure function with
	# synthetic frames (no live tick, no game
	# state). TRAP (||, not &&): either bundle
	# containing the key is enough.

	# Present in the current locale only.
	proof["contains_in_current"] = registry_state.source_map_locales_contains_property_state(true, false).get("contains") == true

	# Present in the English fallback only.
	proof["contains_in_english"] = registry_state.source_map_locales_contains_property_state(false, true).get("contains") == true

	# Present in both.
	proof["contains_in_both"] = registry_state.source_map_locales_contains_property_state(true, true).get("contains") == true

	# Present in neither.
	proof["contains_in_neither"] = registry_state.source_map_locales_contains_property_state(false, false).get("contains") == false

	# The value is a real bool, not an int.
	var result: Dictionary = registry_state.source_map_locales_contains_property_state(true, false)
	proof["contains_returns_bool_not_int"] = typeof(result.get("contains")) == TYPE_BOOL

	# The result carries exactly the one envelope key.
	proof["contains_returns_one_key_envelope"] = result.size() == 1 and result.has("contains")

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = registry_state.source_map_locales_contains_property_state(true, false)
	proof["contains_deterministic"] = again == result

	# The result carries the contains key.
	proof["contains_result_has_key"] = result.has("contains")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapLocalesContainsPropertyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
