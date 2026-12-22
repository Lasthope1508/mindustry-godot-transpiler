extends RefCounted
class_name SourceSchematicState


# Schematic/Schematics family (N2639, batch C8-32
# SLOT-A21 -- Tier A). Four accessors of
# mindustry.game.Schematic (Schematic.java) and
# seven accessors of mindustry.game.Schematics
# (Schematics.java): name (63), description (67),
# steamTag (103), compareTo (122), all (159),
# hasPreview (196), getLoadouts (293), getLoadouts (297),
# getDefaultLoadout (301), isDefaultLoadout (305),
# getMaxLaunchSize (329).
# All inputs are precomputed frame values -- no live
# game object is read. Function order follows
# the Java order within each family.
# (N2646, batch C8-34 SLOT-B13 -- Tier B, adds
# powerConsumption (37) and hasCore (53) ahead of
# name (63), in Java order.)
# (N2658, batch C8-36 SLOT-B7 -- Tier B, adds
# requirements (41) and findCore (57) between
# powerConsumption and name, plus Schematics
# mapConfig (672) at the end, in Java order.)
# (N2659, batch C8-36 SLOT-B8 -- Tier B, adds
# Schematics toPlans (282) and toPlans (287)
# between hasPreview and getLoadouts, in Java
# order.)


# Schematic.powerProduction() (Schematic.java:33-35, N2865):
# Frame: precomputed per-tile displayed power production
# (0.0 where the block is not a PowerGenerator); GD sums.
# Twin-register owner N922 (decl/body evidence), not re-claimed.
static func source_schematic_power_production_state(productions: Array) -> Dictionary:
	var total := 0.0
	for production in productions:
		total += float(production)
	return {"power_production": total}


# Schematic.powerConsumption() (Schematic.java:37-39):
#     public float powerConsumption(){
#         return tiles.sumf(s -> s.block.consPower != null ? s.block.consPower.usage : 0f);
# Frame: The frame hands the precomputed per-tile consPower usage (0.0 where consPower is null); GD sums the array.
static func source_schematic_power_consumption_state(usages: Array) -> Dictionary:
	var total := 0.0
	for usage in usages:
		total += float(usage)
	return {"power_consumption": total}


# Schematic.requirements() (Schematic.java:41-51):
#     public ItemSeq requirements(){
#         ItemSeq requirements = new ItemSeq();
#
#         tiles.each(t -> {
#             for(ItemStack stack : t.block.requirements){
#                 requirements.add(stack.item, stack.amount);
#             }
#         });
#
#         return requirements;
#     }
# Frame: The frame hands the precomputed per-tile requirements (each tile
# an array of {"item", "amount"} dicts); GD accumulates the same amounts
# into one item->amount dictionary.
static func source_schematic_requirements_state(tile_requirements: Array) -> Dictionary:
	var accumulated := {}
	for tile in tile_requirements:
		for stack in tile:
			var item: String = stack.get("item")
			var amount: int = int(stack.get("amount"))
			accumulated[item] = int(accumulated.get(item, 0)) + amount
	return {"requirements": accumulated}


# Schematic.hasCore() (Schematic.java:53-55):
#     public boolean hasCore(){
#         return tiles.contains(s -> s.block instanceof CoreBlock);
# Frame: The frame hands the precomputed per-tile is-CoreBlock flags; GD checks whether any tile is a core.
static func source_schematic_has_core_state(is_core: Array) -> Dictionary:
	return {"has_core": is_core.has(true)}


# Schematic.findCore() (Schematic.java:57-61):
#     public CoreBlock findCore(){
#         Stile tile = tiles.find(s -> s.block instanceof CoreBlock);
#         if(tile == null) throw new IllegalArgumentException("Schematic is missing a core!");
#         return (CoreBlock)tile.block;
#     }
# Frame: The frame hands the precomputed per-tile is-CoreBlock flags plus
# the block names. The Java throw becomes an error envelope (the N2654
# precedent), never a GD throw.
static func source_schematic_find_core_state(is_core: Array, block_names: Array) -> Dictionary:
	for i in is_core.size():
		if is_core[i]:
			return {"core": block_names[i], "error": null}
	return {"core": null, "error": "Schematic is missing a core!"}


# Schematic.name() (Schematic.java:63-65):
#     public String name(){
#         return tags.get("name", "unknown");
# Frame: The frame hands the precomputed tags dictionary; GD Dictionary.get supplies the default.
static func source_schematic_name_state(tags: Dictionary) -> Dictionary:
	return {"name": tags.get("name", "unknown")}


# Schematic.description() (Schematic.java:67-69):
#     public String description(){
#         return tags.get("description", "");
# Frame: The frame hands the precomputed tags dictionary; GD Dictionary.get supplies the default.
static func source_schematic_description_state(tags: Dictionary) -> Dictionary:
	return {"description": tags.get("description", "")}


# Schematic.save() (Schematic.java:71-73, N2737):
# Frame: the schematic descriptor (Java this) by
# identity to the saveChanges delegate descriptor.
# After description (67), before steamTag (103).
static func source_schematic_save_state(schematic: Variant) -> Dictionary:
	return {"delegate": "save_changes", "schematic": schematic}


# Schematic.getSteamID() (Schematic.java:76-78, N2865):
# tags.get("steamid"), null when absent. Twin owner N2590.
static func source_schematic_get_steam_id_state(tags: Dictionary) -> Dictionary:
	return {"steam_id": tags.get("steamid")}


# Schematic.addSteamID(String) (Schematic.java:81-84, N2865):
# tags.put("steamid", id) then save() (saveChanges delegate).
# Twin owner N2730. Tags duplicated, original unchanged.
static func source_schematic_add_steam_id_state(tags: Dictionary, steam_id: Variant, schematic: Variant) -> Dictionary:
	var new_tags: Dictionary = tags.duplicate()
	var overwritten: bool = tags.has("steamid")
	new_tags["steamid"] = steam_id
	return {"tags": new_tags, "overwritten": overwritten, "ops": [["put", "steamid", steam_id], ["save_changes", schematic]]}


# Schematic.removeSteamID() (Schematic.java:87-90, N2865):
# tags.remove("steamid") then save() even when absent.
# Twin owner N2730.
static func source_schematic_remove_steam_id_state(tags: Dictionary, schematic: Variant) -> Dictionary:
	var new_tags: Dictionary = tags.duplicate()
	var removed: bool = tags.has("steamid")
	new_tags.erase("steamid")
	return {"tags": new_tags, "removed": removed, "ops": [["remove", "steamid"], ["save_changes", schematic]]}


# Schematic.steamTitle() (Schematic.java:93-95, N2865):
# delegate name() callee result verbatim. Twin owner N2590.
static func source_schematic_steam_title_state(name_value: Variant) -> Dictionary:
	return {"steam_title": name_value, "ops": [["name"]]}


# Schematic.steamDescription() (Schematic.java:98-100, N2865):
# delegate description() callee result verbatim. Twin owner N2590.
static func source_schematic_steam_description_state(description_value: Variant) -> Dictionary:
	return {"steam_description": description_value, "ops": [["description"]]}


# Schematic.steamTag() (Schematic.java:103-105):
#     public String steamTag(){
#         return "schematic";
# Frame: A constant: no live lookup, GD returns the literal.
static func source_schematic_steam_tag_state() -> Dictionary:
	return {"steam_tag": "schematic"}


# Schematic.createSteamFolder(String) (N2757, Schematic.java:108-112):
# Frame: path built in GD from the precomputed tmp
# directory and schematic extension; one copy_to
# descriptor op, file by identity. Returns the
# directory file path itself. After steamTag
# (Java 103), before createSteamPreview (115).
static func source_schematic_create_steam_folder_state(tmp_directory: String, id: String, file: Variant, schematic_extension: String) -> Dictionary:
	var directory: String = tmp_directory + "/schematic_" + id + "/schematic." + schematic_extension
	return {"directory": directory, "ops": [{"op": "copy_to", "source": file, "destination": directory}]}

# Schematic.createSteamPreview(String) (N2757, Schematic.java:115-119):
# Frame: preview path built in GD; one
# save_preview descriptor op, schematic by
# identity. Before compareTo (Java 122).
static func source_schematic_create_steam_preview_state(tmp_directory: String, id: String, schematic: Variant) -> Dictionary:
	var preview: String = tmp_directory + "/schematic_preview_" + id + ".png"
	return {"preview": preview, "ops": [{"op": "save_preview", "schematic": schematic, "preview": preview}]}

# Schematic.compareTo(Schematic) (Schematic.java:122-124):
#     public int compareTo(Schematic schematic){
#         return name().compareTo(schematic.name());
# Frame: The frame hands the precomputed String.compareTo result; GD echoes the int, it never calls String.compare_to (sign only).
static func source_schematic_compare_to_state(comparison: int) -> Dictionary:
	return {"compare": comparison}


# Schematic.Stile.set(Stile) (Schematic.java:145-152):
#         public Stile set(Stile other){
#             block = other.block;
#             x = other.x;
#             y = other.y;
#             config = other.config;
#             rotation = other.rotation;
#             return this;
# Frame: Target and source Stile descriptors; GD copies the
# target and overwrites the five fields, inputs not mutated.
static func source_schematic_stile_set_state(stile: Dictionary, other: Dictionary) -> Dictionary:
	var result := stile.duplicate()
	result["block"] = other.get("block")
	result["x"] = other.get("x")
	result["y"] = other.get("y")
	result["config"] = other.get("config")
	result["rotation"] = other.get("rotation")
	return {"stile": result}


# Schematic.Stile.copy() (Schematic.java:154-156):
#         public Stile copy(){
#             return new Stile(block, x, y, config, rotation);
# Frame: The copy constructor fields are precomputed; GD returns them as a
# stile dictionary (the copy-constructor-to-dict frame).
static func source_schematic_stile_copy_state(block: String, x: int, y: int, config: Variant, rotation: int) -> Dictionary:
	return {"stile": {"block": block, "x": x, "y": y, "config": config, "rotation": rotation}}


# Schematics.loadSync() (Schematics.java:75-77,
# N2774): single load() delegate descriptor.
static func source_schematics_load_sync_state() -> Dictionary:
	return {"ops": [["load"]]}


# Schematics.load() (Schematics.java:80-106, N2811):
# entity/file descriptor frame confirmed by main thread
# 2026-12-16. Clear, loadouts, directory walk filtered
# by extension, workshop files unfiltered, mod files
# with mod assigned only on a non-null load, then sort
# by schematic name and post the shadow buffer unless
# headless or already present.
static func source_schematics_load_state(loadout_names: Array, directory_files: Array, workshop_files: Array, mod_files: Array, shadow_buffer_present: bool, headless: bool, max_schematic_size: int, padding: int) -> Dictionary:
	var ops: Array = [["clear"], ["load_loadouts"]]
	var all: Array = []
	for entry in directory_files:
		if entry.get("ext_equals", false):
			ops.append(["load_file", entry.get("file", "")])
			if entry.get("schematic") != null:
				all.append(entry.get("schematic"))
	for entry in workshop_files:
		ops.append(["load_file", entry.get("file", "")])
		if entry.get("schematic") != null:
			all.append(entry.get("schematic"))
	for entry in mod_files:
		ops.append(["load_file", entry.get("file", "")])
		if entry.get("schematic") != null:
			var schem: Dictionary = entry.get("schematic").duplicate()
			schem["mod"] = entry.get("mod", "")
			all.append(schem)
			ops.append(["set_mod", schem.get("name", ""), entry.get("mod", "")])
	ops.append(["sort"])
	var sorted: Array = []
	for schem in all:
		var inserted := false
		for i in range(sorted.size()):
			if String(schem.get("tags", {}).get("name", "unknown")) < String(sorted[i].get("tags", {}).get("name", "unknown")):
				sorted.insert(i, schem)
				inserted = true
				break
		if not inserted:
			sorted.append(schem)
	if not shadow_buffer_present and not headless:
		ops.append(["post_shadow_buffer", max_schematic_size + padding + 8])
	return {"all": sorted, "ops": ops}


# Schematics.loadLoadouts() (Schematics.java:108-110):
#     private void loadLoadouts(){
#         Seq.with(Loadouts.basicShard, Loadouts.basicFoundation, Loadouts.basicNucleus, Loadouts.basicBastion).each(s -> checkLoadout(s, false));
# Frame: The four built-in descriptors in Java order plus the
# caches keyed by core-block name; each default runs through
# the same-slice checkLoadout with customSchem false.
static func source_schematics_load_loadouts_state(defaults: Array, loadouts: Dictionary, default_loadouts: Dictionary, pad: int) -> Dictionary:
	var current_loadouts := loadouts
	var current_defaults := default_loadouts
	for schem in defaults:
		var checked := source_schematics_check_loadout_state(current_loadouts, current_defaults, schem, false, pad)
		current_loadouts = checked.get("loadouts")
		current_defaults = checked.get("default_loadouts")
	return {"loadouts": current_loadouts, "default_loadouts": current_defaults}


# Schematics.overwrite(Schematic,Schematic)
# (Schematics.java:112-136, N2811): entity/file
# descriptor frame confirmed by main thread 2026-12-16.
# Preview disposed only when present; target tiles and
# size take the new schematic's, while labels, tags
# (putAll, target wins) and file flow back into the new
# schematic; loadout lists drop the first target entry;
# write errors log the exact formatted message.
static func source_schematics_overwrite_state(target: Dictionary, new_schematic: Dictionary, has_preview: bool, loadouts: Dictionary, write_throws: bool, error: String) -> Dictionary:
	var ops: Array = []
	var target_out: Dictionary = target.duplicate()
	var new_out: Dictionary = new_schematic.duplicate()
	if has_preview:
		ops.append(["dispose_preview", target.get("name", "")])
		ops.append(["remove_preview", target.get("name", "")])
	target_out["tiles"] = new_schematic.get("tiles", []).duplicate()
	target_out["width"] = new_schematic.get("width", 0)
	target_out["height"] = new_schematic.get("height", 0)
	new_out["labels"] = target.get("labels", []).duplicate()
	var tags: Dictionary = new_schematic.get("tags", {}).duplicate()
	for key in target.get("tags", {}):
		tags[key] = target.get("tags", {})[key]
	new_out["tags"] = tags
	new_out["file"] = target.get("file", "")
	var loadouts_out: Dictionary = {}
	for block in loadouts:
		var list: Array = loadouts[block].duplicate()
		var idx := list.find(target.get("name", ""))
		if idx >= 0:
			list.remove_at(idx)
		loadouts_out[block] = list
	ops.append(["check_loadout", target.get("name", ""), true])
	var new_name := String(tags.get("name", "unknown"))
	ops.append(["write", new_name, target.get("file", "")])
	if write_throws:
		ops.append(["log_err", "Failed to overwrite schematic '" + new_name + "' (" + String(target.get("file", "")) + ")"])
		ops.append(["log_err", error])
		ops.append(["show_exception", error])
	return {"target": target_out, "new_schematic": new_out, "loadouts": loadouts_out, "ops": ops, "preview_removed": has_preview}


# Schematics.loadFile(Fi) (N2794,
# Schematics.java:138-157): extension
# gate, read descriptor, all.add then
# checkLoadout(s, true), steamid tag
# only for external (workshop) parents,
# Throwable catch logs and returns null.
# Inputs not mutated. After loadLoadouts
# (108), before all (159) in Java order.
static func source_schematics_load_file_state(file: Dictionary, all: Array, schematic_extension: String, schematic_directory: String) -> Dictionary:
	var all_out: Array = all.duplicate()
	if file.get("extension", "") != schematic_extension:
		return {"schematic": null, "all": all_out, "ops": []}
	var ops: Array = [["read", file.get("name", "")]]
	if file.get("read_throws", false):
		ops.append(["log_err", "Failed to read schematic from file '@'", file.get("name", "")])
		ops.append(["log_err", file.get("error")])
		return {"schematic": null, "all": all_out, "ops": ops}
	var schem_in: Dictionary = file.get("schematic", {})
	var schem: Dictionary = schem_in.duplicate()
	var tags: Dictionary = schem_in.get("tags", {}).duplicate()
	schem["tags"] = tags
	all_out.append(schem)
	ops.append(["all_add", schem.get("name", "")])
	ops.append(["check_loadout", schem.get("name", ""), true])
	if schem.get("file_parent", "") != schematic_directory:
		tags["steamid"] = schem.get("file_parent_name", "")
		ops.append(["tags_put", "steamid", schem.get("file_parent_name", "")])
	return {"schematic": schem, "all": all_out, "ops": ops}


# Schematics.all() (Schematics.java:159-161):
#     public Seq<Schematic> all(){
#         return all;
# Frame: The frame hands the precomputed schematic list; GD echoes it.
static func source_schematics_all_state(schematics: Array) -> Dictionary:
	return {"all": schematics}


# Stable name sort shared by saveChanges/add/remove (N2742):
# Schematic.compareTo compares name(); arc Seq.sort is stable,
# so the original index breaks ties explicitly. Returns a copy;
# element identity is preserved.
static func _schematics_sorted(all: Array) -> Array:
	var decorated: Array = []
	for i in all.size():
		decorated.append({"index": i, "schem": all[i]})
	decorated.sort_custom(func(a, b): return a["schem"].get("name", "") < b["schem"].get("name", "") if a["schem"].get("name", "") != b["schem"].get("name", "") else a["index"] < b["index"])
	var sorted: Array = []
	for entry in decorated:
		sorted.append(entry["schem"])
	return sorted


# Schematics.saveChanges(Schematic) (N2742,
# Schematics.java:163-172): write only when a file exists, the
# exception leg shows the exception, and the list re-sorts
# either way.
static func source_schematics_save_changes_state(all: Array, schematic: Dictionary, write_throws: bool) -> Dictionary:
	var ops: Array = []
	if schematic.get("file") != null:
		ops.append(["write", schematic.get("file")])
		if write_throws:
			ops.append(["show_exception"])
	return {"all": _schematics_sorted(all), "ops": ops, "sorted": true}


# Schematics.savePreview (N2762, Schematics.java:174-181):
# buffer descriptor + file path; ops in Java order,
# write throw truncates before buffer end (no finally).
static func source_schematics_save_preview_state(schematic: Dictionary, buffer_width: int, buffer_height: int, file: String, write_throws: bool) -> Dictionary:
	var ops: Array = [
		{"op": "get_buffer", "schematic": schematic},
		{"op": "draw_flush"},
		{"op": "buffer_begin"},
		{"op": "get_frame_buffer_pixmap", "x": 0, "y": 0, "width": buffer_width, "height": buffer_height},
		{"op": "write_png", "file": file},
	]
	if write_throws:
		return {"ops": ops, "throws": true, "file": file}
	ops.append({"op": "buffer_end"})
	return {"ops": ops, "throws": false, "file": file}


# Schematics.getPreview (N2762, Schematics.java:183-194):
# errored guard returns error texture; throw logs the
# verbatim message, marks errored, returns error texture.
static func source_schematics_get_preview_state(schematic: Dictionary, errored: Array, errored_contains: bool, buffer_texture: Variant, get_buffer_throws: bool, schematic_name: String, schematic_file: Variant, error_texture: Variant) -> Dictionary:
	if errored_contains:
		return {"texture": error_texture, "ops": [], "errored": errored}
	if get_buffer_throws:
		var file_text: String = "null" if schematic_file == null else str(schematic_file)
		var ops: Array = [
			{"op": "log_err", "message": "Failed to get preview for schematic '" + schematic_name + "' (" + file_text + ")"},
			{"op": "log_err_throwable"},
			{"op": "errored_add", "schematic": schematic},
		]
		errored.append(schematic)
		return {"texture": error_texture, "ops": ops, "errored": errored}
	return {"texture": buffer_texture, "ops": [], "errored": errored}


# Schematics.hasPreview(Schematic) (Schematics.java:196-198):
#     public boolean hasPreview(Schematic schematic){
#         return previews.containsKey(schematic);
# Frame: The frame hands the precomputed containsKey result; GD echoes the bool.
static func source_schematics_has_preview_state(has_preview: bool) -> Dictionary:
	return {"has_preview": has_preview}


# Schematics.getBuffer(Schematic) (Schematics.java:200-279, N2828):
# presentation-descriptor frame; previews is a key->buffer Dictionary,
# ordered_keys the orderedKeys copy, schematic a {width, height, tiles}
# descriptor, new_buffer the freshly allocated FrameBuffer descriptor.
# Mobile clear runs only when mobile and strictly over 2s since the last
# clear and strictly over the mobile cap; it disposes the oldest excess
# previews and stamps last_clear_time only inside that branch. A cached
# preview returns as-is with no draw ops; a miss records the full shadow
# then plan draw sequence, stores the new buffer and returns it.
static func source_schematics_get_buffer_state(mobile: bool, time_since_clear: int, previews: Dictionary, ordered_keys: Array, max_previews_mobile: int, schematic_key: String, schematic: Dictionary, padding: int, resolution: int, tilesize: int, shadow_width: int, shadow_height: int, new_buffer: Variant, now_millis: int, last_clear_time: int) -> Dictionary:
	var ops: Array = []
	var out_previews: Dictionary = previews.duplicate()
	var out_last_clear: int = last_clear_time
	var cleared: int = 0
	if mobile and time_since_clear > 1000 * 2 and out_previews.size() > max_previews_mobile:
		cleared = out_previews.size() - max_previews_mobile
		for i in cleared:
			var key: Variant = ordered_keys[i]
			ops.append(["dispose", key])
			out_previews.erase(key)
		out_last_clear = now_millis
	if not out_previews.has(schematic_key):
		var width: int = schematic["width"]
		var height: int = schematic["height"]
		var buffer_width: int = (width + padding) * resolution
		var buffer_height: int = (height + padding) * resolution
		ops.append(["blend"])
		ops.append(["reset"])
		ops.append(["save_proj_trans"])
		ops.append(["new_buffer", buffer_width, buffer_height])
		ops.append(["shadow_begin", "clear"])
		ops.append(["trans_idt"])
		ops.append(["proj_ortho", 0, 0, shadow_width, shadow_height])
		ops.append(["color"])
		for t in schematic["tiles"]:
			var size: int = t["size"]
			var offsetx: int = -(size - 1) / 2
			var offsety: int = -(size - 1) / 2
			for dx in size:
				for dy in size:
					var wx: int = t["x"] + dx + offsetx
					var wy: int = t["y"] + dy + offsety
					ops.append(["fill_square", padding / 2.0 + wx + 0.5, padding / 2.0 + wy + 0.5, 0.5])
		ops.append(["shadow_end"])
		ops.append(["buffer_begin", "clear"])
		ops.append(["proj_ortho", 0, buffer_height, buffer_width, -buffer_height])
		ops.append(["tr1_set", 0, 0, width + padding, height + padding])
		ops.append(["color", 0.0, 0.0, 0.0, 1.0])
		ops.append(["rect", buffer_width / 2.0, buffer_height / 2.0, buffer_width, -buffer_height])
		ops.append(["color"])
		var plans: Array = []
		for t in schematic["tiles"]:
			plans.append({"x": t["x"], "y": t["y"], "rotation": t["rotation"], "block": t["block"], "config": t["config"], "anim_scale": 1.0, "world_context": false})
		ops.append(["flush"])
		ops.append(["trans_scale_translate", float(resolution) / tilesize, float(resolution) / tilesize, tilesize * 1.5, tilesize * 1.5])
		for i in plans.size():
			ops.append(["plan_region", i, plans[i]["anim_scale"], plans[i]["world_context"]])
		for i in plans.size():
			ops.append(["plan_config_top", i])
		ops.append(["flush"])
		ops.append(["trans_idt"])
		ops.append(["buffer_end"])
		ops.append(["restore_proj_trans"])
		out_previews[schematic_key] = new_buffer
		ops.append(["put", schematic_key])
	return {"buffer": out_previews.get(schematic_key), "ops": ops, "previews": out_previews, "last_clear_time": out_last_clear, "cleared_count": cleared}


# Schematics.toPlans(Schematic, int, int) (Schematics.java:282-283):
#     public Seq<BuildPlan> toPlans(Schematic schem, int x, int y){
#         return toPlans(schem, x, y, true);
#     }
# Frame: delegates to the 4-arg form with checkHidden=true.
static func source_schematics_to_plans_state(tiles: Array, width: int, height: int, x: int, y: int) -> Dictionary:
	return source_schematics_to_plans_check_hidden_state(tiles, width, height, x, y, true)


# Schematics.toPlans(Schematic, int, int, boolean) (Schematics.java:287-289):
#     public Seq<BuildPlan> toPlans(Schematic schem, int x, int y, boolean checkHidden){
#         return schem.tiles.map(t -> new BuildPlan(t.x + x - schem.width/2, t.y + y - schem.height/2, t.rotation, t.block, t.config))
#             .removeAll(s -> (checkHidden && !s.block.isVisible() && !(s.block instanceof CoreBlock)) || !s.block.unlockedNow()).sort(Structs.comparingInt(s -> -s.block.schematicPriority));
#     }
# Frame: each tile arrives precomputed as a Dictionary {x, y, rotation, block, config, is_visible, is_core_block, unlocked_now, schematic_priority}; rotation is the final BuildPlan rotation after block.planRotation (BuildPlan.java:38-46), and schem.width/height arrive precomputed. GD maps each tile to a fresh 12-field BuildPlan dict (the SourceBuildPlanState copy() frame shape, constructor defaults: breaking false, progress 0.0, initialized false, animScale 0.0, stuck false, cachedValid false, worldContext true), drops hidden (when checkHidden) non-core or locked plans, and sorts descending by schematicPriority with the original tile order as the tie-break (arc Seq.sort is stable; GD sort_custom gets the tie-break explicitly).
static func source_schematics_to_plans_check_hidden_state(tiles: Array, width: int, height: int, x: int, y: int, check_hidden: bool) -> Dictionary:
	var ranked: Array = []
	for index in tiles.size():
		var t: Dictionary = tiles[index]
		if (check_hidden and not t["is_visible"] and not t["is_core_block"]) or not t["unlocked_now"]:
			continue
		var plan: Dictionary = {
			"x": int(t["x"]) + x - width / 2,
			"y": int(t["y"]) + y - height / 2,
			"rotation": t["rotation"],
			"block": t["block"],
			"breaking": false,
			"config": t.get("config"),
			"progress": 0.0,
			"initialized": false,
			"animScale": 0.0,
			"stuck": false,
			"cachedValid": false,
			"worldContext": true,
		}
		ranked.append({"schematic_priority": int(t["schematic_priority"]), "index": index, "plan": plan})
	ranked.sort_custom(func(a, b): return a["schematic_priority"] > b["schematic_priority"] if a["schematic_priority"] != b["schematic_priority"] else a["index"] < b["index"])
	var plans: Array = []
	for entry in ranked:
		plans.append(entry["plan"])
	return {"plans": plans}


# Schematics.getLoadouts(CoreBlock) (Schematics.java:293-295):
#     public Seq<Schematic> getLoadouts(CoreBlock block){
#         return loadouts.get(block, Seq::new);
# Frame: The frame hands the precomputed loadout list (empty when the block has none); GD echoes it.
static func source_schematics_get_loadouts_state(loadouts: Array) -> Dictionary:
	return {"loadouts": loadouts}


# Schematics.getLoadouts() (Schematics.java:297-299):
#     public ObjectMap<CoreBlock, Seq<Schematic>> getLoadouts(){
#         return loadouts;
# Frame: The frame hands the precomputed map (core-block name to loadout list); GD echoes it.
static func source_schematics_get_loadouts_all_state(loadouts: Dictionary) -> Dictionary:
	return {"loadouts": loadouts}


# Schematics.getDefaultLoadout(CoreBlock) (Schematics.java:301-303):
#     public @Nullable Schematic getDefaultLoadout(CoreBlock block){
#         return defaultLoadouts.get(block);
# Frame: The frame hands the precomputed default loadout (or null); GD echoes the Variant.
static func source_schematics_get_default_loadout_state(default_loadout: Variant) -> Dictionary:
	return {"default_loadout": default_loadout}


# Schematics.isDefaultLoadout(Schematic) (Schematics.java:305-307):
#     public boolean isDefaultLoadout(Schematic schem){
#         return defaultLoadouts.containsValue(schem, true);
# Frame: The frame hands the precomputed containsValue result; GD echoes the bool.
static func source_schematics_is_default_loadout_state(is_default: bool) -> Dictionary:
	return {"is_default_loadout": is_default}


# Schematics.checkLoadout(Schematic, boolean) (Schematics.java:310-324):
#     private void checkLoadout(Schematic s, boolean customSchem){
#         Stile core = s.tiles.find(t -> t.block instanceof CoreBlock);
#         if(core == null) return;
#         int cores = s.tiles.count(t -> t.block instanceof CoreBlock);
#         int maxSize = getMaxLaunchSize(core.block);
# Frame: Per-tile is_core, sandbox_only, unlocked and size are
# precomputed; maxSize comes from the already-ported
# getMaxLaunchSize below. Caches are copied, never mutated.
static func source_schematics_check_loadout_state(loadouts: Dictionary, default_loadouts: Dictionary, schematic: Dictionary, custom_schem: bool, pad: int) -> Dictionary:
	var tiles: Array = schematic.get("tiles", [])
	var core: Variant = null
	var cores := 0
	for tile in tiles:
		if tile.get("is_core", false):
			if core == null:
				core = tile
			cores += 1
	if core == null:
		return {"loadouts": loadouts, "default_loadouts": default_loadouts}
	var max_size: int = source_schematics_get_max_launch_size_state(int(core.get("size", 0)), pad).get("max_launch_size")
	if custom_schem:
		var rejected := int(schematic.get("width", 0)) > max_size or int(schematic.get("height", 0)) > max_size or cores > 1
		if not rejected:
			for tile in tiles:
				if tile.get("sandbox_only", false) or not tile.get("unlocked", true):
					rejected = true
					break
		if rejected:
			return {"loadouts": loadouts, "default_loadouts": default_loadouts}
	var new_loadouts := loadouts.duplicate()
	var list: Array = new_loadouts.get(core.get("block"), []).duplicate()
	list.append(schematic)
	new_loadouts[core.get("block")] = list
	var new_defaults := default_loadouts.duplicate()
	if not custom_schem:
		new_defaults[core.get("block")] = schematic
	return {"loadouts": new_loadouts, "default_loadouts": new_defaults}


# Schematics.getMaxLaunchSize(Block) (Schematics.java:329-331):
#     public int getMaxLaunchSize(Block block){
#         return block.size + maxLoadoutSchematicPad*2;
# Frame: The frame hands the precomputed block size and pad; GD evaluates the one-line arithmetic verbatim.
static func source_schematics_get_max_launch_size_state(block_size: int, pad: int) -> Dictionary:
	return {"max_launch_size": block_size + pad * 2}


# Schematics.findFile(String) (Schematics.java:333-344):
#     Fi findFile(String schematicName){
#         if(schematicName.isEmpty()) schematicName = "empty";
#         while(result == null || result.exists()){
# Frame: The exists-list, directory and extension are
# precomputed; index 0 has no suffix, later indexes use the
# underscore index suffix, exactly as Java.
static func source_schematics_find_file_state(schematic_name: String, existing_files: Array, directory: String, extension: String) -> Dictionary:
	var name := schematic_name
	if name.is_empty():
		name = "empty"
	var index := 0
	while true:
		var candidate := name + ("" if index == 0 else "_" + str(index)) + "." + extension
		if not existing_files.has(candidate):
			return {"file": directory + "/" + candidate}
		index += 1
	return {"file": ""}


# Schematics.add(Schematic) (N2742, Schematics.java:347-360):
# append first, then findFile/write inside the try -- a throw
# shows the exception, logs it and skips the file assignment.
# checkLoadout (N2720 sibling, customSchem true) runs either
# way, then the stable name sort.
static func source_schematics_add_state(all: Array, loadouts: Dictionary, default_loadouts: Dictionary, schematic: Dictionary, sanitized_name: String, existing_files: Array, directory: String, extension: String, write_throws: bool, pad: int) -> Dictionary:
	var new_all := all.duplicate()
	new_all.append(schematic)
	var file: String = source_schematics_find_file_state(sanitized_name, existing_files, directory, extension).get("file")
	var ops: Array = [["write", file]]
	var schematic_file: Variant = schematic.get("file")
	if write_throws:
		ops.append(["show_exception"])
		ops.append(["log_err"])
	else:
		schematic_file = file
	var checked := source_schematics_check_loadout_state(loadouts, default_loadouts, schematic, true, pad)
	return {"all": _schematics_sorted(new_all), "loadouts": checked.get("loadouts"), "default_loadouts": checked.get("default_loadouts"), "schematic_file": schematic_file, "ops": ops}


# Schematics.remove(Schematic) (N2742,
# Schematics.java:362-374): identity removal of the first
# occurrence from all and from each loadout list, file delete
# and preview dispose/remove as descriptors, then the stable
# name sort. Inputs are copied, never mutated.
static func source_schematics_remove_state(all: Array, loadouts: Dictionary, schematic: Dictionary, has_preview: bool) -> Dictionary:
	var new_all := all.duplicate()
	var removed := false
	for i in new_all.size():
		if is_same(new_all[i], schematic):
			new_all.remove_at(i)
			removed = true
			break
	var new_loadouts := {}
	var removed_from_loadouts := 0
	for block in loadouts:
		var seq: Array = loadouts[block].duplicate()
		for i in seq.size():
			if is_same(seq[i], schematic):
				seq.remove_at(i)
				removed_from_loadouts += 1
				break
		new_loadouts[block] = seq
	var ops: Array = []
	if schematic.get("file") != null:
		ops.append(["delete_file", schematic.get("file")])
	if has_preview:
		ops.append(["dispose_preview"])
		ops.append(["remove_preview"])
	return {"all": _schematics_sorted(new_all), "loadouts": new_loadouts, "ops": ops, "removed": removed, "removed_from_loadouts": removed_from_loadouts}


# Point2 short conversion (arc Point2.java:35-36, 51-57): unpack casts the
# unsigned-shifted halves to short, so a raw half >= 32768 is negative.
static func _point2_short(raw: int) -> int:
	return raw - 65536 if raw >= 32768 else raw


# Schematics.writeBase64 (N2762, Schematics.java:442-450):
# bytes descriptor; GD encodes Base64 itself. IO throw
# wraps in RuntimeException message built here.
static func source_schematics_write_base64_state(bytes: PackedByteArray, write_throws: bool, io_message: String) -> Dictionary:
	var ops: Array = [{"op": "out_reset"}, {"op": "write"}]
	if write_throws:
		return {"base64": "", "ops": ops, "throws": true, "message": "java.lang.RuntimeException: " + io_message}
	var encoded: String = "" if bytes.is_empty() else Marshalls.raw_to_base64(bytes)
	return {"base64": encoded, "ops": ops, "throws": false, "message": ""}


# Schematics.create(int, int, int, int)
# (Schematics.java:377-439, N2826): normalize-area
# descriptor, then GD runs both scan loops itself
# over cell descriptors. Undiscovered or not-visible
# buildings are skipped in both loops; invisible
# non-core blocks never count, cores count even
# invisible; even size bot differs from odd; not
# found returns the 1x1 empty schematic; counted
# dedupes by pos; construct uses current block and
# last config; rotation narrows to signed byte.
# Before placeLaunchLoadout (453), Java order.
static func source_schematics_create_state(x: int, y: int, x2: int, y2: int, headless: bool, player_team: Variant, normalized: Dictionary, max_schematic_size: int, cells: Array) -> Dictionary:
	var team: Variant = null if headless else player_team
	var ops: Array = [["normalize_area", x, y, x2, y2, 0, false, max_schematic_size]]
	var nx: int = int(normalized.get("x", x))
	var ny: int = int(normalized.get("y", y))
	var nx2: int = int(normalized.get("x2", x2))
	var ny2: int = int(normalized.get("y2", y2))
	var minx: int = nx2
	var miny: int = ny2
	var maxx: int = nx
	var maxy: int = ny
	var found: bool = false
	for cell in cells:
		var cx: int = int(cell.get("cx", 0))
		var cy: int = int(cell.get("cy", 0))
		if cx < nx or cx > nx2 or cy < ny or cy > ny2:
			continue
		var linked: Variant = cell.get("building", null)
		if linked != null and (not linked.get("discovered", true) or not linked.get("was_visible", true)):
			continue
		var real_block: Variant = null
		if linked != null:
			real_block = linked.get("current", null) if linked.get("is_construct", false) else linked.get("block", null)
		if linked != null and real_block != null and (real_block.get("visible", false) or real_block.get("is_core", false)):
			var size: int = int(real_block.get("size", 1))
			var top: int = int(size / 2)
			var bot: int = -int(size / 2) if size % 2 == 1 else -int((size - 1) / 2)
			minx = mini(int(linked.get("tile_x", 0)) + bot, minx)
			miny = mini(int(linked.get("tile_y", 0)) + bot, miny)
			maxx = maxi(int(linked.get("tile_x", 0)) + top, maxx)
			maxy = maxi(int(linked.get("tile_y", 0)) + top, maxy)
			found = true
	if not found:
		return {"schematic": {"tiles": [], "tags": {}, "width": 1, "height": 1}, "ops": ops, "found": false, "team": team, "bounds": [nx, ny, nx2, ny2]}
	var width: int = maxx - minx + 1
	var height: int = maxy - miny + 1
	var offset_x: int = -minx
	var offset_y: int = -miny
	var counted: Dictionary = {}
	var tiles: Array = []
	for cell in cells:
		var cx2: int = int(cell.get("cx", 0))
		var cy2: int = int(cell.get("cy", 0))
		if cx2 < nx or cx2 > nx2 or cy2 < ny or cy2 > ny2:
			continue
		var tile: Variant = cell.get("building", null)
		if tile != null and (not tile.get("discovered", true) or not tile.get("was_visible", true)):
			continue
		var real2: Variant = null
		if tile != null:
			real2 = tile.get("current", null) if tile.get("is_construct", false) else tile.get("block", null)
		if tile != null and not counted.has(tile.get("pos", 0)) and real2 != null and (real2.get("visible", false) or real2.get("is_core", false)):
			var config: Variant = tile.get("last_config", null) if tile.get("is_construct", false) else tile.get("config", null)
			tiles.append({"block": real2, "x": int(tile.get("tile_x", 0)) + offset_x, "y": int(tile.get("tile_y", 0)) + offset_y, "config": config, "rotation": wrapi(int(tile.get("rotation", 0)), -128, 128)})
			counted[tile.get("pos", 0)] = true
	return {"schematic": {"tiles": tiles, "tags": {}, "width": width, "height": height}, "ops": ops, "found": true, "team": team, "bounds": [minx, miny, maxx, maxy]}


# Schematics.placeLaunchLoadout(int, int)
# (Schematics.java:453-457, N2776): placeLoadout
# descriptor first; null build throws the verbatim
# RuntimeException before items_add. After
# writeBase64 (442), before readBase64 (526).
static func source_schematics_place_launch_loadout_state(x: int, y: int, last_loadout: Variant, default_team: Variant, build_present: bool, launch_resources: Variant) -> Dictionary:
	var ops: Array = [["place_loadout", last_loadout, x, y, default_team]]
	if not build_present:
		return {"ops": ops, "throws": true, "error": "No core at loadout coordinates!"}
	ops.append(["items_add", launch_resources])
	return {"ops": ops, "throws": false, "error": null}


# Schematics.placeLoadout(Schematic, int, int)
# (Schematics.java:459-461, N2825): pure delegate
# to the team overload with the rules default team
# descriptor; a delegate throw propagates verbatim
# after the single op. After placeLaunchLoadout
# (453), before readBase64 (526), Java order.
static func source_schematics_place_loadout_state(schem: Variant, x: int, y: int, default_team: Variant, delegate_throws: bool, error: String) -> Dictionary:
	var ops: Array = [["place_loadout", schem, x, y, default_team]]
	if delegate_throws:
		return {"ops": ops, "throws": true, "error": error}
	return {"ops": ops, "throws": false, "error": null}


# Schematics.readBase64 (N2762, Schematics.java:526-532):
# GD trims then decodes Base64 itself; read result
# descriptor by identity; IO throw wraps as above.
static func source_schematics_read_base64_state(schematic: String, read_result: Dictionary, read_throws: bool, io_message: String) -> Dictionary:
	var decoded: PackedByteArray = Marshalls.base64_to_raw(schematic.strip_edges())
	var decoded_bytes: Array = []
	for b in decoded:
		decoded_bytes.append(int(b))
	if read_throws:
		return {"schematic": {}, "decoded_bytes": decoded_bytes, "throws": true, "message": "java.lang.RuntimeException: " + io_message}
	return {"schematic": read_result, "decoded_bytes": decoded_bytes, "throws": false, "message": ""}


# Schematics.read(Fi) (Schematics.java:534-541,
# N2825): file.read(1024) stream descriptor feeds
# the stream read; an existing name tag is never
# overwritten and the file name is not evaluated
# then; file assigned last, schematic identity
# kept. A read throw mutates nothing. After
# readBase64 (526), before write(Fi) (619).
static func source_schematics_read_file_state(file: Variant, read_result: Dictionary, name_without_extension: String, read_throws: bool, io_message: String) -> Dictionary:
	var ops: Array = [["file_read", file, 1024], ["read_stream"]]
	if read_throws:
		return {"schematic": {}, "ops": ops, "throws": true, "message": io_message, "name_set": false, "name_evaluated": false, "file_set": false}
	var tags: Dictionary = read_result.get("tags", {})
	var name_set: bool = false
	if not tags.has("name"):
		tags["name"] = name_without_extension
		name_set = true
	read_result["tags"] = tags
	read_result["file"] = file
	return {"schematic": read_result, "ops": ops, "throws": false, "message": "", "name_set": name_set, "name_evaluated": name_set, "file_set": true}


# Schematics.read(InputStream)
# (Schematics.java:543-617, N2826): header bytes
# compared one by one, version gate verbatim,
# stream descriptor fields; size and total limits
# only above 128 / 128*128; tag pairs overwrite;
# contentMap tag sets the mapper flag; labels parse
# failure is ignored (labels stay null); unknown or
# legacy blocks fall back to air and their tiles are
# skipped after config and rotation are read; a
# missing block index yields a null block tile that
# is still added; version 0 uses the map config
# descriptor, later versions the object config.
# After read(Fi) (534), before write(Fi) (619).
static func source_schematics_read_stream_state(header_reads: Array, version_read: int, limit_schematic_size: bool, width: int, height: int, tag_pairs: Array, labels_result: Variant, labels_throws: bool, block_entries: Array, total: int, tile_entries: Array) -> Dictionary:
	var ops: Array = []
	var header: Array = [109, 115, 99, 104]
	for i in range(header.size()):
		ops.append(["header_read", i])
		if i >= header_reads.size() or int(header_reads[i]) != header[i]:
			return {"schematic": {}, "ops": ops, "throws": true, "message": "Not a schematic file (missing header).", "version": version_read, "mapper_present": false}
	if version_read > 1:
		return {"schematic": {}, "ops": ops, "throws": true, "message": "Unknown version: " + str(version_read) + " (are you trying to load a schematic from a newer version of the game?)", "version": version_read, "mapper_present": false}
	ops.append(["open_inflater"])
	if limit_schematic_size and (width > 128 or height > 128):
		return {"schematic": {}, "ops": ops, "throws": true, "message": "Invalid schematic: Too large (max possible size is 128x128)", "version": version_read, "mapper_present": false}
	var tags: Dictionary = {}
	for pair in tag_pairs:
		tags[pair[0]] = pair[1]
	var mapper_present: bool = tags.has("contentMap")
	if mapper_present:
		ops.append(["content_mapper", tags.get("contentMap", "{}")])
	var labels: Variant = null
	ops.append(["read_labels", tags.get("labels", "[]")])
	if not labels_throws:
		labels = labels_result
	var blocks: Dictionary = {}
	for i in range(block_entries.size()):
		var entry: Dictionary = block_entries[i]
		var resolved: Variant = entry.get("resolved", null)
		blocks[i] = "air" if resolved == null or entry.get("is_legacy", false) else resolved
	if limit_schematic_size and total > 128 * 128:
		return {"schematic": {}, "ops": ops, "throws": true, "message": "Invalid schematic: Too many blocks.", "version": version_read, "mapper_present": mapper_present}
	var tiles: Array = []
	for i in range(mini(total, tile_entries.size())):
		var entry2: Dictionary = tile_entries[i]
		var block: Variant = blocks.get(int(entry2.get("block_index", 0)), null)
		var position: int = int(entry2.get("position", 0))
		var config: Variant = entry2.get("map_config", null) if version_read == 0 else entry2.get("config", null)
		if version_read != 0:
			ops.append(["read_object", false, mapper_present])
		if block != "air":
			tiles.append({"block": block, "x": _point2_short((position >> 16) & 0xFFFF), "y": _point2_short(position & 0xFFFF), "config": config, "rotation": wrapi(int(entry2.get("rotation", 0)), -128, 128)})
	return {"schematic": {"tiles": tiles, "tags": tags, "width": width, "height": height, "labels": labels}, "ops": ops, "throws": false, "message": "", "version": version_read, "mapper_present": mapper_present}


# Schematics.write(Schematic, Fi)
# (Schematics.java:619-621, N2776): file.write
# (false, 1024) stream descriptor then the
# write(schematic, stream) delegate; IOException
# precomputed. After readBase64 (526), before
# mapConfig (672), Java order.
static func source_schematics_write_state(schematic: Variant, file: Variant, write_throws: bool) -> Dictionary:
	var ops: Array = [["file_write", file, false, 1024]]
	if write_throws:
		return {"ops": ops, "throws": true}
	ops.append(["write_stream", schematic])
	return {"ops": ops, "throws": false}


# Schematics.write(Schematic, OutputStream)
# (Schematics.java:623-669, N2826): header and
# version bytes first, then the deflater stream
# descriptor ops in Java order. Labels and
# contentMap tags are put into the schematic tags
# (mutated, existing keys keep their position);
# content map collects mappable tile configs by
# type ordinal; block dictionary is first-seen
# ordered dedupe; counts and rotation narrow to
# signed byte; tile position packs signed. A stream
# throw stops before any tag mutation. After
# write(Fi) (619), before mapConfig (672).
static func source_schematics_write_stream_state(schematic: Dictionary, output: Variant, write_throws: bool, io_message: String) -> Dictionary:
	var tags: Array = []
	for pair in schematic.get("tags", []):
		tags.append([pair[0], pair[1]])
	var ops: Array = [["write_header", [109, 115, 99, 104]], ["write_version", 1], ["open_deflater", output]]
	if write_throws:
		return {"ops": ops, "tags": tags, "blocks": [], "content_map": {}, "throws": true, "message": io_message}
	ops.append(["write_short", int(schematic.get("width", 0))])
	ops.append(["write_short", int(schematic.get("height", 0))])
	var labels_put: bool = false
	for pair in tags:
		if pair[0] == "labels":
			pair[1] = schematic.get("labels_json", "[]")
			labels_put = true
	if not labels_put:
		tags.append(["labels", schematic.get("labels_json", "[]")])
	var content_map: Dictionary = {}
	for tile in schematic.get("tiles", []):
		if tile.get("config_mappable", false):
			var ordinal: int = int(tile.get("config_type_ordinal", 0))
			if not content_map.has(ordinal):
				content_map[ordinal] = {}
			content_map[ordinal][tile.get("config_name", "")] = int(tile.get("config_id", 0))
	var cmap_put: bool = false
	for pair in tags:
		if pair[0] == "contentMap":
			pair[1] = schematic.get("content_map_json", "{}")
			cmap_put = true
	if not cmap_put:
		tags.append(["contentMap", schematic.get("content_map_json", "{}")])
	ops.append(["write_byte", wrapi(tags.size(), -128, 128)])
	for pair in tags:
		ops.append(["write_utf", pair[0]])
		ops.append(["write_utf", pair[1]])
	var blocks: Array = []
	for tile in schematic.get("tiles", []):
		if not blocks.has(tile.get("block", null)):
			blocks.append(tile.get("block", null))
	ops.append(["write_byte", wrapi(blocks.size(), -128, 128)])
	for block_name in blocks:
		ops.append(["write_utf", block_name])
	ops.append(["write_int", schematic.get("tiles", []).size()])
	for tile in schematic.get("tiles", []):
		ops.append(["write_byte", wrapi(blocks.find(tile.get("block", null)), -128, 128)])
		var packed: int = ((int(tile.get("x", 0)) & 0xFFFF) << 16) | (int(tile.get("y", 0)) & 0xFFFF)
		if packed >= 2147483648:
			packed -= 4294967296
		ops.append(["write_int", packed])
		ops.append(["write_object", tile.get("config", null)])
		ops.append(["write_byte", wrapi(int(tile.get("rotation", 0)), -128, 128)])
	ops.append(["close_stream"])
	return {"ops": ops, "tags": tags, "blocks": blocks, "content_map": content_map, "throws": false, "message": ""}


# Schematics.mapConfig(Block, int, int) (Schematics.java:672-679):
#     private static Object mapConfig(Block block, int value, int position){
#         if(block instanceof Sorter || block instanceof Unloader || block instanceof ItemSource) return content.item(value);
#         if(block instanceof LiquidSource) return content.liquid(value);
#         if(block instanceof MassDriver || block instanceof ItemBridge) return Point2.unpack(value).sub(Point2.x(position), Point2.y(position));
#         if(block instanceof LightBlock) return value;
#
#         return null;
#     }
# Frame: The frame hands the block kind plus the resolved content names
# precomputed (content.item(value) / content.liquid(value)); GD dispatches
# on the kind and replicates the Point2 unpack/sub math exactly.
static func source_schematics_map_config_state(block_kind: String, value: int, position: int, item_name: Variant, liquid_name: Variant) -> Dictionary:
	match block_kind:
		"Sorter", "Unloader", "ItemSource":
			return {"config": item_name}
		"LiquidSource":
			return {"config": liquid_name}
		"MassDriver", "ItemBridge":
			var px: int = _point2_short((value >> 16) & 0xFFFF) - _point2_short((position >> 16) & 0xFFFF)
			var py: int = _point2_short(value & 0xFFFF) - _point2_short(position & 0xFFFF)
			return {"config": Vector2i(px, py)}
		"LightBlock":
			return {"config": value}
	return {"config": null}

# Schematics.rotate(Schematic, int)
# (Schematics.java:685-693, N2826): zero times
# returns the input itself; sign is times > 0; the
# rotated descriptor results chain abs(times)
# times. Integer.MIN_VALUE quirk: Java Math.abs
# stays negative so the loop never runs. The
# rotated body itself is not ported here. After
# mapConfig (672), Java order.
static func source_schematics_rotate_state(input: Variant, times: int, rotated_results: Array) -> Dictionary:
	if times == 0:
		return {"schematic": input, "ops": [], "sign": false, "rotations": 0}
	var sign: bool = times > 0
	var rotations: int = 0 if times == -2147483648 else absi(times)
	var ops: Array = []
	var current: Variant = input
	for i in range(rotations):
		ops.append(["rotated", sign])
		current = rotated_results[i]
	return {"schematic": current, "ops": ops, "sign": sign, "rotations": rotations}

# Schematics.rotated(Schematic, boolean)
# (Schematics.java:695-743, N2883, frame F6):
# direction is sign(counter); the target is the
# other tmp schematic; tiles are copied, point
# configs rotate around the origin, plans rotate
# around the integer center with the block offset,
# rotation mods by 4, width and height swap last.
# A null block throws after its config rotated,
# leaving partial tiles and unswapped size. After
# rotate (685), Java order.
static func source_schematics_rotated_state(input_present: bool, input_is_tmp: bool, width: int, height: int, tiles: Array, counter: bool) -> Dictionary:
	var direction: int = 1 if counter else -1
	var target: String = "tmpSchem2" if input_is_tmp else "tmpSchem"
	if not input_present:
		return {"target": target, "direction": direction, "width": 0, "height": 0, "tiles": [], "ops": [], "error": "NullPointerException"}
	var ops: Array = [["free_all", target], ["clear", target]]
	var out_tiles: Array = []
	for tile in tiles:
		out_tiles.append(tile.duplicate(true))
	var ox: int = int(width / 2.0)
	var oy: int = int(height / 2.0)
	for req in out_tiles:
		req["config"] = _rotated_point_config(req, direction)
		if req.get("offset") == null:
			return {"target": target, "direction": direction, "width": width, "height": height, "tiles": out_tiles, "ops": ops, "error": "NullPointerException"}
		var offset: float = float(req.get("offset"))
		var wx: float = (int(req.get("x")) - ox) * 8.0 + offset
		var wy: float = (int(req.get("y")) - oy) * 8.0 + offset
		var lx: float = wx
		if direction >= 0:
			wx = -wy
			wy = lx
		else:
			wx = wy
			wy = -lx
		req["x"] = wrapi(int(floor((wx - offset) / 8.0 + 0.5)) + ox, -32768, 32768)
		req["y"] = wrapi(int(floor((wy - offset) / 8.0 + 0.5)) + oy, -32768, 32768)
		req["rotation"] = posmod(int(req.get("rotation")) + direction, 4)
	return {"target": target, "direction": direction, "width": height, "height": width, "tiles": out_tiles, "ops": ops, "error": null}


static func _rotated_point_config(req: Dictionary, direction: int) -> Variant:
	var kind: String = str(req.get("config_kind"))
	var config: Variant = req.get("config")
	match kind:
		"point":
			return _rotated_point(config, direction)
		"points":
			var result: Array = []
			for p in config:
				result.append(_rotated_point(p, direction))
			return result
		"logic_links":
			if req.get("block") == null:
				return config
			var links: Array = []
			for link in config:
				var rotated: Array = _rotated_point([link[0], link[1]], direction)
				links.append([rotated[0], rotated[1], link[2]])
			return links
	return config


static func _rotated_point(p: Array, direction: int) -> Array:
	var cx: int = int(p[0])
	var cy: int = int(p[1])
	if direction >= 0:
		return [-cy, cx]
	return [cy, -cx]
