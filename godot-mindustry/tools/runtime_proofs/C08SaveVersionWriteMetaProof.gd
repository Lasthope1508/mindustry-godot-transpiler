extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ok: Dictionary = state.source_save_version_write_meta_state({"wave": "999", "custom": "keep"}, true, ["a", "b"], 12345, false, 777, 42, "map1", 3, 1.0, 2.5, "{s}", "{r}", null, "{l}", "{m}", true, "{g}", 10, 20, "(1,2)", "dagger", true, false, 9, 1, 2)
	proof["campaign_and_node_ops"] = ok.get("ops")[0] == ["sector_prepare"] and ok.get("ops")[2] == ["node_save", "a"] and ok.get("ops")[4] == ["write_string_map"]
	proof["defaults_overwrite_tags"] = ok.get("result").get("wave") == "3" and ok.get("result").get("custom") == "keep" and ok.get("result").get("saved") == "12345"
	var head: Dictionary = state.source_save_version_write_meta_state(null, false, [], 1, true, 777, 1, "m", 1, 0.0, 0.0, "", "", "preset1", "", "", false, "{g}", 1, 1, "(0,0)", "dagger", false, true, 5, 1, 0)
	proof["headless_branches"] = head.get("result").get("playtime") == "0" and head.get("result").get("controlGroups") == "null" and head.get("result").get("controlledType") == "null"
	proof["sector_preset_empty_placeholder"] = ok.get("result").get("sectorPreset") == "" and head.get("result").get("sectorPreset") == "preset1"
	proof["float_and_bool_stringify"] = ok.get("result").get("tick") == "1.0" and ok.get("result").get("wavetime") == "2.5" and ok.get("result").get("nocores") == "true"
	proof["playerteam_and_assets"] = ok.get("result").get("playerteam") == "1" and ok.get("result").get("hasExternalAssets") == "true" and head.get("result").get("playerteam") == "5" and head.get("result").get("hasExternalAssets") == "false"
	var npe: Dictionary = state.source_save_version_write_meta_state(null, false, [], 1, false, 7, 1, "m", 1, 0.0, 0.0, "", "", null, "", "", false, "{g}", 1, 1, "(0,0)", null, false, false, 0, 1, 0)
	proof["no_control_npe_no_write"] = npe.get("thrown") == true and npe.get("error") == "NullPointerException" and not npe.get("ops").has(["write_string_map"])
	proof["independent_calls"] = state.source_save_version_write_meta_state(null, false, [], 9, true, 0, 1, "x", 2, 3.0, 4.0, "", "", null, "", "", false, "", 1, 1, "", null, false, false, 0, 1, 0).get("result").get("mapname") == "x"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionWriteMetaProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
