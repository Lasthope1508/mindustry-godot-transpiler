extends Node

const state := preload("res://src/game/SourceWavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Waves.get() (N2683):
	# core/src/mindustry/game/Waves.java:17-256
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.
	# Expected rows: [type, begin, end, spacing, max,
	# unitScaling, shields, shieldScaling, unitAmount,
	# effect, items] for all 28 groups, defaults applied.

	var expected: Array = [
		["dagger", 0, 10, 1, 30, 2.0, 0.0, 0.0, 1, null, null],
		["crawler", 4, 13, 1, 40, 1.5, 0.0, 0.0, 2, null, null],
		["flare", 12, 16, 1, 40, 1.0, 0.0, 0.0, 1, null, null],
		["dagger", 11, 2147483647, 2, 4, 1.7, 0.0, 25.0, 1, null, null],
		["pulsar", 13, 2147483647, 3, 25, 0.5, 0.0, 0.0, 1, null, null],
		["mace", 7, 30, 3, 40, 2.0, 0.0, 0.0, 1, null, null],
		["dagger", 12, 2147483647, 2, 14, 1.0, 0.0, 20.0, 4, null, null],
		["mace", 28, 40, 3, 40, 1.0, 0.0, 20.0, 1, null, null],
		["spiroct", 45, 2147483647, 3, 10, 1.0, 100.0, 30.0, 1, "overdrive", null],
		["pulsar", 120, 2147483647, 2, 40, 3.0, 0.0, 0.0, 5, "overdrive", null],
		["flare", 16, 2147483647, 2, 20, 1.0, 0.0, 20.0, 1, null, null],
		["quasar", 82, 2147483647, 3, 40, 3.0, 0.0, 30.0, 4, "overdrive", null],
		["pulsar", 41, 2147483647, 5, 25, 3.0, 640.0, 0.0, 1, null, null],
		["fortress", 40, 2147483647, 5, 20, 2.0, 0.0, 30.0, 2, null, null],
		["nova", 35, 60, 3, 40, 2147483648.0, 0.0, 0.0, 4, "overdrive", {"item": "blastCompound", "amount": 60}],
		["dagger", 42, 130, 3, 30, 2147483648.0, 0.0, 0.0, 4, "overdrive", {"item": "pyratite", "amount": 100}],
		["horizon", 40, 2147483647, 2, 40, 2.0, 0.0, 20.0, 2, null, null],
		["flare", 50, 2147483647, 5, 20, 3.0, 100.0, 10.0, 4, "overdrive", null],
		["zenith", 50, 2147483647, 5, 16, 3.0, 0.0, 30.0, 2, null, null],
		["nova", 53, 2147483647, 4, 40, 3.0, 0.0, 30.0, 2, null, null],
		["atrax", 31, 2147483647, 3, 40, 1.0, 0.0, 10.0, 4, null, null],
		["scepter", 41, 2147483647, 30, 40, 1.0, 0.0, 30.0, 1, null, null],
		["reign", 81, 2147483647, 40, 40, 1.0, 0.0, 30.0, 1, null, null],
		["antumbra", 120, 2147483647, 40, 40, 1.0, 0.0, 30.0, 1, null, null],
		["vela", 100, 2147483647, 30, 40, 1.0, 0.0, 30.0, 1, null, null],
		["corvus", 145, 2147483647, 35, 40, 1.0, 100.0, 30.0, 1, null, null],
		["horizon", 90, 2147483647, 4, 40, 3.0, 40.0, 30.0, 2, null, null],
		["toxopid", 210, 2147483647, 35, 40, 1.0, 1000.0, 35.0, 1, null, null],
	]
	var built: Dictionary = state.source_waves_get_state(null, true)
	var spawns: Array = built.get("spawns")
	proof["waves_get_builds_28_groups"] = spawns.size() == 28
	var first: Dictionary = spawns[0]
	proof["waves_get_first_group_exact"] = first.get("type") == "dagger" and first.get("begin") == 0 and first.get("end") == 10 and first.get("spacing") == 1 and first.get("max") == 30 and first.get("unitScaling") == 2.0 and first.get("shields") == 0.0 and first.get("shieldScaling") == 0.0 and first.get("unitAmount") == 1 and first.get("spawn") == -1 and first.get("payloads") == null and first.get("effect") == null and first.get("items") == null and first.get("team") == null
	var table_exact: bool = spawns.size() == expected.size()
	for i in expected.size():
		var g: Dictionary = spawns[i]
		var e: Array = expected[i]
		var items_ok: bool = (g.get("items") == null and e[10] == null) or (g.get("items") != null and e[10] != null and g.get("items").get("item") == e[10].get("item") and g.get("items").get("amount") == e[10].get("amount"))
		table_exact = table_exact and g.get("type") == e[0] and g.get("begin") == e[1] and g.get("end") == e[2] and g.get("spacing") == e[3] and g.get("max") == e[4] and g.get("unitScaling") == e[5] and g.get("shields") == e[6] and g.get("shieldScaling") == e[7] and g.get("unitAmount") == e[8] and g.get("effect") == e[9] and items_ok and g.get("spawn") == -1 and g.get("payloads") == null and g.get("team") == null
	proof["waves_get_full_table_exact"] = table_exact
	var cached: Array = [{"type": "sentinel"}]
	var again: Dictionary = state.source_waves_get_state(cached, true)
	proof["waves_get_cached_returned_as_is"] = is_same(again.get("spawns"), cached) and is_same(again.get("cached_spawns"), cached)
	proof["waves_get_build_caches_table"] = is_same(built.get("spawns"), built.get("cached_spawns"))
	var empty_a: Dictionary = state.source_waves_get_state(null, false)
	var empty_b: Dictionary = state.source_waves_get_state(null, false)
	proof["waves_get_no_dagger_empty_fresh"] = empty_a.get("spawns").is_empty() and empty_a.get("cached_spawns") == null and not is_same(empty_a.get("spawns"), empty_b.get("spawns"))
	var nova: Dictionary = spawns[14]
	proof["waves_get_defaults_applied"] = nova.get("unitScaling") == 2147483648.0 and nova.get("max") == 40 and nova.get("shields") == 0.0 and nova.get("shieldScaling") == 0.0
	var effect_count: int = 0
	for g in spawns:
		if g.get("effect") == "overdrive":
			effect_count += 1
	proof["waves_get_items_and_effects"] = effect_count == 6 and spawns[14].get("items").get("item") == "blastCompound" and spawns[14].get("items").get("amount") == 60 and spawns[15].get("items").get("item") == "pyratite" and spawns[15].get("items").get("amount") == 100

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WavesGetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
