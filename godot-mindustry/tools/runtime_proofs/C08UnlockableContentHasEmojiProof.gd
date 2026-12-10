extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.hasEmoji() (N2668):
	# core/src/mindustry/ctype/UnlockableContent.java:
	#     public boolean hasEmoji(){
	# return Fonts.hasUnicodeStr(name);
	# Frame inputs are precomputed (see the register script).

	var string_icons: Dictionary = {"test-content": char(63102)}
	var result: Dictionary = state.source_unlockable_content_has_emoji_state("test-content", string_icons)
	var again: Dictionary = state.source_unlockable_content_has_emoji_state("test-content", string_icons)
	var _interleaved: Dictionary = state.source_unlockable_content_emoji_state("test-content", string_icons)
	var third: Dictionary = state.source_unlockable_content_has_emoji_state("test-content", string_icons)
	var missing: Dictionary = state.source_unlockable_content_has_emoji_state("unknown-content", string_icons)
	proof["has_emoji_true_for_known_name"] = result.get("has_emoji") == true
	proof["has_emoji_false_for_unknown_name"] = missing.get("has_emoji") == false
	proof["has_emoji_returns_bool"] = typeof(result.get("has_emoji")) == TYPE_BOOL
	proof["has_emoji_returns_one_key_envelope"] = result.size() == 1 and result.has("has_emoji")
	proof["has_emoji_deterministic"] = again == result
	proof["has_emoji_stateless_across_calls"] = third == result
	proof["has_emoji_result_has_has_emoji_key"] = result.has("has_emoji")
	proof["has_emoji_agrees_with_map"] = result.get("has_emoji") == string_icons.has("test-content")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentHasEmojiProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
