extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func content_desc(overrides: Dictionary) -> Dictionary:
	var c: Dictionary = {"name": "alpha", "is_unlockable": true, "has_asset": true, "hash": "h1", "create_icons_ops": []}
	for key in overrides:
		c[key] = overrides[key]
	return c


func _ready() -> void:
	var proof: Dictionary = {}

	var r0: Dictionary = state.source_data_manager_regenerate_content_sprites_state(false, [], [{"name": "x", "path": "sprites/x.png"}], false)
	var r0b: Dictionary = state.source_data_manager_regenerate_content_sprites_state(true, [], [], false)
	proof["regen_empty_force"] = r0.get("early_return") == true and not r0.get("ops").has(["reload_images"]) and r0b.get("ops").has(["reload_images"]) and r0.get("images").size() == 1

	var added: Array = [content_desc({}), content_desc({"name": "beta", "hash": "h2"}), content_desc({"name": "gamma", "is_unlockable": false}), content_desc({"name": "delta", "has_asset": false})]
	var images: Array = [{"name": "alpha", "path": "generated/h1/alpha.png"}, {"name": "stale", "path": "generated/h9/stale.png"}, {"name": "plain", "path": "sprites/plain.png"}]
	var r1: Dictionary = state.source_data_manager_regenerate_content_sprites_state(false, added, images, false)
	proof["regen_filter_hash_remove"] = r1.get("content_to_pack") == ["beta"] and r1.get("ops").has(["remove_image", "generated/h9/stale.png"]) and r1.get("ops").has(["skip_content", "alpha"]) and r1.get("images").size() == 2 and r1.get("packed") == 0 and not r1.get("ops").has(["reload_images"])

	var r2: Dictionary = state.source_data_manager_regenerate_content_sprites_state(false, [content_desc({"create_icons_ops": [["add", "main", "dp-alpha", 64], ["add", "main", "beta-icon", 32]]})], [], false)
	proof["regen_saver_add"] = r2.get("packed") == 2 and r2.get("ops").has(["pack_image", "main", "alpha", "generated/h1/alpha.png"]) and r2.get("ops").has(["pack_image", "main", "beta-icon", "generated/h1/beta-icon.png"]) and r2.get("images").size() == 2 and r2.get("ops").has(["reload_images"])

	var r3: Dictionary = state.source_data_manager_regenerate_content_sprites_state(false, [content_desc({"create_icons_ops": [["add", "main", "huge", 2001], ["add", "main", "edge", 2000], ["add", "main", "broken", 10, {"type": "java.io.IOException", "message": "png fail"}]]})], [], false)
	proof["regen_saver_add_errors"] = r3.get("packed") == 1 and r3.get("ops").has(["log_err", "Failed to pack image huge", {"type": "java.lang.IllegalArgumentException", "message": "Max image size exceeded"}]) and r3.get("ops").has(["pack_image", "main", "edge", "generated/h1/edge.png"]) and r3.get("ops").has(["log_err", "Failed to pack image broken", {"type": "java.io.IOException", "message": "png fail"}])

	var imgs4: Array = [{"name": "plain", "path": "sprites/plain.png"}, {"name": "bad", "path": "sprites/bad.png", "pixmap_throws": {"type": "java.lang.RuntimeException", "message": "no pixmap"}}]
	var ops4: Array = [["has", "dp-plain"], ["has", "plain"], ["has_type", "main", "dp-plain"], ["get", "dp-plain"], ["get", "dp-plain"], ["get_region", "dp-missing"], ["get", "dp-bad"], ["get", "dp-bad"]]
	var r4: Dictionary = state.source_data_manager_regenerate_content_sprites_state(false, [content_desc({"create_icons_ops": ops4})], imgs4, false)
	proof["regen_saver_has_get"] = r4.get("ops").has(["saver_has", "dp-plain", true]) and r4.get("ops").has(["saver_has", "plain", false]) and r4.get("ops").has(["saver_get", "dp-plain", "pixmap:dp-plain"]) and r4.get("ops").has(["saver_get", "dp-missing", "error"]) and r4.get("ops").has(["log_err", "Failed loading image: sprites/bad.png", {"type": "java.lang.RuntimeException", "message": "no pixmap"}]) and r4.get("ops").has(["saver_get", "dp-bad", "error"])

	var ops5: Array = [["get", "dp-plain"], ["throw", {"type": "java.lang.RuntimeException", "message": "icons boom"}], ["add", "main", "never", 10]]
	var r5: Dictionary = state.source_data_manager_regenerate_content_sprites_state(false, [content_desc({"create_icons_ops": ops5})], [{"name": "plain", "path": "sprites/plain.png"}], false)
	proof["regen_create_icons_throw_dispose"] = r5.get("packed") == 0 and r5.get("ops").has(["log_err", {"type": "java.lang.RuntimeException", "message": "icons boom"}]) and not r5.get("ops").has(["pack_image", "main", "never", "generated/h1/never.png"]) and r5.get("ops").find(["dispose_pixmap", "dp-plain", "pixmap:dp-plain"]) < r5.get("ops").find(["dispose_error"])

	var c6a: Dictionary = content_desc({"create_icons_ops": [["add", "main", "alpha", 10]]})
	var c6b: Dictionary = content_desc({"name": "beta", "hash": "h2", "load_icon_throws": {"type": "java.lang.RuntimeException", "message": "icon fail"}})
	var c6c: Dictionary = content_desc({"name": "gamma", "hash": "h3", "load_throws": {"type": "java.lang.RuntimeException", "message": "load fail"}})
	var r6: Dictionary = state.source_data_manager_regenerate_content_sprites_state(false, [c6a, c6b, c6c], [], false)
	proof["regen_reload_load_icons"] = r6.get("ops").find(["reload_images"]) < r6.get("ops").find(["load_icon", "alpha"]) and r6.get("ops").has(["load", "alpha"]) and r6.get("ops").has(["log_err", "Failed to load icons for beta", {"type": "java.lang.RuntimeException", "message": "icon fail"}]) and not r6.get("ops").has(["load", "beta"]) and r6.get("ops").has(["load_icon", "gamma"]) and r6.get("ops").has(["log_err", "Failed to load icons for gamma", {"type": "java.lang.RuntimeException", "message": "load fail"}])

	var r7: Dictionary = state.source_data_manager_regenerate_content_sprites_state(true, [content_desc({})], [], true)
	var r7b: Dictionary = state.source_data_manager_regenerate_content_sprites_state(false, [content_desc({})], [], false)
	proof["regen_headless_no_load"] = r7.get("ops").has(["reload_images"]) and not r7.get("ops").has(["load_icon", "alpha"]) and not r7b.get("ops").has(["reload_images"]) and not r7b.get("ops").has(["load_icon", "alpha"]) and r7.get("ops").has(["dispose_error"])

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataManagerRegenerateContentSpritesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
