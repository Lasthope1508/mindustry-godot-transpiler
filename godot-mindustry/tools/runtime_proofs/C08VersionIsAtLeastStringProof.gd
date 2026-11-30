extends Node

const version_state := preload("res://src/game/SourceVersionState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Version.isAtLeast(String) (N2552):
	# Version.isAtLeast(String) (Version.java:59-61):
	#     /** @return whether the current game version is greater than the specified version string, e.g. "120.1"*/
	#     public static boolean isAtLeast(String str){
	#         return isAtLeast(build, revision, str);
	#     }
	# A pure delegate into source_version_is_at_least_state
	# (N2548): build and revision are the Version static
	# fields, passed here as parameters
	# (current_build/current_revision), the same shape as
	# buildString (N2549) and combined (N2550). NO logic
	# is copied -- the guard (build <= 0 || str == null
	# || str.isEmpty() -> true), the first-dot rule, the
	# branch asymmetry and the arc parse semantics all
	# live in the callee. The proof drives the function
	# with synthetic version strings (no live game
	# state) and pins the delegation itself (the same
	# inputs give the same result as the 3-arg function),
	# the inherited guard, null/empty strings, both
	# branches, the first-dot rule, and the arc parse
	# semantics.
	# TRAP (Godot 4.6.2, the N2492 lesson): float zero
	# constants in one script all take the sign of the
	# first zero constant in the file -- this proof uses
	# no float literal at all (all numbers are ints or
	# strings).

	# The delegate returns exactly what the 3-arg
	# function returns for the same inputs -- dotted,
	# no-dot, guard and parse cases alike. A
	# reimplementation that diverged on any of them
	# would fail this key.
	proof["is_at_least_string_delegates_to_three_arg"] = (
		version_state.source_version_is_at_least_string_state(120, 1, "120.1")["is_at_least"] == version_state.source_version_is_at_least_state(120, 1, "120.1")["is_at_least"]
		and version_state.source_version_is_at_least_string_state(120, 0, "120.1")["is_at_least"] == version_state.source_version_is_at_least_state(120, 0, "120.1")["is_at_least"]
		and version_state.source_version_is_at_least_string_state(119, 0, "120")["is_at_least"] == version_state.source_version_is_at_least_state(119, 0, "120")["is_at_least"]
		and version_state.source_version_is_at_least_string_state(0, 0, null)["is_at_least"] == version_state.source_version_is_at_least_state(0, 0, null)["is_at_least"]
		and version_state.source_version_is_at_least_string_state(1, 0, " 120")["is_at_least"] == version_state.source_version_is_at_least_state(1, 0, " 120")["is_at_least"]
	)

	# The guard build <= 0 returns true before any parse
	# -- even for null/empty strings and for a version
	# string that would otherwise fail (inherited from
	# the callee N2548).
	proof["is_at_least_string_guard_build_non_positive"] = (
		version_state.source_version_is_at_least_string_state(0, 0, null)["is_at_least"] == true
		and version_state.source_version_is_at_least_string_state(0, 0, "")["is_at_least"] == true
		and version_state.source_version_is_at_least_string_state(-1, 0, "999")["is_at_least"] == true
		and version_state.source_version_is_at_least_string_state(-5, 0, null)["is_at_least"] == true
	)

	# A null or empty string returns true (with a
	# positive build) -- the guard, not the parse.
	proof["is_at_least_string_null_or_empty"] = (
		version_state.source_version_is_at_least_string_state(120, 0, null)["is_at_least"] == true
		and version_state.source_version_is_at_least_string_state(120, 0, "")["is_at_least"] == true
	)

	# Dotted branch: build > major wins outright; build
	# == major falls through to revision >= minor; build
	# < major fails whatever the revision is.
	proof["is_at_least_string_dotted_branch"] = (
		version_state.source_version_is_at_least_string_state(120, 1, "120.1")["is_at_least"] == true
		and version_state.source_version_is_at_least_string_state(120, 0, "120.1")["is_at_least"] == false
		and version_state.source_version_is_at_least_string_state(121, 0, "120.1")["is_at_least"] == true
		and version_state.source_version_is_at_least_string_state(119, 9, "120.1")["is_at_least"] == false
	)

	# No-dot branch: build >= parse(str), with the `=`
	# on build (unlike the dotted branch, where the `=`
	# sits on revision).
	proof["is_at_least_string_no_dot_branch"] = (
		version_state.source_version_is_at_least_string_state(120, 0, "120")["is_at_least"] == true
		and version_state.source_version_is_at_least_string_state(121, 0, "120")["is_at_least"] == true
		and version_state.source_version_is_at_least_string_state(119, 0, "120")["is_at_least"] == false
		and version_state.source_version_is_at_least_string_state(120, 0, "119")["is_at_least"] == true
	)

	# indexOf('.') is the FIRST dot: "120.2.1" parses
	# minor from "2.1" (fails -> 0, so revision 0
	# passes), "120." parses minor from "" (-> 0), and
	# ".5" parses major from "" (-> 0, so build 1 wins).
	proof["is_at_least_string_first_dot_only"] = (
		version_state.source_version_is_at_least_string_state(120, 0, "120.2.1")["is_at_least"] == true
		and version_state.source_version_is_at_least_string_state(120, 0, "120.")["is_at_least"] == true
		and version_state.source_version_is_at_least_string_state(1, 0, ".5")["is_at_least"] == true
	)

	# Arc parseInt semantics (Strings.java:506-560), NOT
	# GDScript int(): "+120" parses to 120 (so build 1
	# fails), " 120" fails (leading space -> default 0,
	# so build 1 passes), "12a" fails (-> 0), "-" alone
	# fails (-> 0), "2147483648" overflows int32 (-> 0,
	# so build 1 passes), while "2147483647" parses
	# exactly (build 2147483647 passes) and "-120"
	# parses to -120.
	proof["is_at_least_string_parse_int_arc_semantics"] = (
		version_state.source_version_is_at_least_string_state(1, 0, "+120")["is_at_least"] == false
		and version_state.source_version_is_at_least_string_state(1, 0, " 120")["is_at_least"] == true
		and version_state.source_version_is_at_least_string_state(1, 0, "12a")["is_at_least"] == true
		and version_state.source_version_is_at_least_string_state(1, 0, "-")["is_at_least"] == true
		and version_state.source_version_is_at_least_string_state(1, 0, "2147483648")["is_at_least"] == true
		and version_state.source_version_is_at_least_string_state(2147483647, 0, "2147483647")["is_at_least"] == true
		and version_state.source_version_is_at_least_string_state(1, 0, "-120")["is_at_least"] == true
	)

	# The result is the one-key envelope {"is_at_least":
	# bool}.
	var envelope: Dictionary = version_state.source_version_is_at_least_string_state(120, 1, "120.1")
	proof["is_at_least_string_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("is_at_least")
		and envelope["is_at_least"] is bool
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08VersionIsAtLeastStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
