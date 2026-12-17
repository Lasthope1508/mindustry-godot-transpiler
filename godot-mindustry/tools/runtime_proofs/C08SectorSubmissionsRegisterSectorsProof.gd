extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_sector_submissions_register_sectors_state()
	proof["register_sectors_count"] = r.get("count") == 46 and r.get("registrations").size() == 46
	proof["register_sectors_first"] = r.get("registrations")[0].get("sector") == 76 and r.get("registrations")[0].get("author") == "Tyrant-classZzz" and r.get("registrations")[0].get("difficulty") == 8.0
	proof["register_sectors_last_show_hidden"] = r.get("registrations")[45].get("sector") == 27 and r.get("ops").has(["show_hidden", 27])
	proof["register_sectors_shield_sectors"] = r.get("ops").has(["shield_sectors_add_all", 27, [246, 244, 242]])
	proof["register_sectors_presets"] = r.get("presets").size() == 3 and r.get("presets")[0].get("name") == "fallenVessel" and r.get("presets")[0].get("capture_wave") == 70 and r.get("presets")[2].get("name") == "cruxscape" and r.get("presets")[2].get("difficulty") == 10.0
	proof["register_sectors_capture_wave"] = r.get("registrations")[38].get("sector") == 202 and r.get("registrations")[38].get("capture_wave") == 33
	proof["register_sectors_default_wave_difficulty"] = r.get("registrations")[1].get("capture_wave") == -1 and r.get("registrations")[1].get("difficulty") == 0.0
	proof["register_sectors_keys"] = r.keys() == ["registrations", "count", "ops", "presets"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorSubmissionsRegisterSectorsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
