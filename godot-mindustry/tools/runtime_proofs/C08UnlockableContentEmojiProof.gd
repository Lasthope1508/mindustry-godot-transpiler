extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.emoji() (N2668):
	# core/src/mindustry/ctype/UnlockableContent.java:
	#     public String emoji(){
	# return Fonts.getUnicodeStr(name);
	# Frame inputs are precomputed (see the register script).

	var string_icons: Dictionary = {"test-content": char(63102)}
	var result: Dictionary = state.source_unlockable_content_emoji_state("test-content", string_icons)
	var again: Dictionary = state.source_unlockable_content_emoji_state("test-content", string_icons)
	var _interleaved: Dictionary = state.source_unlockable_content_has_emoji_state("test-content", string_icons)
	var third: Dictionary = state.source_unlockable_content_emoji_state("test-content", string_icons)
	var missing: Dictionary = state.source_unlockable_content_emoji_state("unknown-content", string_icons)
	proof["emoji_returns_mapped_string"] = result.get("emoji") == char(63102)
	proof["emoji_missing_name_returns_empty"] = missing.get("emoji") == ""
	proof["emoji_returns_string"] = typeof(result.get("emoji")) == TYPE_STRING
	proof["emoji_returns_one_key_envelope"] = result.size() == 1 and result.has("emoji")
	proof["emoji_deterministic"] = again == result
	proof["emoji_stateless_across_calls"] = third == result
	proof["emoji_result_has_emoji_key"] = result.has("emoji")
	proof["emoji_unicode_code_matches"] = result.get("emoji", "?").unicode_at(0) == 63102

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentEmojiProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
