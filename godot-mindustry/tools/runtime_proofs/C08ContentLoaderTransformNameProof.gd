extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.transformName(String) (N2553):
	# ContentLoader.transformName(String) (ContentLoader.java:184-186):
	#     public String transformName(String name){
	#         return currentMod == null ? name : currentMod.name + "-" + name;
	#     }
	# A pure function on the frame: current_mod_name
	# is the current mod name, precomputed from
	# currentMod (ContentLoader.java:30, `private
	# @Nullable LoadedMod currentMod`; LoadedMod.name
	# is `public final String name` at Mods.java:1263)
	# -- null when currentMod == null, else the mod
	# name string. Only the mod name is read here,
	# so the frame carries the name, not the whole
	# LoadedMod. The proof drives the function with
	# synthetic frames (no live game state) and pins
	# every branch.
	# TRAP (null mod): currentMod == null returns the
	# name unchanged -- no prefix, no "-" added.
	# TRAP (dash): with a mod set the result is
	# modName + "-" + name -- the dash appears only
	# when a mod is set. TRAP (empty name): name may
	# be the empty string -- the prefix still applies
	# with a mod ("" -> "modName-"), and a null mod
	# still returns "" unchanged. TRAP (empty mod
	# name): the Java test is currentMod == null, NOT
	# the mod name being empty -- an empty-string mod
	# name still prefixes "-" ("" + "-" + name =
	# "-name"). TRAP (Godot 4.6.2, the N2492 lesson):
	# float zero constants in one script all take the
	# sign of the first zero constant in the file --
	# this proof uses no float literal at all (all
	# values are ints or strings).

	# Null mod returns the name unchanged (no prefix,
	# no dash), for a plain name and for a name that
	# already contains a dash.
	proof["transform_name_null_mod_returns_name"] = (
		registry_state.source_content_loader_transform_name_state("copper", null)["transformed_name"] == "copper"
		and registry_state.source_content_loader_transform_name_state("copper-wall", null)["transformed_name"] == "copper-wall"
	)

	# With a mod, the result is modName + "-" + name.
	proof["transform_name_mod_prefixes_name"] = (
		registry_state.source_content_loader_transform_name_state("copper", "my-mod")["transformed_name"] == "my-mod-copper"
		and registry_state.source_content_loader_transform_name_state("copper-wall", "my-mod")["transformed_name"] == "my-mod-copper-wall"
	)

	# Empty name with a mod: the prefix still applies
	# ("" -> "my-mod-").
	proof["transform_name_empty_name_with_mod"] = (
		registry_state.source_content_loader_transform_name_state("", "my-mod")["transformed_name"] == "my-mod-"
	)

	# Empty name with a null mod: still "" unchanged.
	proof["transform_name_empty_name_null_mod"] = (
		registry_state.source_content_loader_transform_name_state("", null)["transformed_name"] == ""
	)

	# A mod name that already contains a dash prefixes
	# as-is ("a-b" + "copper" -> "a-b-copper").
	proof["transform_name_mod_name_with_dash"] = (
		registry_state.source_content_loader_transform_name_state("copper", "a-b")["transformed_name"] == "a-b-copper"
	)

	# A name with a dash under a null mod is returned
	# unchanged -- no dash is added by the function
	# itself.
	proof["transform_name_name_with_dash_null_mod"] = (
		registry_state.source_content_loader_transform_name_state("copper-wall", null)["transformed_name"] == "copper-wall"
		and registry_state.source_content_loader_transform_name_state("a-b-c", null)["transformed_name"] == "a-b-c"
	)

	# The Java test is currentMod == null, NOT the mod
	# name being empty -- an empty-string mod name
	# still prefixes "-" ("" + "-" + name = "-copper").
	proof["transform_name_empty_mod_name_still_prefixes"] = (
		registry_state.source_content_loader_transform_name_state("copper", "")["transformed_name"] == "-copper"
	)

	# The result is the one-key envelope
	# {"transformed_name": String}.
	var envelope: Dictionary = registry_state.source_content_loader_transform_name_state("copper", "my-mod")
	proof["transform_name_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("transformed_name")
		and envelope["transformed_name"] is String
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderTransformNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
