extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ModMeta.shortDescription() (N2615):
	# Mods.java:1450-1451: a non-null subtitle
	# wins; a null subtitle falls back to the
	# description only when non-null and within
	# max length, else the empty string; the
	# result goes through arc Strings.truncate
	# with the ellipsis. max_len is the real Vars
	# constant maxModSubtitleLength = 40
	# (Vars.java:177), read off the GD const.
	var max_len: int = state.MAX_MOD_SUBTITLE_LENGTH
	var subtitle_result: Dictionary = state.source_mod_meta_short_description_state("Short sub", "a much longer description text", max_len)
	proof["short_description_subtitle_used_when_present"] = subtitle_result.get("short_description") == "Short sub"
	var long_subtitle: Dictionary = state.source_mod_meta_short_description_state("a".repeat(45), null, max_len)
	proof["short_description_long_subtitle_truncated_with_ellipsis"] = long_subtitle.get("short_description") == "a".repeat(40) + "..."
	var at_max_subtitle: Dictionary = state.source_mod_meta_short_description_state("b".repeat(40), null, max_len)
	proof["short_description_subtitle_at_max_unchanged"] = at_max_subtitle.get("short_description") == "b".repeat(40)
	var fallback: Dictionary = state.source_mod_meta_short_description_state(null, "Some description", max_len)
	proof["short_description_null_subtitle_falls_back_to_description"] = fallback.get("short_description") == "Some description"
	var both_null: Dictionary = state.source_mod_meta_short_description_state(null, null, max_len)
	proof["short_description_null_subtitle_and_description_gives_empty"] = both_null.get("short_description") == ""
	var long_description: Dictionary = state.source_mod_meta_short_description_state(null, "c".repeat(41), max_len)
	proof["short_description_null_subtitle_long_description_gives_empty"] = long_description.get("short_description") == ""
	var at_max_description: Dictionary = state.source_mod_meta_short_description_state(null, "d".repeat(40), max_len)
	proof["short_description_description_at_max_kept"] = at_max_description.get("short_description") == "d".repeat(40)
	var empty_subtitle: Dictionary = state.source_mod_meta_short_description_state("", "abc", max_len)
	proof["short_description_empty_subtitle_not_treated_as_null"] = empty_subtitle.get("short_description") == ""
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModMetaShortDescriptionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
