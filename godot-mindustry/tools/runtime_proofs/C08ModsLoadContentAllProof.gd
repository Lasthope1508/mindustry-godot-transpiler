extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func file_desc(overrides: Dictionary) -> Dictionary:
	var f: Dictionary = {"name": "copper.json", "name_without_extension": "copper", "extension": "json", "read_throws": null, "parse_throws": null, "loaded_null": false, "loaded_unlockable": true, "loaded_localized_name": "Copper", "loaded_text": "copper"}
	for key in overrides:
		f[key] = overrides[key]
	return f


func mod_desc(overrides: Dictionary) -> Dictionary:
	var m: Dictionary = {"name": "alpha", "meta_name": "Alpha", "has_main": false, "hidden": false, "main_throws": null, "content_order": null, "content_root_exists": false, "folders": {}}
	for key in overrides:
		m[key] = overrides[key]
	return m


func call_load(overrides: Dictionary) -> Dictionary:
	var a: Dictionary = {"ordered_mods": [mod_desc({})], "content_types": ["item", "block", "status", "unitCommand"], "initial_last_added": null}
	for key in overrides:
		a[key] = overrides[key]
	return state.source_mods_load_content_all_state(a["ordered_mods"], a["content_types"], a["initial_last_added"])


func _ready() -> void:
	var proof: Dictionary = {}

	var r0: Dictionary = call_load({"ordered_mods": [
		mod_desc({"name": "classmod", "meta_name": "ClassMod", "has_main": true}),
		mod_desc({"name": "hiddenmod", "meta_name": "Hidden", "has_main": true, "hidden": true}),
		mod_desc({"name": "plain", "meta_name": "Plain", "has_main": false, "hidden": true}),
	]})
	proof["load_content_class_mods"] = r0.get("ops").has(["main_load_content", "classmod"]) and not r0.get("ops").has(["main_load_content", "hiddenmod"]) and r0.get("ops").has(["hidden_checked", "plain", false]) and r0.get("ops").has(["hidden_checked", "hiddenmod", true]) and r0.get("ops").find(["set_current_mod", "classmod"]) < r0.get("ops").find(["main_load_content", "classmod"]) and r0.get("current_mod") == null and r0.get("thrown") == null

	var r1: Dictionary = call_load({"ordered_mods": [
		mod_desc({"name": "boom", "meta_name": "Boom", "has_main": true, "main_throws": {"type": "java.lang.RuntimeException", "message": "kaboom"}}),
		mod_desc({"name": "later", "meta_name": "Later", "has_main": true}),
	]})
	proof["load_content_main_throw"] = r1.get("thrown").get("type") == "java.lang.RuntimeException" and r1.get("current_mod") == "boom" and not r1.get("ops").has(["main_load_content", "later"]) and not r1.get("ops").has(["set_current_mod", null]) and not r1.get("ops").has(["finish_parsing"]) and not r1.get("ops").has(["fire_event", "ModContentLoadEvent"])

	var r2: Dictionary = call_load({"ordered_mods": [mod_desc({"content_root_exists": true, "folders": {
		"items": [file_desc({}), file_desc({"name": "lead.JSON", "name_without_extension": "lead", "extension": "JSON"}), file_desc({"name": "tin.hjson", "name_without_extension": "tin", "extension": "hjson", "loaded_localized_name": "Tin"})],
		"status": [file_desc({"name": "wet.json", "name_without_extension": "wet", "loaded_localized_name": "Wet"})],
		"unitcommands": [file_desc({"name": "move.json", "name_without_extension": "move", "loaded_localized_name": "Move"})],
	}})]})
	proof["load_content_scan_filter"] = r2.get("ops").has(["folder_checked", "alpha", "items", true]) and r2.get("ops").has(["folder_checked", "alpha", "blocks", false]) and r2.get("ops").has(["folder_checked", "alpha", "status", true]) and r2.get("ops").has(["folder_checked", "alpha", "unitcommands", true]) and r2.get("ops").has(["file_seen", "alpha", "items", "lead.JSON", "JSON", false]) and r2.get("runs") == [["alpha", "item", "copper.json"], ["alpha", "unitCommand", "move.json"], ["alpha", "item", "tin.hjson"], ["alpha", "status", "wet.json"]]

	var r3: Dictionary = call_load({"ordered_mods": [mod_desc({"content_order": ["tin", "copper"], "content_root_exists": true, "folders": {
		"items": [file_desc({}), file_desc({"name": "tin.json", "name_without_extension": "tin", "loaded_localized_name": "Tin"}), file_desc({"name": "zinc.json", "name_without_extension": "zinc", "loaded_localized_name": "Zinc"})],
		"blocks": [file_desc({"name": "copper.json", "name_without_extension": "copper", "loaded_localized_name": "Copper Block"})],
	}})]})
	proof["load_content_ordered"] = r3.get("runs") == [["alpha", "item", "tin.json"], ["alpha", "block", "copper.json"], ["alpha", "item", "zinc.json"]] and r3.get("ops").has(["ordered_put", "alpha", "item", "copper.json"]) and r3.get("ops").has(["ordered_put", "alpha", "block", "copper.json"]) and r3.get("ops").find(["runs_add", "alpha", "item", "tin.json", "ordered"]) < r3.get("ops").find(["runs_add", "alpha", "item", "zinc.json", "unordered"])

	var r4: Dictionary = call_load({"ordered_mods": [mod_desc({"content_order": ["ghost", "copper", "copper"], "content_root_exists": false})]})
	var r4b: Dictionary = call_load({"ordered_mods": [mod_desc({"content_order": ["copper", "copper"], "content_root_exists": true, "folders": {"items": [file_desc({})]}})]})
	proof["load_content_order_missing_dup"] = r4.get("ops").has(["log_warn", "Cannot find content defined in contentOrder: ghost"]) and r4.get("ops").has(["log_warn", "Cannot find content defined in contentOrder: copper"]) and r4.get("runs").is_empty() and r4b.get("runs") == [["alpha", "item", "copper.json"], ["alpha", "item", "copper.json"]]

	var r5: Dictionary = call_load({"ordered_mods": [
		mod_desc({"name": "beta", "meta_name": "Beta", "content_root_exists": true, "folders": {"items": [file_desc({"name": "zeta.json", "name_without_extension": "zeta"}), file_desc({"name": "Alpha.json", "name_without_extension": "Alpha"}), file_desc({"name": "mid.json", "name_without_extension": "mid"})]}}),
		mod_desc({"name": "aardvark", "meta_name": "Aardvark", "content_root_exists": true, "folders": {"items": [file_desc({"name": "aaa.json", "name_without_extension": "aaa"})]}}),
	]})
	proof["load_content_unordered_sort"] = r5.get("runs") == [["beta", "item", "Alpha.json"], ["beta", "item", "mid.json"], ["beta", "item", "zeta.json"], ["aardvark", "item", "aaa.json"]]

	var r6: Dictionary = call_load({"initial_last_added": "prev", "ordered_mods": [mod_desc({"content_root_exists": true, "folders": {"items": [
		file_desc({"name": "a.json", "name_without_extension": "a", "parse_throws": {"type": "java.lang.RuntimeException"}, "last_added_after": "partial-a"}),
		file_desc({"name": "b.json", "name_without_extension": "b", "parse_throws": {"type": "java.lang.IllegalStateException"}, "last_added_after": "partial-a"}),
		file_desc({"name": "c.json", "name_without_extension": "c", "read_throws": {"type": "java.io.IOException"}, "last_added_after": null}),
		file_desc({"name": "d.json", "name_without_extension": "d", "loaded_localized_name": "Dee", "last_added_after": "dee"}),
	]}})]})
	proof["load_content_parse_errors"] = r6.get("ops").has(["mark_error", "partial-a", "alpha", "a.json", "java.lang.RuntimeException"]) and r6.get("ops").has(["mark_error", "ErrorContent:new", "alpha", "b.json", "java.lang.IllegalStateException"]) and r6.get("ops").has(["mark_error", "ErrorContent:new", "alpha", "c.json", "java.io.IOException"]) and not r6.get("ops").has(["parse", "alpha", "c", "item"]) and r6.get("ops").has(["log_debug", "[Alpha] Loaded 'Dee'."])

	var r7: Dictionary = call_load({"ordered_mods": [mod_desc({"content_root_exists": true, "folders": {"items": [
		file_desc({"name": "plain.json", "name_without_extension": "plain", "loaded_unlockable": false, "loaded_text": "PlainContent{plain}"}),
		file_desc({"name": "null.json", "name_without_extension": "null", "loaded_null": true}),
	]}})]})
	proof["load_content_debug_finish"] = r7.get("ops").has(["log_debug", "[Alpha] Loaded 'PlainContent{plain}'."]) and r7.get("ops").has(["log_debug", "[Alpha] Loaded 'null'."]) and r7.get("ops").find(["finish_parsing"]) < r7.get("ops").find(["fire_event", "ModContentLoadEvent"]) and r7.get("ops").has(["read_string", "plain.json", "UTF-8"]) and r7.get("ops").has(["parse", "alpha", "plain", "item"])

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsLoadContentAllProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
