extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_maps_load_all_state(["maze", "veins"], true, "msav", -1, "", [{"path": "c/a.msav", "extension": "MSAV", "load_throws": false, "error": ""}, {"path": "c/b.txt", "extension": "txt", "load_throws": false, "error": ""}, {"path": "c/d.msav", "extension": "msav", "load_throws": true, "error": "bad"}], [{"path": "w/9/x.msav", "parent_name": "9"}], [{"mod": "mymod", "path": "mod/y.msav", "load_throws": false, "error": ""}])
	proof["default_paths_folder"] = r.get("ops")[0] == ["load_map", "maps/default/maze.msav", false] and r.get("ops")[1] == ["load_map", "maps/default/veins.msav", false]
	proof["custom_ext_case"] = ["load_map", "c/a.msav", true] in r.get("ops") and not (["load_map", "c/b.txt", true] in r.get("ops"))
	proof["custom_throw_continues"] = ["log_err", "Failed to load custom map file '@'!", "c/d.msav"] in r.get("ops") and ["log_err", "bad"] in r.get("ops")
	var workshop_entry: Dictionary = {}
	for entry in r.get("loaded"):
		if entry.get("workshop"):
			workshop_entry = entry
	proof["workshop_steamid"] = workshop_entry.get("steamid") == "9" and workshop_entry.get("custom") == false
	proof["mod_assigned"] = r.get("loaded")[r.get("loaded").size() - 1].get("mod") == "mymod"
	var thrown: Dictionary = state.source_maps_load_all_state(["maze", "veins"], false, "msav", 1, "iofail", [{"path": "c/a.msav", "extension": "msav", "load_throws": false, "error": ""}], [], [])
	proof["default_throw_wraps"] = thrown.get("thrown") == true and thrown.get("wrapped") == "RuntimeException" and thrown.get("cause") == "iofail" and thrown.get("ops") == [["load_map", "maps/maze.msav", false], ["load_map", "maps/veins.msav", false]]
	proof["achievement_before_load"] = r.get("ops").find(["achievement_complete", "downloadMapWorkshop"]) < r.get("ops").find(["load_map", "w/9/x.msav", false])
	proof["ops_order"] = r.get("ops")[2] == ["load_map", "c/a.msav", true] and r.get("ops")[r.get("ops").size() - 1] == ["load_map", "mod/y.msav", false]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsLoadAllProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
