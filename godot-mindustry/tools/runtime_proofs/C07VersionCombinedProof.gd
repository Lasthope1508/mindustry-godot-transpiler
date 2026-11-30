extends Node

const version_state := preload("res://src/game/SourceVersionState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Version.combined() (N2550):
	# Version.combined() (Version.java:81-86):
	#     /** get menu version without colors */
	#     public static String combined(){
	#         if(build == -1){
	#             return "custom build";
	#         }
	#         return (type.equals("official") ? modifier : type) + " build " + build + (revision == 0 ? "" : "." + revision) + (commitHash.equals("unknown") ? "" : " (" + commitHash + ")");
	#     }
	# A pure function: type/modifier/build/revision/
	# commitHash are the Version static fields, passed
	# here as parameters (the same shape as isAtLeast
	# N2548 and buildString N2549). Java int-to-string
	# concat, no padding (GDScript str(int) is the same
	# plain decimal). The proof drives the function with
	# synthetic field tuples (no live game state) and
	# pins every branch.
	# TRAP (== -1 exactly): the custom branch is build
	# == -1 ONLY -- build -2 takes the LONG branch,
	# unlike buildString (N2549) which checks build <
	# 0. TRAP (label): the label is modifier when type
	# == "official", otherwise type itself. TRAP
	# (revision 0): revision == 0 means NO suffix.
	# TRAP (negative revision): revision != 0 still
	# takes the suffix branch. TRAP (commit hash):
	# commitHash is appended only when it is not
	# "unknown", as " (" + commitHash + ")".
	# TRAP (Godot 4.6.2, the N2492 lesson): float zero
	# constants in one script all take the sign of the
	# first zero constant in the file -- this proof uses
	# no float literal at all (all numbers are ints or
	# strings).

	# build == -1 returns "custom build" whatever the
	# other fields are: -1 is the unset-build sentinel
	# from Version.load.
	proof["combined_custom_for_minus_one_build"] = (
		version_state.source_version_combined_state("official", "alpha", -1, 0, "unknown")["combined"] == "custom build"
		and version_state.source_version_combined_state("beta", "gamma", -1, 5, "abc123")["combined"] == "custom build"
	)

	# build -2 takes the LONG branch (unlike
	# buildString, which checks build < 0): (-2, 0)
	# -> "alpha build -2", and (-2, 3) ->
	# "alpha build -2.3".
	proof["combined_minus_two_takes_long_branch"] = (
		version_state.source_version_combined_state("official", "alpha", -2, 0, "unknown")["combined"] == "alpha build -2"
		and version_state.source_version_combined_state("official", "alpha", -2, 3, "unknown")["combined"] == "alpha build -2.3"
	)

	# type == "official" uses modifier as the label:
	# (official, alpha, 120, 0, unknown) ->
	# "alpha build 120".
	proof["combined_official_uses_modifier"] = (
		version_state.source_version_combined_state("official", "alpha", 120, 0, "unknown")["combined"] == "alpha build 120"
		and version_state.source_version_combined_state("official", "beta", 7, 1, "unknown")["combined"] == "beta build 7.1"
	)

	# Any other type uses type itself as the label:
	# (beta, alpha, 120, 0, unknown) ->
	# "beta build 120", and (custom, alpha, 5, 0,
	# unknown) -> "custom build 5".
	proof["combined_non_official_uses_type"] = (
		version_state.source_version_combined_state("beta", "alpha", 120, 0, "unknown")["combined"] == "beta build 120"
		and version_state.source_version_combined_state("custom", "alpha", 5, 0, "unknown")["combined"] == "custom build 5"
	)

	# revision == 0 means NO suffix: (official, alpha,
	# 120, 0, unknown) -> "alpha build 120" and (beta,
	# alpha, 1, 0, unknown) -> "beta build 1".
	proof["combined_revision_zero_no_suffix"] = (
		version_state.source_version_combined_state("official", "alpha", 120, 0, "unknown")["combined"] == "alpha build 120"
		and version_state.source_version_combined_state("beta", "alpha", 1, 0, "unknown")["combined"] == "beta build 1"
	)

	# The suffix branch: (official, alpha, 120, 1,
	# unknown) -> "alpha build 120.1" and (official,
	# alpha, 120, 12, unknown) -> "alpha build 120.12".
	proof["combined_revision_suffix"] = (
		version_state.source_version_combined_state("official", "alpha", 120, 1, "unknown")["combined"] == "alpha build 120.1"
		and version_state.source_version_combined_state("official", "alpha", 120, 12, "unknown")["combined"] == "alpha build 120.12"
	)

	# commitHash is appended only when it is not
	# "unknown": (official, alpha, 120, 1, abc123) ->
	# "alpha build 120.1 (abc123)", while "unknown"
	# adds nothing; the hash suffix composes with the
	# revision-0 no-suffix branch too.
	proof["combined_commit_hash_suffix"] = (
		version_state.source_version_combined_state("official", "alpha", 120, 1, "abc123")["combined"] == "alpha build 120.1 (abc123)"
		and version_state.source_version_combined_state("official", "alpha", 120, 1, "unknown")["combined"] == "alpha build 120.1"
		and version_state.source_version_combined_state("official", "alpha", 120, 0, "deadbeef")["combined"] == "alpha build 120 (deadbeef)"
	)

	# The result is the one-key envelope
	# {"combined": String}.
	var envelope: Dictionary = version_state.source_version_combined_state("official", "alpha", 120, 1, "unknown")
	proof["combined_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("combined")
		and envelope["combined"] is String
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C07VersionCombinedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
