extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnlockableContent.displayDescription() (N2607):
	# UnlockableContent.displayDescription()
	# (UnlockableContent.java:140-142):
	#     public String displayDescription(){
	#         return minfo.mod == null ? description : description + "\n" + Core.bundle.format("mod.display", minfo.mod.meta.displayName);
	#     }
	# The ternary picks the bare description when
	# no mod loaded the content (minfo.mod == null)
	# and appends the precomputed mod suffix ("\n"
	# + the bundle lookup) when one did. The
	# bundle lookup is NOT modeled -- the frame
	# carries mod_suffix already computed. A suffix
	# passed with mod_present false is ignored.
	# TRAP (Godot 4.6.2, the N2492 lesson): float
	# zero constants in one script all take the
	# sign of the first zero constant in the file
	# -- this proof uses no float literal at all
	# (all values are strings or bools).
	proof["display_description_no_mod"] = (
		registry_state.source_unlockable_content_display_description_state("A basic block.", false, "\nMod: Example Mod")["display_description"] == "A basic block."
	)
	proof["display_description_with_mod"] = (
		registry_state.source_unlockable_content_display_description_state("A basic block.", true, "\nMod: Example Mod")["display_description"] == "A basic block.\nMod: Example Mod"
	)
	proof["display_description_empty_description_no_mod"] = (
		registry_state.source_unlockable_content_display_description_state("", false, "\nMod: Example Mod")["display_description"] == ""
	)
	proof["display_description_empty_description_with_mod"] = (
		registry_state.source_unlockable_content_display_description_state("", true, "\nMod: Example Mod")["display_description"] == "\nMod: Example Mod"
	)
	proof["display_description_suffix_not_used_without_mod"] = (
		registry_state.source_unlockable_content_display_description_state("D", false, "\nMod: Example Mod")["display_description"] == "D"
	)
	proof["display_description_newline_in_suffix"] = (
		registry_state.source_unlockable_content_display_description_state("Desc", true, "\nLine2")["display_description"] == "Desc\nLine2"
		and "\n" in registry_state.source_unlockable_content_display_description_state("Desc", true, "\nLine2")["display_description"]
	)

	# The result is the one-key envelope
	# {"display_description": String}.
	var envelope: Dictionary = registry_state.source_unlockable_content_display_description_state("A basic block.", true, "\nMod: Example Mod")
	proof["display_description_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("display_description")
		and envelope["display_description"] == "A basic block.\nMod: Example Mod"
	)
	proof["display_description_value_is_string"] = (
		typeof(registry_state.source_unlockable_content_display_description_state("A basic block.", false, "")["display_description"]) == TYPE_STRING
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentDisplayDescriptionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
