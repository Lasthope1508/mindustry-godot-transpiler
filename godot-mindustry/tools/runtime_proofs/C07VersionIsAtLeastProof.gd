extends Node

const version_state := preload("res://src/game/SourceVersionState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Version.isAtLeast(int, int, String) (N2548):
	# Version.isAtLeast(int, int, String) (Version.java:64-74):
	#     public static boolean isAtLeast(int build, int revision, String str){
	#         if(build <= 0 || str == null || str.isEmpty()) return true;
	#
	#         int dot = str.indexOf('.');
	#         if(dot != -1){
	#             int major = Strings.parseInt(str.substring(0, dot), 0), minor = Strings.parseInt(str.substring(dot + 1), 0);
	#             return build > major || (build == major && revision >= minor);
	#         }else{
	#             return build >= Strings.parseInt(str, 0);
	#         }
	#     }
	# A pure function: build/revision are parameters of the
	# method itself. The parse is arc Strings.parseInt
	# (arc Strings.java:506-560), reproduced by the local
	# helper _strings_parse_int -- NOT a precomputed input,
	# because parsing IS the core logic of this method.
	# TRAP (guard order): build <= 0 returns true EVEN
	# when str is null or empty -- the guard is evaluated
	# first, all three conditions together, before any
	# parse. TRAP (first dot): indexOf('.') is the FIRST
	# dot -- "120.1.2" parses minor from "1.2" (fails ->
	# default 0), "120." parses minor from "" (-> 0),
	# ".5" parses major from "" (-> 0). TRAP (branch
	# asymmetry): the dotted branch returns build > major
	# || (build == major && revision >= minor) while the
	# no-dot branch returns build >= parse(str). TRAP
	# (arc parse, NOT GDScript int()): " 120" (leading
	# space) -> default 0, "+120" -> 120, a 12-digit
	# overflow -> default 0. The proof drives the
	# function with synthetic version strings (no live
	# game state) and pins the guard, null/empty strings,
	# both branches, the first-dot rule, the arc parse
	# semantics, and the revision comparison.
	# TRAP (Godot 4.6.2, the N2492 lesson): float zero
	# constants in one script all take the sign of the
	# first zero constant in the file -- this proof uses
	# no float literal at all (all numbers are ints or
	# strings).

	# The guard build <= 0 returns true before any parse
	# -- even for null/empty strings and for a version
	# string that would otherwise fail.
	proof["is_at_least_guard_build_non_positive"] = (
		version_state.source_version_is_at_least_state(0, 0, null)["is_at_least"] == true
		and version_state.source_version_is_at_least_state(0, 0, "")["is_at_least"] == true
		and version_state.source_version_is_at_least_state(-1, 0, "999")["is_at_least"] == true
		and version_state.source_version_is_at_least_state(-5, 0, null)["is_at_least"] == true
	)

	# A null or empty string returns true (with a
	# positive build) -- the guard, not the parse.
	proof["is_at_least_null_or_empty_string"] = (
		version_state.source_version_is_at_least_state(120, 0, null)["is_at_least"] == true
		and version_state.source_version_is_at_least_state(120, 0, "")["is_at_least"] == true
	)

	# Dotted branch: build > major wins outright; build
	# == major falls through to revision >= minor; build
	# < major fails whatever the revision is.
	proof["is_at_least_dotted_branch"] = (
		version_state.source_version_is_at_least_state(120, 1, "120.1")["is_at_least"] == true
		and version_state.source_version_is_at_least_state(120, 0, "120.1")["is_at_least"] == false
		and version_state.source_version_is_at_least_state(121, 0, "120.1")["is_at_least"] == true
		and version_state.source_version_is_at_least_state(119, 9, "120.1")["is_at_least"] == false
	)

	# indexOf('.') is the FIRST dot: "120.2.1" parses
	# minor from "2.1" (fails -> 0, so revision 0
	# passes), "120." parses minor from "" (-> 0), and
	# ".5" parses major from "" (-> 0, so build 1 wins).
	# A parser taking the LAST dot (minor 1) or parsing
	# "2.1" as 2 would fail the first case; a parser
	# reading major 5 would fail the third.
	proof["is_at_least_first_dot_only"] = (
		version_state.source_version_is_at_least_state(120, 0, "120.2.1")["is_at_least"] == true
		and version_state.source_version_is_at_least_state(120, 0, "120.")["is_at_least"] == true
		and version_state.source_version_is_at_least_state(1, 0, ".5")["is_at_least"] == true
	)

	# No-dot branch: build >= parse(str), with the `=`
	# on build (unlike the dotted branch, where the `=`
	# sits on revision).
	proof["is_at_least_no_dot_branch"] = (
		version_state.source_version_is_at_least_state(120, 0, "120")["is_at_least"] == true
		and version_state.source_version_is_at_least_state(121, 0, "120")["is_at_least"] == true
		and version_state.source_version_is_at_least_state(119, 0, "120")["is_at_least"] == false
		and version_state.source_version_is_at_least_state(120, 0, "119")["is_at_least"] == true
	)

	# Arc parseInt semantics (Strings.java:506-560), NOT
	# GDScript int(): "+120" parses to 120 (so build 1
	# fails), " 120" fails (leading space -> default 0,
	# so build 1 passes), "12a" fails (-> 0), "-" alone
	# fails (-> 0), "2147483648" overflows int32 (-> 0,
	# so build 1 passes -- a 64-bit parse would fail),
	# while "2147483647" parses exactly (build
	# 2147483647 passes) and "-120" parses to -120.
	proof["is_at_least_parse_int_arc_semantics"] = (
		version_state.source_version_is_at_least_state(1, 0, "+120")["is_at_least"] == false
		and version_state.source_version_is_at_least_state(1, 0, " 120")["is_at_least"] == true
		and version_state.source_version_is_at_least_state(1, 0, "12a")["is_at_least"] == true
		and version_state.source_version_is_at_least_state(1, 0, "-")["is_at_least"] == true
		and version_state.source_version_is_at_least_state(1, 0, "2147483648")["is_at_least"] == true
		and version_state.source_version_is_at_least_state(2147483647, 0, "2147483647")["is_at_least"] == true
		and version_state.source_version_is_at_least_state(1, 0, "-120")["is_at_least"] == true
	)

	# Revision comparison in the dotted branch only
	# matters when build == major: revision 2 passes,
	# revision 0 fails, revision 1 (equal) passes.
	proof["is_at_least_revision_comparison"] = (
		version_state.source_version_is_at_least_state(120, 2, "120.1")["is_at_least"] == true
		and version_state.source_version_is_at_least_state(120, 0, "120.1")["is_at_least"] == false
		and version_state.source_version_is_at_least_state(120, 1, "120.1")["is_at_least"] == true
	)

	# The result is the one-key envelope {"is_at_least":
	# bool}.
	var envelope: Dictionary = version_state.source_version_is_at_least_state(120, 1, "120.1")
	proof["is_at_least_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("is_at_least")
		and envelope["is_at_least"] is bool
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C07VersionIsAtLeastProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
