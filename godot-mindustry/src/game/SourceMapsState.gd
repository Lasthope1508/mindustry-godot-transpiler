extends RefCounted
class_name SourceMapsState

# Maps.getShuffleMode() (N2588, Maps.java:55-57):
#     public ShuffleMode getShuffleMode(){
#         return shuffleMode;
#     }
# A single pure accessor on the field `private
# ShuffleMode shuffleMode = ShuffleMode.all;`
# (Maps.java:48). ShuffleMode is an inner enum
# of Maps (Maps.java:493-497) with 4 values in
# order: none, all, custom, builtin -- each
# carries a live MapProvider lambda, which is
# NOT ported; only this field accessor is. The
# frame passes the precomputed enum name as a
# String, and the function returns
# "ShuffleMode." + name (the ContentType
# precedent of N2493/N2581/N2582: GD returns
# the simple enum name, not the
# fully-qualified inner-enum name
# "Maps.ShuffleMode.all" -- main-thread
# decision at number assignment). This is the
# FIRST function in this file -- the maps
# cluster opener (draft C8-22 §3); later
# Map/Maps slices append after it in Java
# order.
static func source_maps_get_shuffle_mode_state(shuffle_mode: String) -> Dictionary:
	return {"shuffle_mode": "ShuffleMode." + shuffle_mode}

# Maps.setShuffleMode(ShuffleMode) (Maps.java:59-61, N2699):
# Frame: state Dictionary mutated in place; mode is the
# ShuffleMode enum name. No provider lambda is invoked.
static func source_maps_set_shuffle_mode_state(mode: String, state: Dictionary) -> Dictionary:
	state["shuffle_mode"] = mode
	return {"state": state, "shuffle_mode": state["shuffle_mode"]}

# Maps.setMapProvider(MapProvider) (Maps.java:64-66, N2699):
# Frame: provider descriptor token stored in shuffler by
# identity, never invoked; null clears the provider.
static func source_maps_set_map_provider_state(provider: Variant, state: Dictionary) -> Dictionary:
	state["shuffler"] = provider
	return {"state": state, "shuffler": state["shuffler"]}

# Maps.setNextMapOverride(Map) (Maps.java:69-71, N2699):
# Frame: map descriptor token stored by identity; null
# clears the override.
static func source_maps_set_next_map_override_state(next_map_override: Variant, state: Dictionary) -> Dictionary:
	state["next_map_override"] = next_map_override
	return {"state": state, "next_map_override": state["next_map_override"]}

# Maps.getNextMap(Gamemode, Map) (N2679, Maps.java:74-83):
#     public @Nullable Map getNextMap(Gamemode mode, @Nullable Map previous){
#         if(nextMapOverride != null){
#             Map next = nextMapOverride;
#             nextMapOverride = null;
#             return next;
#         }
#         if(shuffler != null) return shuffler.next(mode, previous);
#         return shuffleMode.next(mode, previous);
#     }
# Frame: the override descriptor (or null), the
# shuffler != null bool, and both provider results
# precomputed -- the shuffle itself is never modeled
# (the N2629 ShuffleMode.next precedent). The
# override-clear side effect is part of the return
# state: next_map_override always reads null after
# the call. Between getShuffleMode (55) and all
# (86) in Java order.
static func source_maps_get_next_map_state(next_map_override: Variant, shuffler_present: bool, shuffler_next: Variant, shuffle_mode_next: Variant) -> Dictionary:
	if next_map_override != null:
		return {"next_map": next_map_override, "next_map_override": null}
	if shuffler_present:
		return {"next_map": shuffler_next, "next_map_override": null}
	return {"next_map": shuffle_mode_next, "next_map_override": null}

# Maps.all() (N2671, Maps.java:86-88):
#     public Seq<Map> all(){
#         return maps;
#     }
# Frame: the precomputed map list -- an Array of entry
# Dictionaries with "custom" (bool) and "mod" (Variant, null
# when unmodded) keys (the N2668 customMaps precedent); the
# live Seq<Map> is never carried into the frame. Java returns
# the live list itself, not a copy -- GD returns the Array
# as-is. Between getShuffleMode (55) and customMaps (91) in
# Java order.
static func source_maps_all_state(maps: Array) -> Dictionary:
	return {"maps": maps}

# Maps.customMaps() (N2668, Maps.java:91-92):
#     public Seq<Map> customMaps(){
#         return maps.select(m -> m.custom);
#     }
# Frame: a pure select over the precomputed map list -- an Array of
# entry Dictionaries with "custom" (bool) and "mod" (Variant, null
# when unmodded) keys (the N2651 byName precedent); the live
# Seq<Map> is never carried into the frame. GD builds a new Array
# and never mutates the input.
# First of the three N2668 Maps selects, in Java order (customMaps 91,
# defaultMaps 96, moddedMaps 101), between getShuffleMode (55) and
# byName (105).
static func source_maps_custom_maps_state(maps: Array) -> Dictionary:
	var out: Array = []
	for entry in maps:
		if entry.get("custom", false):
			out.append(entry)
	return {"maps": out}

# Maps.defaultMaps() (N2668, Maps.java:96-97):
#     public Seq<Map> defaultMaps(){
#         return maps.select(m -> !m.custom && m.mod == null);
#     }
# Frame: a pure select over the precomputed map list -- an Array of
# entry Dictionaries with "custom" (bool) and "mod" (Variant, null
# when unmodded) keys (the N2651 byName precedent); the live
# Seq<Map> is never carried into the frame. GD builds a new Array
# and never mutates the input.
# Second of the three N2668 Maps selects, in Java order (customMaps 91,
# defaultMaps 96, moddedMaps 101), between getShuffleMode (55) and
# byName (105).
static func source_maps_default_maps_state(maps: Array) -> Dictionary:
	var out: Array = []
	for entry in maps:
		if not entry.get("custom", false) and entry.get("mod") == null:
			out.append(entry)
	return {"maps": out}

# Maps.moddedMaps() (N2668, Maps.java:101-102):
#     public Seq<Map> moddedMaps(){
#         return maps.select(m -> m.mod != null);
#     }
# Frame: a pure select over the precomputed map list -- an Array of
# entry Dictionaries with "custom" (bool) and "mod" (Variant, null
# when unmodded) keys (the N2651 byName precedent); the live
# Seq<Map> is never carried into the frame. GD builds a new Array
# and never mutates the input.
# Third and last of the three N2668 Maps selects, in Java order
# (customMaps 91, defaultMaps 96, moddedMaps 101), between
# getShuffleMode (55) and byName (105).
static func source_maps_modded_maps_state(maps: Array) -> Dictionary:
	var out: Array = []
	for entry in maps:
		if entry.get("mod") != null:
			out.append(entry)
	return {"maps": out}

# Maps.byName(String) (N2651, Maps.java:105-107):
#     public Map byName(String name){
#         return maps.find(m -> m.name().equals(name));
#     }
# Frame: the map list is precomputed as an Array of
# entry Dictionaries with a "name" key (the live
# `all()` list is NOT read in GD); GD returns the
# first entry whose name equals the lookup, or null.
# Fifth of the thirteen N2651 bundled methods
# (Maps.java:105), after getShuffleMode (Maps.java:55)
# and before ShuffleMode.valid (Maps.java:513) in
# Java order.
static func source_maps_by_name_state(map_name: String, maps: Array) -> Dictionary:
	for entry in maps:
		if entry.get("name") == map_name:
			return {"map": entry}
	return {"map": null}

# Maps.loadInternalMap(String) (N2784, Maps.java:121-129):
# file descriptor; GD builds the internal path,
# createMap callee result by identity, IOException
# wrapped with cause kept; never added to the list.
# Between byName (105) and reload (181).
static func source_maps_load_internal_map_state(map_name: String, map_extension: String, created_map: Dictionary, create_throws: bool, error: String) -> Dictionary:
	var file: String = "maps/" + map_name + "." + map_extension
	var ops: Array = [["tree_get", file], ["create_map", file, false]]
	if create_throws:
		return {"file": file, "map": null, "ops": ops, "thrown": true, "wrapped": "RuntimeException", "cause": error, "added_to_list": false}
	return {"file": file, "map": created_map, "ops": ops, "thrown": false, "wrapped": "", "cause": "", "added_to_list": false}

# Maps.load() (N2803, Maps.java:132-179): file
# descriptor; default maps load first (IOException
# wrapped, later phases skipped), custom walk keeps
# only the map extension case-insensitively and logs
# per-file failures, workshop maps get the achievement
# op before load plus workshop/steamid marks, mod
# maps get the mod assigned; per-file throws in the
# custom/workshop/mod phases are logged and skipped.
# Between loadInternalMap (121) and reload (181).
static func source_maps_load_all_state(default_names: Array, use_default_folder: bool, map_extension: String, default_throws_at: int, default_error: String, custom_files: Array, workshop_files: Array, mod_files: Array) -> Dictionary:
	var ops: Array = []
	var loaded: Array = []
	for i in range(default_names.size()):
		var file: String = ("maps/default/" if use_default_folder else "maps/") + str(default_names[i]) + "." + map_extension
		ops.append(["load_map", file, false])
		if i == default_throws_at:
			return {"ops": ops, "loaded": loaded, "thrown": true, "wrapped": "RuntimeException", "cause": default_error}
		loaded.append({"file": file, "custom": false, "workshop": false, "mod": null, "steamid": ""})
	for entry in custom_files:
		if str(entry.get("extension")).to_lower() == map_extension.to_lower():
			ops.append(["load_map", entry.get("path"), true])
			if entry.get("load_throws"):
				ops.append(["log_err", "Failed to load custom map file '@'!", entry.get("path")])
				ops.append(["log_err", entry.get("error")])
			else:
				loaded.append({"file": entry.get("path"), "custom": true, "workshop": false, "mod": null, "steamid": ""})
	for entry in workshop_files:
		ops.append(["achievement_complete", "downloadMapWorkshop"])
		ops.append(["load_map", entry.get("path"), false])
		if entry.get("load_throws"):
			ops.append(["log_err", entry.get("error")])
		else:
			loaded.append({"file": entry.get("path"), "custom": false, "workshop": true, "mod": null, "steamid": entry.get("parent_name")})
	for entry in mod_files:
		ops.append(["load_map", entry.get("path"), false])
		if entry.get("load_throws"):
			ops.append(["log_err", entry.get("error")])
		else:
			loaded.append({"file": entry.get("path"), "custom": false, "workshop": false, "mod": entry.get("mod"), "steamid": ""})
	return {"ops": ops, "loaded": loaded, "thrown": false, "wrapped": "", "cause": ""}

# Maps.reload() (N2763, Maps.java:181-190): dispose
# non-null textures in visited order (same descriptor
# twice disposes once), clear the list, then load.
# Inputs are not mutated. Between byName (105) and
# tryCatchMapError (295) in Java order.
static func source_maps_reload_state(maps: Array) -> Dictionary:
	var disposed: Array = []
	var ops: Array = []
	var seen: Array = []
	for entry in maps:
		var already: bool = false
		for prior in seen:
			if is_same(prior, entry):
				already = true
		seen.append(entry)
		if not already and entry.get("texture") != null:
			disposed.append(entry.get("name"))
			ops.append(["texture_dispose", entry.get("name")])
	ops.append(["maps_clear"])
	ops.append(["load"])
	return {"maps": [], "disposed": disposed, "ops": ops}

# Maps.saveMap(ObjectMap) (N2763, Maps.java:192-194):
# delegate descriptor to the 2-arg sibling with
# embedAssets=true verbatim; heavy body not slotted.
static func source_maps_save_map_state(base_tags: Dictionary, saved_map: Variant) -> Dictionary:
	return {"map": saved_map, "embed_assets": true, "ops": [{"op": "save_map", "base_tags": base_tags, "embed_assets": true}]}

# Maps.saveMap(ObjectMap, boolean) (N2803,
# Maps.java:200-268): file descriptor; tags copied,
# missing name throws unwrapped before any op, the
# same-name map is disposed and removed and its file
# reused (otherwise findFile), fog reset and writeMap
# run before the headless-gated preview refresh
# (teams IntSet dedupe, spawn count, preview unload,
# generate, cache write, texture, async png write);
# IOException wraps and the map is not added, while
# the removed other stays removed. Between the
# saveMap delegate (192) and importMap (271).
static func source_maps_save_map_embed_state(base_tags: Dictionary, maps: Array, world_width: int, world_height: int, embed_assets: bool, headless: bool, tiles: Array, preview_file: String, preview_loaded: bool, map_extension: String, find_file_result: String, throws_at: String, error: String) -> Dictionary:
	var tags: Dictionary = base_tags.duplicate()
	var map_names: Array = []
	for entry in maps:
		map_names.append(entry.get("name"))
	if not tags.has("name") or tags.get("name") == null:
		return {"ops": [], "map": null, "map_names": map_names, "thrown": true, "wrapped": "IllegalArgumentException", "cause": "Can't save a map with no name. How did this happen?"}
	var name: String = str(tags.get("name"))
	var ops: Array = []
	var file: String = ""
	var other: Variant = null
	for entry in maps:
		if entry.get("name") == name:
			other = entry
			break
	if other != null:
		if other.get("texture") != null:
			ops.append(["texture_dispose", name])
		ops.append(["maps_remove", name])
		map_names.erase(name)
		file = str(other.get("file"))
	else:
		ops.append(["find_file", name])
		file = find_file_result
	var map: Dictionary = {"name": name, "file": file, "width": world_width, "height": world_height, "tags": tags, "custom": true, "teams": [], "spawns": 0, "texture": null}
	ops.append(["fog_reset"])
	ops.append(["write_map", file, embed_assets])
	if throws_at == "write_map":
		return {"ops": ops, "map": map, "map_names": map_names, "thrown": true, "wrapped": "RuntimeException", "cause": error}
	if not headless:
		var teams: Array = []
		var spawns: int = 0
		for tile in tiles:
			if tile.get("is_core") and not (tile.get("team_id") in teams):
				teams.append(tile.get("team_id"))
			if tile.get("is_spawn"):
				spawns += 1
		map["teams"] = teams
		map["spawns"] = spawns
		if preview_loaded:
			ops.append(["assets_unload", preview_file + "." + map_extension])
		ops.append(["generate_preview"])
		ops.append(["write_cache", name])
		if throws_at == "write_cache":
			return {"ops": ops, "map": map, "map_names": map_names, "thrown": true, "wrapped": "RuntimeException", "cause": error}
		map["texture"] = "texture"
		ops.append(["texture_new", name])
		ops.append(["submit_write_png", preview_file])
	ops.append(["maps_add", name])
	map_names.append(name)
	ops.append(["maps_sort"])
	return {"ops": ops, "map": map, "map_names": map_names, "thrown": false, "wrapped": "", "cause": ""}

# Maps.importMap(Fi) (N2803, Maps.java:271-291):
# file descriptor; findFile dest, copy, loadMap
# custom (IOException propagates unwrapped), then
# createNewPreview with the failure callback removing
# the map and deleting its file (delete throws are
# ignored) before the error wraps in IOException.
# Between saveMap (200) and tryCatchMapError (295).
static func source_maps_import_map_state(file_name: String, file_path: String, find_file_result: String, load_throws: bool, load_error: String, preview_error: Variant, delete_throws: bool) -> Dictionary:
	var ops: Array = [["find_file", file_name], ["copy_to", file_path, find_file_result], ["load_map", find_file_result, true]]
	if load_throws:
		return {"ops": ops, "dest": find_file_result, "thrown": true, "wrapped": "IOException", "cause": load_error}
	ops.append(["create_new_preview", find_file_result])
	if preview_error != null:
		ops.append(["maps_remove", find_file_result])
		ops.append(["file_delete", find_file_result])
		return {"ops": ops, "dest": find_file_result, "thrown": true, "wrapped": "IOException", "cause": preview_error}
	return {"ops": ops, "dest": find_file_result, "thrown": false, "wrapped": "", "cause": ""}

# Maps.tryCatchMapError (N2762, Maps.java:295-309):
# throws flag + message descriptor; classify verbatim
# legacy exact, header substring, else show exception.
static func source_maps_try_catch_map_error_state(run_throws: bool, error_message: Variant) -> Dictionary:
	if not run_throws:
		return {"ops": [{"op": "run"}], "shown_key": "", "shown_kind": ""}
	var ops: Array = [{"op": "run"}, {"op": "log_err"}]
	if error_message == "Outdated legacy map format":
		ops.append({"op": "show_error_message", "key": "@editor.errornot"})
		return {"ops": ops, "shown_key": "@editor.errornot", "shown_kind": "show_error_message"}
	if error_message != null and str(error_message).contains("Incorrect header!"):
		ops.append({"op": "show_error_message", "key": "@editor.errorheader"})
		return {"ops": ops, "shown_key": "@editor.errorheader", "shown_kind": "show_error_message"}
	ops.append({"op": "show_exception", "key": "@editor.errorload"})
	return {"ops": ops, "shown_key": "@editor.errorload", "shown_kind": "show_exception"}


# Maps.removeMap(Map) (N2744, Maps.java:312-320): texture
# disposed and nulled only when present, first identity
# occurrence removed from the list, file delete op last;
# inputs are not mutated. Between byName (105) and
# addDefaultOres (352) in Java order.
static func source_maps_remove_map_state(maps: Array, map: Dictionary) -> Dictionary:
	var ops: Array = []
	var disposed: bool = map.get("texture") != null
	if disposed:
		ops.append(["texture_dispose"])
		ops.append(["texture_null"])
	var remaining: Array = []
	var removed: bool = false
	for entry in maps:
		if not removed and is_same(entry, map):
			removed = true
		else:
			remaining.append(entry)
	ops.append(["maps_remove"])
	ops.append(["file_delete", map.get("file")])
	var map_out: Dictionary = map.duplicate()
	map_out["texture"] = null
	return {"maps": remaining, "removed": removed, "texture_disposed": disposed, "map": map_out, "ops": ops}

# Maps.readFilters(String) (N2831, Maps.java:324-350):
# null/empty builds default scatter filters with
# short-circuit floor/editor/decoration checks then
# addDefaultOres descriptor; non-empty returns the
# JsonIO callee result only (F2 body not ported), on
# throw printStackTrace then recurse readFilters("").
static func source_maps_read_filters_state(str_present: bool, str_value: String, blocks: Array, json_result: Variant, json_throws: bool, default_ores: Array) -> Dictionary:
	if not str_present or str_value.is_empty():
		var filters: Array = []
		var floor_checked: int = 0
		var editor_checked: int = 0
		var decoration_checked: int = 0
		for block in blocks:
			floor_checked += 1
			if block.get("is_floor"):
				editor_checked += 1
				if block.get("in_editor"):
					decoration_checked += 1
					if block.get("decoration_name") != "air":
						filters.append({"type": "scatter", "flooronto": block.get("floor_name"), "block": block.get("decoration_name")})
		for ore in default_ores:
			filters.append(ore)
		return {"filters": filters, "ops": [["add_default_ores"]], "source": "default", "floor_checked": floor_checked, "editor_checked": editor_checked, "decoration_checked": decoration_checked}
	if json_throws:
		var inner: Dictionary = source_maps_read_filters_state(true, "", blocks, null, false, default_ores)
		inner["source"] = "default_after_error"
		inner["ops"] = [["jsonio_read"], ["print_stack_trace"], ["read_filters_empty"]] + inner.get("ops")
		return inner
	return {"filters": json_result, "ops": [["jsonio_read"]], "source": "json", "floor_checked": 0, "editor_checked": 0, "decoration_checked": 0}



# Maps.writeWaves(Seq<SpawnGroup>) (N2873, Maps.java:363-377):
# frame F2. Null groups returns literal [] with no ops;
# else JsonIO op order pinned, group JSON precomputed,
# throw/null group leaves partial ops, no array end.
static func source_maps_write_waves_state(groups_present: bool, groups: Array, throw_at: int, error: String) -> Dictionary:
	if not groups_present:
		return {"waves": "[]", "ops": [], "completed": true, "error": null}
	var ops: Array = [["set_writer"], ["write_array_start"]]
	var parts: Array = []
	for i in groups.size():
		ops.append(["write_object_start", "SpawnGroup", "SpawnGroup"])
		if groups[i] == null:
			return {"waves": null, "ops": ops, "completed": false, "error": "NullPointerException"}
		ops.append(["group_write", i])
		if i == throw_at:
			return {"waves": null, "ops": ops, "completed": false, "error": error}
		parts.append(groups[i])
		ops.append(["write_object_end"])
	ops.append(["write_array_end"])
	return {"waves": "[" + ",".join(parts) + "]", "ops": ops, "completed": true, "error": null}

# Maps.readWaves(String) (N2866, Maps.java:379-381): frame
# F2. Null returns null without equals; exact "[]" returns
# a fresh empty seq without JsonIO; anything else (even
# " []") goes to the JsonIO callee result.
static func source_maps_read_waves_state(str_present: bool, str_value: String, json_result: Variant) -> Dictionary:
	if not str_present:
		return {"waves": null, "equals_checked": false, "json_checked": false}
	if str_value == "[]":
		return {"waves": [], "equals_checked": true, "json_checked": false}
	return {"waves": json_result, "equals_checked": true, "json_checked": true}

# Maps.addDefaultOres(Seq<GenerateFilter>) (N2719,
# Maps.java:352-359): appends one OreFilter per
# block that is an overlay AND oreDefault, in
# content order, after the existing filters.
# Frame: content.blocks() as descriptor
# Dictionaries (name, is_overlay, ore_default,
# ore_threshold, ore_scale); each appended
# OreFilter descriptor carries the OreFilter.java
# field defaults (octaves 2, falloff 0.3, tilt 0,
# target air) with threshold, scl and ore taken
# from the block. Java float fields are narrowed
# to float32. GD duplicates the filter list; the
# inputs are not mutated. Between byName (105)
# and ShuffleMode.valid (513) in Java order.
static func source_maps_add_default_ores_state(blocks: Array, filters: Array) -> Dictionary:
	var out: Array = filters.duplicate()
	for block in blocks:
		if block.get("is_overlay", false) and block.get("ore_default", false):
			out.append({
				"type": "OreFilter",
				"scl": PackedFloat32Array([block.get("ore_scale")])[0],
				"threshold": PackedFloat32Array([block.get("ore_threshold")])[0],
				"octaves": 2.0,
				"falloff": PackedFloat32Array([0.3])[0],
				"tilt": 0.0,
				"ore": block.get("name"),
				"target": "air",
			})
	return {"filters": out}

# Maps.ShuffleMode.valid(Gamemode, Map) (N2651, Maps.java:513-518):
#         private static boolean valid(Gamemode mode, Map map){
#             boolean pvp = !map.custom && Structs.contains(pvpMaps, map.file.nameWithoutExtension());
#             if(mode == Gamemode.survival || mode == Gamemode.attack || mode == Gamemode.sandbox) return !pvp;
#             if(mode == Gamemode.pvp) return map.custom || pvp;
#             return true;
#         }
# Frame: the mode name, the map custom flag, the map
# file name and the pvp map list are all precomputed;
# GD only runs the bool logic. Third of the thirteen
# N2651 bundled methods (Maps.java:513), after byName
# (Maps.java:105) and before ShuffleMode.next
# (Maps.java:521) in Java order. B5's Map.compareTo
# Maps.loadPreviews() (N2803, Maps.java:383-401):
# file descriptor; existing previews queue an assets
# load whose loaded callback assigns the texture,
# then readCache runs and its failure prints the
# stack trace and queues a new preview; missing
# previews only queue. Between addDefaultOres (352)
# and createAllPreviews (403).
static func source_maps_load_previews_state(maps: Array, map_extension: String) -> Dictionary:
	var ops: Array = []
	var queued: Array = []
	var loaded_callbacks: Array = []
	for entry in maps:
		if entry.get("preview_exists"):
			ops.append(["assets_load", str(entry.get("preview_path")) + "." + map_extension, "Texture", "MapPreviewParameter", entry.get("name")])
			loaded_callbacks.append(entry.get("name"))
			ops.append(["read_cache", entry.get("name")])
			if entry.get("read_cache_throws"):
				ops.append(["print_stack_trace", entry.get("name")])
				ops.append(["queue_new_preview", entry.get("name")])
				queued.append(entry.get("name"))
		else:
			ops.append(["queue_new_preview", entry.get("name")])
			queued.append(entry.get("name"))
	return {"ops": ops, "queued": queued, "loaded_callbacks": loaded_callbacks}

# Maps.createAllPreviews() (N2763, Maps.java:403-410):
# app-post descriptor; list unchanged now, queued maps
# in order, clear runs inside the post after the loop,
# error texture path verbatim. Between addDefaultOres
# (352) and queueNewPreview (412) in Java order.
static func source_maps_create_all_previews_state(preview_list: Array) -> Dictionary:
	return {"preview_list": preview_list.duplicate(), "queued": preview_list.duplicate(), "ops": [["app_post", "create_all_previews"]], "clear_after_post": true, "error_texture": "sprites/error.png"}

# Maps.queueNewPreview(Map) (N2744, Maps.java:412-414): the
# preview-list add is deferred via an app post, so the list is
# unchanged now; the queued map and post op are reported.
# Between addDefaultOres (352) and findFile (462) in Java order.
static func source_maps_queue_new_preview_state(preview_list: Array, map: Dictionary) -> Dictionary:
	return {"preview_list": preview_list.duplicate(), "queued": map, "ops": [["app_post", "preview_list_add"]]}

# Maps.createNewPreview(Map, Cons) (N2803,
# Maps.java:416-436): file descriptor; synchronous
# generatePreview and texture assignment, then the
# async submit writes the png and cache with dispose
# in finally (a png failure skips the cache write,
# both print the stack trace); a generate failure
# calls the failed callback and logs verbatim.
# Between queueNewPreview (412) and writeCache (438).
static func source_maps_create_new_preview_state(map_name: String, preview_path: String, generate_throws: bool, error: String, write_png_throws: bool, write_cache_throws: bool) -> Dictionary:
	var ops: Array = [["generate_preview", map_name]]
	if generate_throws:
		ops.append(["failed_get", error])
		ops.append(["log_err", "Failed to generate preview!", error])
		return {"ops": ops, "async_ops": [], "texture_set": false, "failed_called": true, "disposed": false}
	ops.append(["texture_new", map_name])
	ops.append(["submit_preview_write", map_name])
	var async_ops: Array = [["write_png", preview_path]]
	if write_png_throws:
		async_ops.append(["print_stack_trace"])
	else:
		async_ops.append(["write_cache", map_name])
		if write_cache_throws:
			async_ops.append(["print_stack_trace"])
	async_ops.append(["pix_dispose"])
	return {"ops": ops, "async_ops": async_ops, "texture_set": true, "failed_called": false, "disposed": true}

# Maps.writeCache(Map) (N2784, Maps.java:438-448):
# stream descriptor; version byte, spawns int,
# teamsize and team ids as low bytes in iterator
# order; close runs also on throw, error unwrapped.
# Between queueNewPreview (412) and findFile (462).
static func source_maps_write_cache_state(cache_file: String, spawns: int, teams: Array, throws_at: String, error: String) -> Dictionary:
	var ops: Array = []
	var bytes: Array = []
	if throws_at == "open":
		return {"ops": ops, "bytes": bytes, "thrown": true, "error": error, "completed": false, "stream_closed": false}
	ops.append(["open_write", cache_file, false, 8192])
	if throws_at == "write_version":
		ops.append(["close_stream"])
		return {"ops": ops, "bytes": bytes, "thrown": true, "error": error, "completed": false, "stream_closed": true}
	ops.append(["write_byte", 0])
	bytes.append(0)
	if throws_at == "write_spawns":
		ops.append(["close_stream"])
		return {"ops": ops, "bytes": bytes, "thrown": true, "error": error, "completed": false, "stream_closed": true}
	ops.append(["write_int", spawns])
	if throws_at == "write_teamsize":
		ops.append(["close_stream"])
		return {"ops": ops, "bytes": bytes, "thrown": true, "error": error, "completed": false, "stream_closed": true}
	ops.append(["write_byte", teams.size() & 255])
	bytes.append(teams.size() & 255)
	for team in teams:
		if throws_at == "write_team":
			ops.append(["close_stream"])
			return {"ops": ops, "bytes": bytes, "thrown": true, "error": error, "completed": false, "stream_closed": true}
		ops.append(["write_byte", int(team) & 255])
		bytes.append(int(team) & 255)
	ops.append(["close_stream"])
	return {"ops": ops, "bytes": bytes, "thrown": false, "error": "", "completed": true, "stream_closed": true}

# Maps.readCache(Map) (N2784, Maps.java:450-459):
# stream descriptor; version byte discarded, spawns
# assigned, teamsize signed byte (negative reads
# no teams), unsigned team bytes added in order;
# close runs also on throw, error unwrapped.
# Between writeCache (438) and findFile (462).
static func source_maps_read_cache_state(cache_file: String, version_byte: int, spawns: int, teamsize_byte: int, team_bytes: Array, throws_at: String, error: String) -> Dictionary:
	var ops: Array = []
	var teams: Array = []
	var teamsize: int = wrapi(teamsize_byte, -128, 128)
	if throws_at == "open":
		return {"ops": ops, "spawns": -1, "teamsize": teamsize, "teams": teams, "thrown": true, "error": error, "completed": false, "stream_closed": false}
	ops.append(["open_read", cache_file, 8192])
	if throws_at == "read_version":
		ops.append(["close_stream"])
		return {"ops": ops, "spawns": -1, "teamsize": teamsize, "teams": teams, "thrown": true, "error": error, "completed": false, "stream_closed": true}
	ops.append(["read_byte_discard", version_byte & 255])
	if throws_at == "read_spawns":
		ops.append(["close_stream"])
		return {"ops": ops, "spawns": -1, "teamsize": teamsize, "teams": teams, "thrown": true, "error": error, "completed": false, "stream_closed": true}
	ops.append(["read_int", spawns])
	if throws_at == "read_teamsize":
		ops.append(["close_stream"])
		return {"ops": ops, "spawns": spawns, "teamsize": teamsize, "teams": teams, "thrown": true, "error": error, "completed": false, "stream_closed": true}
	ops.append(["read_byte", teamsize])
	for i in range(maxi(teamsize, 0)):
		if throws_at == "read_team":
			ops.append(["close_stream"])
			return {"ops": ops, "spawns": spawns, "teamsize": teamsize, "teams": teams, "thrown": true, "error": error, "completed": false, "stream_closed": true}
		var team: int = (int(team_bytes[i]) & 255) if i < team_bytes.size() else -1
		ops.append(["read_byte_unsigned", team])
		teams.append(team)
	ops.append(["close_stream"])
	return {"ops": ops, "spawns": spawns, "teamsize": teamsize, "teams": teams, "thrown": false, "error": "", "completed": true, "stream_closed": true}

# Maps.findFile(String) (N2744, Maps.java:462-475): sanitize in
# GD with the arc Strings.sanitizeFilename rules (dot names,
# reserved Windows names prefixed, unsafe chars to underscore),
# blank fallback, exists-list index suffix, msav extension.
# Between queueNewPreview (412) and ShuffleMode.valid (513).
static func source_maps_find_file_state(unsanitized_name: String, custom_map_directory: String, existing: Array) -> Dictionary:
	var name: String = unsanitized_name
	if name == ".":
		name = "_"
	elif name == "..":
		name = "__"
	else:
		var base: String = name.split(".")[0].to_upper()
		var reserved: bool = base in ["CON", "AUX", "PRN", "NUL"]
		if not reserved and base.length() == 4 and (base.begins_with("COM") or base.begins_with("LPT")) and base[3].is_valid_int():
			reserved = true
		if reserved:
			name = "_" + name
		var cleaned: String = ""
		for i in name.length():
			var ch: String = name[i]
			cleaned += "_" if ch in ["/", "\"", "<", ">", "|", ":", "*", "?", "\\"] else ch
		name = cleaned
	if name.is_empty():
		name = "blank"
	var index: int = 0
	var file: String = custom_map_directory + "/" + name + ".msav"
	while file in existing:
		index += 1
		file = custom_map_directory + "/" + name + "_" + str(index) + ".msav"
	return {"file": file, "name": name, "index": index}

# Maps.loadMap(Fi, boolean) (N2784, Maps.java:477-487):
# createMap descriptor; null name throws verbatim
# and the list is untouched, otherwise append then
# sort op, map returned by identity. Input list
# is not mutated. Between findFile (462) and
# ShuffleMode.next static (506).
static func source_maps_load_map_state(file: String, custom: bool, created_map: Dictionary, maps: Array) -> Dictionary:
	var ops: Array = [["create_map", file, custom]]
	if created_map.get("name") == null:
		return {"map": null, "maps": maps.duplicate(), "ops": ops, "thrown": true, "error": "Map name cannot be empty! File: " + file}
	var out: Array = maps.duplicate()
	out.append(created_map)
	ops.append(["maps_add"])
	ops.append(["maps_sort"])
	return {"map": created_map, "maps": out, "ops": ops, "thrown": false, "error": ""}

# Maps.ShuffleMode.next(Gamemode, Map, Seq...) (N2784,
# Maps.java:506-511): flatten arrays in order, walk
# the precomputed shuffled order, first entry that
# is not prev (or size one) and valid wins; the
# shuffle itself is never modeled. Between loadMap
# (477) and ShuffleMode.valid (513).
static func source_maps_next_arrays_state(mode: String, prev: Variant, map_arrays: Array, shuffled: Array, pvp_maps: Array) -> Dictionary:
	var flattened: Array = []
	var flat_entries: Array = []
	for arr in map_arrays:
		for entry in arr:
			flat_entries.append(entry)
			flattened.append(entry.get("name"))
	var visited: Array = []
	for entry in shuffled:
		visited.append(entry.get("name"))
		var not_prev: bool = prev == null or not is_same(entry, prev)
		if (not_prev or flat_entries.size() == 1) and source_maps_shuffle_mode_valid_state(mode, entry.get("custom", false), entry.get("file_name", ""), pvp_maps).get("valid"):
			return {"next": entry, "flattened": flattened, "visited": visited, "size": flat_entries.size()}
	return {"next": null, "flattened": flattened, "visited": visited, "size": flat_entries.size()}

# depends on this.
static func source_maps_shuffle_mode_valid_state(mode_name: String, map_custom: bool, map_file_name: String, pvp_maps: Array) -> Dictionary:
	var pvp: bool = not map_custom and pvp_maps.has(map_file_name)
	if mode_name == "survival" or mode_name == "attack" or mode_name == "sandbox":
		return {"valid": not pvp}
	if mode_name == "pvp":
		return {"valid": map_custom or pvp}
	return {"valid": true}

# Maps.ShuffleMode.next(Gamemode, Map) (N2629, Maps.java:521-522):
#         public Map next(Gamemode mode, @Nullable Map previous){
#             return provider.next(mode, previous);
#         }
# A delegate into the MapProvider carried by the
# ShuffleMode enum value. The provider shuffle()
# is RANDOM and reads the live map list (static
# next/3, Maps.java:506), so the frame carries
# the already-chosen map precomputed -- the
# shuffle itself is never modeled. The map is
# represented by name String, id int, or null.
# Sixth of the seven N2629 bundled methods,
# after getShuffleMode in the Maps family.
static func source_maps_shuffle_mode_next_state(chosen_map: Variant) -> Dictionary:
	return {"next": chosen_map}


# MapPreviewLoader.loadAsync(AssetManager, String,
# Fi, TextureParameter) (MapPreviewLoader.java:
# 25-33, N2774): sibling path and param.map
# precomputed; super delegate descriptor, on throw
# Log.err then queueNewPreview; no delete.
static func source_map_preview_loader_load_async_state(manager: Variant, file_name: String, sibling_file: String, parameter: Variant, super_throws: bool, error: Variant, param_map: Variant) -> Dictionary:
	var ops: Array = [["super_load_async", manager, file_name, sibling_file, parameter]]
	var queued: bool = false
	if super_throws:
		ops.append(["log_err", error])
		ops.append(["queue_new_preview", param_map])
		queued = true
	return {"ops": ops, "queued": queued}


# MapPreviewLoader.loadSync(AssetManager, String,
# Fi, TextureParameter) (MapPreviewLoader.java:
# 36-48, N2774): super result precomputed; nested
# catch chain -- super, else Log.err + Texture(file),
# else Log.err + error.png descriptor verbatim.
static func source_map_preview_loader_load_sync_state(manager: Variant, file_name: String, file: Variant, parameter: Variant, super_result: Variant, super_throws: bool, error: Variant, file_result: Variant, file_throws: bool, error2: Variant) -> Dictionary:
	var ops: Array = [["super_load_sync", manager, file_name, file, parameter]]
	if not super_throws:
		return {"texture": super_result, "source": "super", "ops": ops}
	ops.append(["log_err", error])
	ops.append(["new_texture_file", file])
	if not file_throws:
		return {"texture": file_result, "source": "file", "ops": ops}
	ops.append(["log_err", error2])
	ops.append(["new_texture", "sprites/error.png"])
	return {"texture": {"path": "sprites/error.png"}, "source": "error", "ops": ops}


# MapPreviewLoader.getDependencies(String, Fi, TextureParameter) (N2629, MapPreviewLoader.java:51-52):
#     public Seq<AssetDescriptor> getDependencies(String fileName, Fi file, TextureParameter parameter){
#         return Seq.with(new AssetDescriptor<>("contentcreate", Content.class));
#     }
# A constant single descriptor: the map preview
# always depends on the "contentcreate" Content
# asset. The function takes no params (the N2486
# zero-param precedent) -- the file name, Fi and
# TextureParameter do not affect the result.
# Seventh of the seven N2629 bundled methods,
# after ShuffleMode.next.
static func source_map_preview_loader_get_dependencies_state() -> Dictionary:
	return {"dependencies": ["contentcreate:Content"]}

# MapPreviewLoader.setupLoaders() (N2831,
# MapPreviewLoader.java:65-91): reflection field
# names decoded from the byte arrays verbatim;
# handler registration order descriptor, throw
# prints stack trace and registers nothing.
static func source_map_preview_loader_setup_loaders_state(setup_throws: bool) -> Dictionary:
	var field_names: Array = ["mindustry.game.Rules", "fog", "rules", "schematicsAllowed", "staticFog"]
	if setup_throws:
		return {"ops": [["try_setup_loaders"], ["print_stack_trace"]], "registered": false, "preview_loaded": [false, false, false], "check_present": false, "field_names": field_names}
	var ops: Array = [["class_for_name", "mindustry.game.Rules"], ["get_fields", "fog", "rules", "schematicsAllowed", "staticFog"], ["events_on", "WorldLoadEvent"], ["events_on", "ResetEvent"], ["events_run", "Trigger.update", "check"], ["events_run", "Trigger.update", "restore_check"]]
	return {"ops": ops, "registered": true, "preview_loaded": [false, false, false], "check_present": true, "field_names": field_names}


# MapPreviewLoader.checkPreviews() (N2763,
# MapPreviewLoader.java:93-97): run the static check
# descriptor only when present (flag precomputed).
static func source_map_preview_loader_check_previews_state(check_present: bool) -> Dictionary:
	if check_present:
		return {"ran": true, "ops": [["check_run"]]}
	return {"ran": false, "ops": []}

# SectorDamage.apply(float) (N2831,
# SectorDamage.java:18-158): tile/path/chance
# descriptors precomputed; frontier seeding,
# per-spawner health-target removal with break-out,
# full-fraction core kill and phase-two BFS
# propagation mirrored, float32 values.
static func source_sector_damage_apply_state(fraction: float, width: int, height: int, tiles: Array, core_present: bool, core_key: String, paths: Dictionary, chance_results: Dictionary) -> Dictionary:
	var f: float = PackedFloat32Array([fraction])[0]
	var by_key: Dictionary = {}
	for tile in tiles:
		by_key[str(tile.get("x")) + "," + str(tile.get("y"))] = tile
	var frontier: Array = []
	var values: Dictionary = {}
	var final_health: Dictionary = {}
	for tile in tiles:
		var key: String = str(tile.get("x")) + "," + str(tile.get("y"))
		if tile.get("build_present"):
			final_health[key] = PackedFloat32Array([tile.get("build_health")])[0]
		if (tile.get("block_is_core") and tile.get("team") == "wave") or tile.get("overlay_spawn"):
			frontier.append(key)
			values[key] = PackedFloat32Array([f * 24.0])[0]
	var ops: Array = []
	var radius: int = 3
	if core_present and not frontier.is_empty():
		for spawner in frontier.duplicate():
			var path: Array = paths.get(spawner, [])
			var total_health: float = 1.0
			if f < 1.0:
				total_health = 0.0
				for path_key in path:
					var pt: Dictionary = by_key.get(path_key, {})
					var s: float = 0.0
					for dx in range(-radius, radius + 1):
						for dy in range(-radius, radius + 1):
							var wx: int = dx + int(pt.get("x", 0))
							var wy: int = dy + int(pt.get("y", 0))
							if wx >= 0 and wy >= 0 and wx < width and wy < height and dx * dx + dy * dy < radius * radius:
								var other: Dictionary = by_key.get(str(wx) + "," + str(wy), {})
								if not other.is_empty() and not other.get("block_is_core"):
									s += (float(other.get("build_health")) / float(int(other.get("block_size")) * int(other.get("block_size")))) if other.get("team") == "default" and other.get("build_present") else 0.0
					total_health += s
			var target_health: float = PackedFloat32Array([total_health * f])[0]
			var health_count: float = 0.0
			var removal: Array = []
			var broke: bool = false
			for path_key in path:
				if broke or not (health_count < target_health or f >= 1.0):
					break
				var pt2: Dictionary = by_key.get(path_key, {})
				for dx in range(-radius, radius + 1):
					if broke:
						break
					for dy in range(-radius, radius + 1):
						var wx2: int = dx + int(pt2.get("x", 0))
						var wy2: int = dy + int(pt2.get("y", 0))
						if wx2 >= 0 and wy2 >= 0 and wx2 < width and wy2 < height and dx * dx + dy * dy < radius * radius:
							var other2: Dictionary = by_key.get(str(wx2) + "," + str(wy2), {})
							var okey: String = str(wx2) + "," + str(wy2)
							if not other2.is_empty() and other2.get("build_present") and other2.get("team") == "default" and not other2.get("block_is_core") and not removal.has(okey):
								if not other2.get("floor_solid") and not other2.get("floor_liquid") and chance_results.get(okey, false):
									ops.append(["rubble", okey])
								health_count += float(other2.get("build_health"))
								removal.append(okey)
								if health_count >= target_health and f < 0.999:
									broke = true
									break
			for rkey in removal:
				ops.append(["add_plan_remove", rkey])
	if f >= 1.0:
		for tile in tiles:
			if tile.get("block_is_core") and tile.get("team") == "default":
				ops.append(["remove_core", str(tile.get("x")) + "," + str(tile.get("y"))])
	var falloff: float = PackedFloat32Array([f / (maxi(width, height) * sqrt(2.0))])[0]
	var peak: int = 0
	if f > 0.15:
		var queue: Array = frontier.duplicate()
		while not queue.is_empty():
			peak = maxi(peak, queue.size())
			var key2: String = queue.pop_front()
			var tile2: Dictionary = by_key.get(key2, {})
			var curr_damage: float = PackedFloat32Array([float(values.get(key2, 0.0)) - falloff])[0]
			var dirs: Array = [[1, 0], [0, 1], [-1, 0], [0, -1]]
			for d in dirs:
				var cx: int = int(tile2.get("x", 0)) + d[0]
				var cy: int = int(tile2.get("y", 0)) + d[1]
				var ckey: String = str(cx) + "," + str(cy)
				if cx >= 0 and cy >= 0 and cx < width and cy < height and float(values.get(ckey, 0.0)) < curr_damage:
					var other3: Dictionary = by_key.get(ckey, {})
					if other3.is_empty():
						continue
					var result_damage: float = curr_damage
					if other3.get("build_present") and other3.get("team") == "default":
						result_damage = PackedFloat32Array([curr_damage - float(final_health.get(ckey, 0.0))])[0]
						final_health[ckey] = PackedFloat32Array([float(final_health.get(ckey, 0.0)) - curr_damage])[0]
						if other3.get("block_is_core"):
							final_health[ckey] = maxf(float(final_health[ckey]), 1.0)
						if float(final_health[ckey]) < 0.0:
							if not other3.get("floor_solid") and not other3.get("floor_liquid") and chance_results.get(ckey, false):
								ops.append(["rubble", ckey])
							ops.append(["add_plan_remove", ckey])
						else:
							ops.append(["notify_health_changed", ckey])
					elif other3.get("solid") and not other3.get("synthetic"):
						continue
					if result_damage > 0.0 and float(values.get(ckey, 0.0)) < result_damage:
						queue.append(ckey)
						values[ckey] = result_damage
	return {"frontier": frontier, "values": values, "ops": ops, "peak": peak, "final_health": final_health, "falloff": falloff}


# SectorDamage.cost(Tile) (N2645, SectorDamage.java:160-164):
#     static float cost(Tile tile){
#         return 1f +
#             (tile.block().isStatic() && tile.solid() ? 200f : 0f) +
#             (tile.build != null ? tile.build.health / (tile.build.block.size * tile.build.block.size) / 20f : 0f) +
#             (tile.floor().isLiquid ? 10f : 0f);
#     }
# Frame: every tile attribute arrives precomputed (static-and-solid, build
# presence/health/block size, floor-is-liquid); GD only evaluates the
# one-line float sum. Package-private static in Java -- the frame is the
# same pure function. Second of the six N2645 bundled methods, after
# MapPreviewLoader.getDependencies.
static func source_sector_damage_cost_state(static_and_solid: bool, build_present: bool, build_health: float, build_block_size: int, floor_is_liquid: bool) -> Dictionary:
	return {"cost": 1.0 + (200.0 if static_and_solid else 0.0) + ((build_health / (build_block_size * build_block_size) / 20.0) if build_present else 0.0) + (10.0 if floor_is_liquid else 0.0)}


# SectorSubmissions.getSectorThread(Sector) (N2722, SectorSubmissions.java:15-24):
# Frame: sector id, precomputed generateEnemyBase flag and the
# threadMap descriptor keyed by sector id; values are MapSubmission
# descriptors with author, thread_link and map_file_link. The guard,
# the null-submission return and the empty-mapFileLink ternary are
# mirrored; a missing entry or a non-generating sector yields null.
static func source_sector_submissions_get_sector_thread_state(sector_id: int, generate_enemy_base: bool, thread_map: Dictionary) -> Dictionary:
	if generate_enemy_base:
		var sub: Variant = thread_map.get(str(sector_id))
		if sub == null:
			return {"thread": null}
		return {"thread": sub.get("thread_link") if sub.get("map_file_link").is_empty() else sub.get("map_file_link")}
	return {"thread": null}


# SectorSubmissions.registerSectors() (N2831,
# SectorSubmissions.java:26-114): the full
# registration table in Java order (captureWave
# -1 / difficulty 0 defaults), sector 27
# showHidden, shield sectors and the three
# trailing presets as descriptors.
static func source_sector_submissions_register_sectors_state() -> Dictionary:
	var table: Array = [
		[76, "Tyrant-classZzz", "https://discord.com/channels/391020510269669376/1379926833411391580/1479890094486716499", -1, 8.0],
		[47, "tinport", "https://discord.com/channels/391020510269669376/1379926802591645820/1481778410018570274", -1, 0.0],
		[225, "Summi", "https://discord.com/channels/391020510269669376/1379926925719376152/1419026814826709103", -1, 0.0],
		[111, "gausofid", "https://discord.com/channels/391020510269669376/1379926842659569864/1422257393042985114", -1, 0.0],
		[176, "wpx", "https://discord.com/channels/391020510269669376/1379926887203213353/1419025548696621209", -1, 0.0],
		[13, "hoijlhj", "https://discord.com/channels/391020510269669376/1379926785164312810/1402569635299065948", -1, 0.0],
		[259, "tinport", "https://discord.com/channels/391020510269669376/1379928048245280871/1381300770866987049", -1, 0.0],
		[192, "Skeledragon", "https://discord.com/channels/391020510269669376/1379926914122256449/1380767793989029923", -1, 0.0],
		[127, "playfree", "https://discord.com/channels/391020510269669376/1379926869465632829/1380253194428354602", -1, 0.0],
		[207, "cyan", "https://discord.com/channels/391020510269669376/1379926923370827827/1405919087883976837", -1, 0.0],
		[94, "Wine", "https://discord.com/channels/391020510269669376/1379926838079393802/1433736458174468197", -1, 0.0],
		[16, "Namero", "https://discord.com/channels/391020510269669376/1379926788280680579/1409970152283312352", -1, 0.0],
		[116, "Jamespire", "https://discord.com/channels/391020510269669376/1379926845058711734/1483297088426082336", -1, 0.0],
		[69, "Oct", "https://discord.com/channels/391020510269669376/1379926831326822610/1406230980120940556", -1, 0.0],
		[92, "Locla^Glass", "https://discord.com/channels/391020510269669376/1379926835621527615/1484550444369051772", -1, 0.0],
		[197, "Hengryton Luck", "https://discord.com/channels/391020510269669376/1379926916911599676/1423257237341863966", -1, 0.0],
		[67, "Ếch ngồi đáy giếng", "https://discord.com/channels/391020510269669376/1379926828696866898/1389981795386396768", -1, 0.0],
		[180, "Locla^Glass", "https://discord.com/channels/391020510269669376/1379926889648619580/1426523800815538178", -1, 0.0],
		[55, "Amomogus391", "https://discord.com/channels/391020510269669376/1379926823277695189/1478733623829200910", -1, 0.0],
		[19, "Hengryton Luck", "https://discord.com/channels/391020510269669376/1379926792479183019/1424375936169545730", -1, 0.0],
		[200, "Axye", "https://discord.com/channels/391020510269669376/1379926918429806755/1419180347232485448", -1, 0.0],
		[191, "tinport", "https://discord.com/channels/391020510269669376/1379926912004001914/1421139764819660884", -1, 0.0],
		[6, "Locla^Glass", "https://discord.com/channels/391020510269669376/1379926782966497322/1437001083221184535", -1, 9.0],
		[265, "Dem0", "https://discord.com/channels/391020510269669376/1379928052921929891/1450757980206137359", -1, 0.0],
		[161, "Hengryton Luck", "https://discord.com/channels/391020510269669376/1379926882203730024/1416686287204782217", -1, 0.0],
		[24, "Stormrider", "https://discord.com/channels/391020510269669376/1379926797042581716/1419213541512187935", -1, 0.0],
		[263, "Locla^Glass", "https://discord.com/channels/391020510269669376/1379928050010951694/1483982628268019916", -1, 0.0],
		[66, "quad", "https://discord.com/channels/391020510269669376/1379926825941078128/1419165493008535706", -1, 0.0],
		[248, "iqtik123", "https://discord.com/channels/391020510269669376/1379926979129774151/1417864622412922890", -1, 0.0],
		[133, "wpx", "https://discord.com/channels/391020510269669376/1379926871227240770/1419018550932279440", -1, 0.0],
		[185, "quad", "https://discord.com/channels/391020510269669376/1379926892181983283/1419231958336016458", -1, 0.0],
		[254, "wpx", "https://discord.com/channels/391020510269669376/1379928045577703424/1420456601667502193", -1, 0.0],
		[0, "iqtik123", "https://discord.com/channels/391020510269669376/1379926780860698784/1482671494268977341", -1, 0.0],
		[30, "cyan", "https://discord.com/channels/391020510269669376/1379926800854945823/1423932799647481910", -1, 0.0],
		[20, "Namero", "https://discord.com/channels/391020510269669376/1379926794114961634/1406768731471872162", -1, 0.0],
		[162, "Bravo Tizmo", "https://discord.com/channels/391020510269669376/1379926884606808247/1443239231366500415", -1, 0.0],
		[230, "Jamespire", "https://discord.com/channels/391020510269669376/1379926927585841163/1483113630202335447", -1, 0.0],
		[240, "hhhi17", "https://discord.com/channels/391020510269669376/1253758616117186590/1253758616117186590", -1, 8.0],
		[202, "D&X", "https://discord.com/channels/391020510269669376/1253760205091635201/1253760205091635201", 33, 6.0],
		[246, "enwyz", "https://discord.com/channels/391020510269669376/1379926839559979030/1429203869514207255", -1, 0.0],
		[244, "Chocomint", "https://discord.com/channels/391020510269669376/1379926929636851812/1474447354982563840", -1, 0.0],
		[242, "cyan", "https://discord.com/channels/391020510269669376/1379926873152164004/1470268689201889464", -1, 0.0],
		[243, "Jamespire", "https://discord.com/channels/391020510269669376/1379926876457537547/1484013941477609543", -1, 0.0],
		[247, "Locla^Glass", "https://discord.com/channels/391020510269669376/1379926976361533752/1431827990295220266", -1, 0.0],
		[245, "Grushashusha", "https://discord.com/channels/391020510269669376/1379926971286290584/1485245072034365462", -1, 0.0],
		[27, "Stormrider", "https://discord.com/channels/391020510269669376/1379926798833287289/1451252137224044722", -1, 10.0]
	]
	var registrations: Array = []
	for row in table:
		registrations.append({"sector": row[0], "author": row[1], "link": row[2], "capture_wave": row[3], "difficulty": PackedFloat32Array([row[4]])[0]})
	var ops: Array = [["show_hidden", 27], ["shield_sectors_add_all", 27, [246, 244, 242]]]
	var presets: Array = [
		{"name": "fallenVessel", "sector": -1, "require_unlock": false, "capture_wave": 70, "difficulty": 9.0},
		{"name": "geothermalStronghold", "sector": 264, "require_unlock": false, "capture_wave": 0, "difficulty": 10.0},
		{"name": "cruxscape", "sector": 54, "require_unlock": false, "capture_wave": 0, "difficulty": 10.0},
	]
	return {"registrations": registrations, "count": registrations.size(), "ops": ops, "presets": presets}


# SectorSubmissions.registerSerpuloSector(int, String, String)
# (N2722, SectorSubmissions.java:116-118): delegates to the
# five-arg overload below with captureWave -1 and difficulty 0,
# exactly as Java.
static func source_sector_submissions_register_serpulo_sector_state(sector_id: int, author: String, map_file_link: String, planet_name: String, preset_credit: Variant, sector_generate_enemy_base: bool, thread_map: Dictionary) -> Dictionary:
	return source_sector_submissions_register_serpulo_sector_full_state(sector_id, author, map_file_link, -1, 0.0, planet_name, preset_credit, sector_generate_enemy_base, thread_map)


# SectorSubmissions.registerSerpuloSector(int, String, String, int,
# float) (N2722, SectorSubmissions.java:120-141):
# Frame: planet name and the preset credit the SectorPreset
# constructor would have loaded arrive precomputed; GD
# get-or-creates the submission descriptor (an existing thread_link
# survives), builds the preset descriptor and mirrors the credit,
# requireUnlock, difficulty and captureWave branches. Difficulty
# narrows to float32; the field defaults are difficulty 0 and
# captureWave 0. The SectorPreset initialize side effects
# (generator creation, planet preset registration) are not ported.
# The input thread_map is not mutated.
static func source_sector_submissions_register_serpulo_sector_full_state(sector_id: int, author: String, map_file_link: String, capture_wave: int, difficulty: float, planet_name: String, preset_credit: Variant, sector_generate_enemy_base: bool, thread_map: Dictionary) -> Dictionary:
	var next_map: Dictionary = thread_map.duplicate(true)
	var key := str(sector_id)
	var sub: Dictionary = next_map.get(key, {"author": "", "thread_link": "", "map_file_link": ""})
	sub["author"] = author
	sub["map_file_link"] = map_file_link
	next_map[key] = sub
	var preset: Dictionary = {"name": "sector-" + planet_name + "-" + str(sector_id), "file_name": "hidden/" + str(sector_id), "planet": planet_name, "sector": sector_id, "credit": preset_credit, "require_unlock": true, "difficulty": 0.0, "capture_wave": 0}
	if preset.get("credit") == null:
		preset["credit"] = author
	preset["require_unlock"] = false
	if difficulty > 0.0:
		preset["difficulty"] = PackedFloat32Array([difficulty])[0]
	var generate_enemy_base := sector_generate_enemy_base
	if capture_wave > 0:
		preset["capture_wave"] = capture_wave
	else:
		generate_enemy_base = true
	return {"thread_map": next_map, "preset": preset, "generate_enemy_base": generate_enemy_base}


# SectorSubmissions.registerThread(int, String) (N2722,
# SectorSubmissions.java:143-147): puts a fresh MapSubmission
# descriptor over any existing entry, resetting author and
# map_file_link to empty. The static initializer table of
# registerThread calls is not ported. The input thread_map is
# not mutated.
static func source_sector_submissions_register_thread_state(sector_id: int, link: String, thread_map: Dictionary) -> Dictionary:
	var next_map: Dictionary = thread_map.duplicate(true)
	next_map[str(sector_id)] = {"author": "", "thread_link": link, "map_file_link": ""}
	return {"thread_map": next_map}
