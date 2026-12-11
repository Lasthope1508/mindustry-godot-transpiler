extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.postInit() (N2687, core/src/mindustry/ctype/UnlockableContent.java)
	var both: Dictionary = state.source_unlockable_content_post_init_state(null, null, "block", ["serpulo"], [])
	proof["unlockable_content_post_init_defaults_both"] = both.get("database_category") == "block" and both.get("database_tag") == "default"
	var kept_cat: Dictionary = state.source_unlockable_content_post_init_state("turret", null, "block", [], [])
	proof["unlockable_content_post_init_category_kept"] = kept_cat.get("database_category") == "turret"
	var kept_tag: Dictionary = state.source_unlockable_content_post_init_state(null, "wall", "block", [], [])
	proof["unlockable_content_post_init_tag_kept"] = kept_tag.get("database_tag") == "wall"
	var empty: Dictionary = state.source_unlockable_content_post_init_state("", "", "unit", [], [])
	proof["unlockable_content_post_init_empty_strings_default"] = empty.get("database_category") == "unit" and empty.get("database_tag") == "default"
	proof["unlockable_content_post_init_tabs_union"] = both.get("database_tabs") == ["serpulo"]
	var dedupe: Dictionary = state.source_unlockable_content_post_init_state(null, null, "block", ["serpulo", "erekir"], ["erekir"])
	proof["unlockable_content_post_init_tabs_dedupe"] = dedupe.get("database_tabs") == ["erekir", "serpulo"]
	var shown_empty: Dictionary = state.source_unlockable_content_post_init_state(null, null, "block", [], ["serpulo"])
	proof["unlockable_content_post_init_shown_empty_tabs_kept"] = shown_empty.get("database_tabs") == ["serpulo"]
	var tabs_in: Array = ["erekir"]
	state.source_unlockable_content_post_init_state(null, null, "block", ["serpulo"], tabs_in)
	proof["unlockable_content_post_init_input_tabs_unmutated"] = tabs_in == ["erekir"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentPostInitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
