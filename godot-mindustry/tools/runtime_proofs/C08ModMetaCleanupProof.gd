extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ModMeta.cleanup() (N2659):
	# Mods.java:1455-1464:
	# public void cleanup(){
	# if(name != null) name = Strings.stripColors(name);
	# if(displayName != null) displayName = Strings.stripColors(displayName);
	# if(displayName == null) displayName = name;
	# if(version == null) version = "0";
	# if(author != null) author = Strings.stripColors(author);
	# if(description != null) description = Strings.stripColors(description);
	# if(subtitle != null) subtitle = Strings.stripColors(subtitle).replace("\n", "");
	# if(name != null) internalName = name.toLowerCase(Locale.ROOT).replace(" ", "-");
	# }
	# Frame: the six nullable text fields arrive
	# as-is; GD strips colors with the per-home
	# helper and returns the 7 mutated fields.

	var result: Dictionary = state.source_mod_meta_cleanup_state("[red]My Mod", null, null, "[#ff0000]Bob", "[green]A desc", "line1\nline2")
	proof["cleanup_strips_color_from_name"] = result.get("name") == "My Mod"
	proof["cleanup_display_name_falls_back_to_name"] = result.get("display_name") == "My Mod" and state.source_mod_meta_cleanup_state("Other", "[blue]Shown", "1", null, null, null).get("display_name") == "Shown"
	proof["cleanup_null_version_becomes_zero"] = result.get("version") == "0" and state.source_mod_meta_cleanup_state("Other", null, "2.5", null, null, null).get("version") == "2.5"
	proof["cleanup_strips_color_from_author_description"] = result.get("author") == "Bob" and result.get("description") == "A desc"
	proof["cleanup_subtitle_newlines_removed"] = result.get("subtitle") == "line1line2"
	proof["cleanup_internal_name_lowercase_dashed"] = result.get("internal_name") == "my-mod"
	proof["cleanup_returns_seven_key_envelope"] = result.size() == 7 and result.has("name") and result.has("display_name") and result.has("version") and result.has("author") and result.has("description") and result.has("subtitle") and result.has("internal_name")
	var again: Dictionary = state.source_mod_meta_cleanup_state("[red]My Mod", null, null, "[#ff0000]Bob", "[green]A desc", "line1\nline2")
	proof["cleanup_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModMetaCleanupProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
