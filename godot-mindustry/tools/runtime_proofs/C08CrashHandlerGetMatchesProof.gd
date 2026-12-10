extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- CrashHandler.getMatches(String, String) (N2661):
	# CrashHandler.java:139-151. Frame: the two dotted names
	# arrive precomputed; GD returns the match count.
	var counted: Dictionary = state.source_crash_handler_get_matches_state("a.b.c", "a.b.d")
	proof["get_matches_counts_common_segments"] = counted.get("matches") == 2
	var mismatch: Dictionary = state.source_crash_handler_get_matches_state("a.x.c", "a.b.c")
	proof["get_matches_returns_first_mismatch_index"] = mismatch.get("matches") == 1
	var common: Dictionary = state.source_crash_handler_get_matches_state("com.example", "com.example")
	var common2: Dictionary = state.source_crash_handler_get_matches_state("org.foo.bar", "org.foo.bar")
	proof["get_matches_ignores_common_prefixes"] = common.get("matches") == 1 and common2.get("matches") == 2
	var both_empty: Dictionary = state.source_crash_handler_get_matches_state("", "")
	proof["get_matches_both_empty_is_one"] = both_empty.get("matches") == 1
	var empty_vs: Dictionary = state.source_crash_handler_get_matches_state("", "a.b")
	proof["get_matches_empty_vs_nonempty_is_zero"] = empty_vs.get("matches") == 0
	var trailing: Dictionary = state.source_crash_handler_get_matches_state("a.b.", "a.b")
	var plain: Dictionary = state.source_crash_handler_get_matches_state("a.b", "a.b")
	proof["get_matches_trailing_dot_same_as_plain"] = trailing.get("matches") == 2 and plain.get("matches") == 2 and trailing.get("matches") == plain.get("matches")
	proof["get_matches_envelope_keys_exact"] = counted.keys() == ["matches"]
	var again: Dictionary = state.source_crash_handler_get_matches_state("a.b.c", "a.b.d")
	proof["get_matches_deterministic"] = again == counted
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08CrashHandlerGetMatchesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
