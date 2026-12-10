extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.emojiChar() (N2668):
	# core/src/mindustry/ctype/UnlockableContent.java:
	#     public int emojiChar(){
	# return Fonts.getUnicode(name);
	# Frame inputs are precomputed (see the register script).

	var unicode_icons: Dictionary = {"test-content": 63102}
	var result: Dictionary = state.source_unlockable_content_emoji_char_state("test-content", unicode_icons)
	var again: Dictionary = state.source_unlockable_content_emoji_char_state("test-content", unicode_icons)
	var _interleaved: Dictionary = state.source_unlockable_content_emoji_state("test-content", {"test-content": char(63102)})
	var third: Dictionary = state.source_unlockable_content_emoji_char_state("test-content", unicode_icons)
	var missing: Dictionary = state.source_unlockable_content_emoji_char_state("unknown-content", unicode_icons)
	proof["emoji_char_returns_code"] = result.get("emoji_char") == 63102
	proof["emoji_char_missing_name_returns_zero"] = missing.get("emoji_char") == 0
	proof["emoji_char_returns_int"] = typeof(result.get("emoji_char")) == TYPE_INT
	proof["emoji_char_returns_one_key_envelope"] = result.size() == 1 and result.has("emoji_char")
	proof["emoji_char_deterministic"] = again == result
	proof["emoji_char_stateless_across_calls"] = third == result
	proof["emoji_char_result_has_emoji_char_key"] = result.has("emoji_char")
	proof["emoji_char_hex_matches_decimal"] = result.get("emoji_char") == 0xf67e

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentEmojiCharProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
