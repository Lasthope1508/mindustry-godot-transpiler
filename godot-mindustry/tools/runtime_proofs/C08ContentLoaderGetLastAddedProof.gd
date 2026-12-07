extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.getLastAdded() (N2607):
	# ContentLoader.getLastAdded() (ContentLoader.java:161-163):
	#     public @Nullable Content getLastAdded(){
	#         return lastAdded;
	#     }
	# A one-line passthrough: the frame carries the
	# last-added content as its name String or null
	# (lastAdded is @Nullable, ContentLoader.java:33
	# -- the C8-25 F18 design: Content is
	# represented by name String or null, no live
	# Content object crosses the frame). Null means
	# no content was added yet. TRAP (Godot 4.6.2,
	# the N2492 lesson): float zero constants in
	# one script all take the sign of the first
	# zero constant in the file -- this proof uses
	# no float literal at all (all values are
	# strings or null).
	proof["get_last_added_returns_name"] = (
		registry_state.source_content_loader_get_last_added_state("copper")["last_added"] == "copper"
	)
	proof["get_last_added_returns_null"] = (
		registry_state.source_content_loader_get_last_added_state(null)["last_added"] == null
	)
	proof["get_last_added_returns_block_name"] = (
		registry_state.source_content_loader_get_last_added_state("stone-wall")["last_added"] == "stone-wall"
	)
	proof["get_last_added_returns_unit_name"] = (
		registry_state.source_content_loader_get_last_added_state("dagger")["last_added"] == "dagger"
	)
	proof["get_last_added_empty_string"] = (
		registry_state.source_content_loader_get_last_added_state("")["last_added"] == ""
	)
	proof["get_last_added_preserves_case"] = (
		registry_state.source_content_loader_get_last_added_state("Copper")["last_added"] == "Copper"
	)

	# The result is the one-key envelope
	# {"last_added": Variant}.
	var envelope: Dictionary = registry_state.source_content_loader_get_last_added_state("copper")
	proof["get_last_added_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("last_added")
		and envelope["last_added"] == "copper"
	)
	proof["get_last_added_value_is_string_or_null"] = (
		typeof(registry_state.source_content_loader_get_last_added_state("copper")["last_added"]) == TYPE_STRING
		and registry_state.source_content_loader_get_last_added_state(null)["last_added"] == null
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderGetLastAddedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
