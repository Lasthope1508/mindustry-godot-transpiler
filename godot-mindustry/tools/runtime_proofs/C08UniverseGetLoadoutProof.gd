extends Node

const state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var basic: Dictionary = {"name": "basic-shard", "file": null}
	var a: Dictionary = {"name": "a", "file": null}
	var b: Dictionary = {"name": "b", "file": "last-b"}
	var c: Dictionary = {"name": "c", "file": "last-b"}
	var loadouts: Array = [a, b, c]
	var n: Dictionary = state.source_universe_get_loadout_state(true, "core-shard", "last-b", loadouts, basic)
	proof["null_basic_shard"] = is_same(n.get("loadout"), basic) and n.get("settings_key") == "" and n.get("found") == false
	var f: Dictionary = state.source_universe_get_loadout_state(false, "core-shard", "last-b", loadouts, basic)
	proof["find_match"] = is_same(f.get("loadout"), b) and f.get("found") == true and f.get("used_first") == false
	var g: Dictionary = state.source_universe_get_loadout_state(false, "core-shard", "", loadouts, basic)
	proof["find_skips_null_file"] = is_same(g.get("loadout"), a) and g.get("found") == false
	var h: Dictionary = state.source_universe_get_loadout_state(false, "core-nucleus", "missing", loadouts, basic)
	proof["first_fallback"] = is_same(h.get("loadout"), a) and h.get("used_first") == true
	var e: Dictionary = state.source_universe_get_loadout_state(false, "core-shard", "x", [], basic)
	proof["empty_null"] = e.get("loadout") == null and e.get("used_first") == false
	proof["settings_key"] = f.get("settings_key") == "lastloadout-core-shard" and h.get("settings_key") == "lastloadout-core-nucleus"
	proof["identity_same"] = is_same(f.get("loadout"), loadouts[1])
	proof["input_not_mutated"] = loadouts.size() == 3 and is_same(loadouts[0], a)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseGetLoadoutProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
