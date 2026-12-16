extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var spr: Dictionary = {"file": "sprites/foo.png", "base_name": "foo", "atlas_has": true, "page": "main", "read_throws": false}
	var r0: Dictionary = state.source_mods_pack_sprites_state("mymod", true, false, false, 1.0, [spr])
	proof["pack_sprites_prefix_full_name"] = r0.get("ops").has(["packer_add", "main", "mymod-foo", "sprites/foo.png"]) and r0.get("tasks") == ["sprites/foo.png"]
	var cat: Dictionary = {"file": "sprites/block-mymod-foo.png", "base_name": "block-mymod-foo", "atlas_has": false, "page": "main", "read_throws": false}
	var r1: Dictionary = state.source_mods_pack_sprites_state("mymod", true, false, false, 1.0, [cat])
	proof["pack_sprites_category_prefix_not_doubled"] = r1.get("ops").has(["packer_add", "main", "block-mymod-foo", "sprites/block-mymod-foo.png"])
	var empty: Dictionary = {"file": "sprites/.png", "base_name": "", "atlas_has": false, "page": "main", "read_throws": false}
	var r2: Dictionary = state.source_mods_pack_sprites_state("mymod", false, true, false, 2.0, [empty])
	proof["pack_sprites_empty_base_skipped"] = r2.get("ops").is_empty() and r2.get("tasks").is_empty() and r2.get("atlas_checked").is_empty()
	var over: Dictionary = {"file": "sprites/bar.png", "base_name": "bar", "atlas_has": false, "page": "ui", "read_throws": false}
	var r3: Dictionary = state.source_mods_pack_sprites_state("mymod", false, false, false, 1.0, [over])
	proof["pack_sprites_override_warn_atlas_miss"] = r3.get("warnings") == [["bar", "mymod"]] and r3.get("atlas_checked") == ["bar"] and r3.get("ops").has(["packer_add", "ui", "bar", "sprites/bar.png"])
	proof["pack_sprites_prefix_skips_atlas_check"] = r0.get("atlas_checked").is_empty() and r1.get("atlas_checked").is_empty() and r0.get("warnings").is_empty()
	var r5: Dictionary = state.source_mods_pack_sprites_state("mymod", true, true, false, 0.5, [spr])
	var r5b: Dictionary = state.source_mods_pack_sprites_state("mymod", true, true, true, 0.5, [spr])
	proof["pack_sprites_bleed_and_resize"] = r5.get("bleed") == true and r5.get("ops").has(["bleed", "sprites/foo.png", 2]) and r5.get("texture_resize") == {"mymod-foo": 0.5} and r5b.get("bleed") == false and not r5b.get("ops").has(["bleed", "sprites/foo.png", 2]) and r0.get("texture_resize").is_empty()
	var bad: Dictionary = {"file": "sprites/bad.png", "base_name": "bad", "atlas_has": true, "page": "main", "read_throws": true, "cause": "IOException"}
	var r6: Dictionary = state.source_mods_pack_sprites_state("mymod", true, true, false, 1.0, [bad])
	proof["pack_sprites_read_throw_wrapped"] = r6.get("ops").has(["task_error", "Failed to load image sprites/bad.png for mod mymod", "IOException"]) and not r6.get("ops").has(["bleed", "sprites/bad.png", 2])
	var dot: Dictionary = {"file": "sprites/baz.qux.png", "base_name": "baz.qux", "atlas_has": false, "page": "main", "read_throws": false}
	var r7: Dictionary = state.source_mods_pack_sprites_state("mymod", false, false, false, 1.0, [dot])
	proof["pack_sprites_region_dot_split"] = r7.get("atlas_checked") == ["baz"] and r7.get("warnings") == [["baz", "mymod"]] and r7.get("ops").has(["packer_add", "main", "baz.qux", "sprites/baz.qux.png"])
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsPackSpritesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
