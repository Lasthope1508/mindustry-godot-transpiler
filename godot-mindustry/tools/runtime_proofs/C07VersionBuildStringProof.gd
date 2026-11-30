extends Node

const version_state := preload("res://src/game/SourceVersionState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Version.buildString() (N2549):
	# Version.buildString() (Version.java:76-78):
	#     public static String buildString(){
	#         return build < 0 ? "custom" : build + (revision == 0 ? "" : "." + revision);
	#     }
	# A pure function: build/revision are the Version
	# static fields, passed here as parameters (the same
	# shape as isAtLeast N2548). Java int-to-string
	# concat, no padding (GDScript str(int) is the same
	# plain decimal). The proof drives the function with
	# synthetic build/revision pairs (no live game
	# state) and pins every branch.
	# TRAP (any negative): the condition is build < 0 --
	# EVERY negative build returns "custom", unlike
	# combined() (Version.java:81, N2550) which checks
	# build == -1 exactly. TRAP (build 0): build = 0
	# returns "0", NOT "custom". TRAP (revision 0):
	# revision == 0 means NO suffix. TRAP (negative
	# revision): revision != 0 still takes the suffix
	# branch, so (120, -1) -> "120.-1".
	# TRAP (Godot 4.6.2, the N2492 lesson): float zero
	# constants in one script all take the sign of the
	# first zero constant in the file -- this proof uses
	# no float literal at all (all numbers are ints or
	# strings).

	# Any negative build returns "custom": -1 (the
	# unset-build sentinel from Version.load), -2, and
	# -100 all take the custom branch whatever the
	# revision is.
	proof["build_string_custom_for_negative_build"] = (
		version_state.source_version_build_string_state(-1, 0)["build_string"] == "custom"
		and version_state.source_version_build_string_state(-1, 5)["build_string"] == "custom"
		and version_state.source_version_build_string_state(-2, 0)["build_string"] == "custom"
		and version_state.source_version_build_string_state(-100, 3)["build_string"] == "custom"
	)

	# build = 0 is NOT custom: (0, 0) -> "0" and
	# (0, 5) -> "0.5" -- only negatives are custom.
	proof["build_string_zero_build_is_zero"] = (
		version_state.source_version_build_string_state(0, 0)["build_string"] == "0"
		and version_state.source_version_build_string_state(0, 5)["build_string"] == "0.5"
	)

	# revision == 0 means NO suffix: (120, 0) -> "120"
	# and (1, 0) -> "1".
	proof["build_string_revision_zero_no_suffix"] = (
		version_state.source_version_build_string_state(120, 0)["build_string"] == "120"
		and version_state.source_version_build_string_state(1, 0)["build_string"] == "1"
	)

	# The suffix branch: (120, 1) -> "120.1" and
	# (120, 12) -> "120.12" -- the dot is literal, the
	# revision is plain decimal.
	proof["build_string_revision_suffix"] = (
		version_state.source_version_build_string_state(120, 1)["build_string"] == "120.1"
		and version_state.source_version_build_string_state(120, 12)["build_string"] == "120.12"
	)

	# A negative revision still takes the suffix branch
	# (the ternary tests revision == 0 only): (120, -1)
	# -> "120.-1".
	proof["build_string_negative_revision"] = (
		version_state.source_version_build_string_state(120, -1)["build_string"] == "120.-1"
	)

	# Java int-to-string concat, no padding: (7, 3) ->
	# "7.3" (not "07.03") and (100, 5) -> "100.5".
	proof["build_string_no_padding"] = (
		version_state.source_version_build_string_state(7, 3)["build_string"] == "7.3"
		and version_state.source_version_build_string_state(100, 5)["build_string"] == "100.5"
	)

	# int32-max values round-trip as plain decimal:
	# (2147483647, 0) -> "2147483647" and
	# (2147483647, 2147483647) ->
	# "2147483647.2147483647".
	proof["build_string_large_values"] = (
		version_state.source_version_build_string_state(2147483647, 0)["build_string"] == "2147483647"
		and version_state.source_version_build_string_state(2147483647, 2147483647)["build_string"] == "2147483647.2147483647"
	)

	# The result is the one-key envelope
	# {"build_string": String}.
	var envelope: Dictionary = version_state.source_version_build_string_state(120, 1)
	proof["build_string_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("build_string")
		and envelope["build_string"] is String
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C07VersionBuildStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
