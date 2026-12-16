extends RefCounted
class_name SourceSavesState


# Saves family (N2633, batch C8-31
# SLOT-A15 -- Tier A). Six accessors of
# mindustry.game.Saves (Saves.java):
# getLastSector (196), getCurrent (200),
# getTotalPlaytime (237), isSaving (245),
# getSectorFile (249), getSaveSlots (293).
# All inputs are precomputed frame values -- no live
# save object is read. Function order follows
# the Java order within the family.


# Saves.load() (N2777): Frame: file descriptors
# {file_name,is_save_valid,future_throws,slot} walked in
# order, backup-name and invalid skip, future get throw logs
# and skips, clearOldMegabaseSectors, last-sector find,
# preset vs legacy remap target selection, tmp remap file
# name built in GD, move throw keeps assignment, sector.save
# assignment/warn, remap processing putJson/loadInfo/move-
# back/clearInfo with serpulo flag; assignments are ops,
# input descriptors not mutated. Generic decl line already
# owned by N2774 is not re-quoted.
static func source_saves_load_state(files: Array, last_sector_setting: String, save_extension: String) -> Dictionary:
	var ops: Array = [["saves_clear"]]
	var saves: Array = []
	for entry in files:
		if not str(entry.get("file_name", "")).contains("backup") and entry.get("is_save_valid", false):
			ops.append(["submit_future", entry.get("file_name", "")])
			if entry.get("future_throws", false):
				ops.append(["log_err", entry.get("file_name", "")])
			else:
				saves.append(entry.get("slot"))
	ops.append(["clear_old_megabase_sectors"])
	var last_sector_save: Variant = null
	for slot in saves:
		if slot.get("is_sector", false) and slot.get("name", "") == last_sector_setting:
			last_sector_save = slot
			break
	var remaps: Array = []
	var remapped: Array = []
	for slot in saves:
		var sector: Variant = slot.get("sector")
		if sector == null:
			continue
		var preset_name: Variant = slot.get("preset_name")
		var target: Variant = null
		if preset_name != null:
			if preset_name != "":
				var preset: Variant = slot.get("preset")
				if preset != null and not is_same(preset.get("sector"), sector) and preset.get("require_unlock", false):
					target = preset.get("sector")
		else:
			var legacy: Variant = slot.get("legacy_target")
			if legacy != null and not is_same(legacy.get("sector"), sector) and legacy.get("require_unlock", false):
				target = legacy.get("sector")
		if target != null:
			if not slot.get("file_equals_remap_target", false):
				ops.append(["log_remapping", sector.get("id"), target.get("id"), target.get("preset_name")])
				if slot.get("move_throws", false):
					ops.append(["log_err_move", sector.get("id"), target.get("id")])
				else:
					var tmp_file := "remap_" + str(sector.get("planet_name", "")) + "_" + str(sector.get("id")) + "." + save_extension
					ops.append(["get_json_info", str(sector.get("planet_name", "")) + "-s-" + str(sector.get("id")) + "-info"])
					ops.append(["move_to_tmp", slot.get("name", ""), tmp_file])
					remaps.append({"slot": slot, "source_file": tmp_file, "source_sector": sector, "source_info": slot.get("info"), "dest_file": slot.get("dest_file", ""), "dest_sector": target})
					remapped.append(target)
			ops.append(["assign_sector_save", target.get("id"), slot.get("name", "")])
			ops.append(["assign_slot_sector", slot.get("name", ""), target.get("id")])
		else:
			if sector.get("save_present", false):
				ops.append(["log_warn_two_saves", sector.get("id"), slot.get("name", "")])
			ops.append(["assign_sector_save", sector.get("id"), slot.get("name", "")])
	var had_serpulo := false
	for remap in remaps:
		var source_sector: Dictionary = remap.get("source_sector")
		var dest_sector: Dictionary = remap.get("dest_sector")
		var slot2: Dictionary = remap.get("slot")
		if slot2.get("planet_is_serpulo", false):
			had_serpulo = true
		ops.append(["put_json_info", str(dest_sector.get("planet_name", "")) + "-s-" + str(dest_sector.get("id")) + "-info"])
		ops.append(["load_info", dest_sector.get("id")])
		ops.append(["assign_sector_save", dest_sector.get("id"), slot2.get("name", "")])
		if slot2.get("remap_move_back_throws", false):
			ops.append(["log_err_move_back", source_sector.get("id"), dest_sector.get("id")])
		else:
			ops.append(["move_back", remap.get("source_file"), remap.get("dest_file")])
			ops.append(["assign_slot_file", slot2.get("name", ""), remap.get("dest_file")])
		var source_remapped := false
		for entry2 in remapped:
			if is_same(entry2, source_sector):
				source_remapped = true
		if not source_remapped:
			ops.append(["clear_info", source_sector.get("id")])
	return {"ops": ops, "saves": saves, "last_sector_save": last_sector_save, "remaps": remaps, "had_serpulo_remaps": had_serpulo}


# Saves.clearOldMegabaseSectors() (Saves.java:50-62, N2766):
# Frame: GD applies the verbatim 13-id serpuloRemoval
# set and strict 146<build<157 window itself in Java
# short-circuit order; clearInfo/delete are op
# descriptors, input list not mutated. Before
# getLastSector (196) in Java order.
static func source_saves_clear_old_megabase_sectors_state(slots: Array) -> Dictionary:
	var removal: Array = [27, 245, 244, 243, 242, 247, 246, 237, 150, 157, 138, 251, 103]
	var remaining: Array = []
	var removed: Array = []
	var ops: Array = []
	for slot in slots:
		var matches: bool = slot.get("sector_present", false) and slot.get("planet_is_serpulo", false) and removal.has(slot.get("sector_id")) and slot.get("build", 0) < 157 and slot.get("build", 0) > 146
		if matches:
			removed.append(slot.get("file"))
			ops.append(["clear_info", slot.get("file")])
			ops.append(["delete_file", slot.get("file")])
		else:
			remaining.append(slot)
	return {"saves": remaining, "removed": removed, "ops": ops}

# Saves.getLastSector() (Saves.java.java:196-198):
#     public @Nullable SaveSlot getLastSector(){
#         return lastSectorSave;
# Frame: @Nullable -- the frame hands the slot id as a Variant, null when there is no last sector save.
# Frame: SaveSlot is represented by id (Variant); GD does not model the live SaveSlot object.
static func source_saves_get_last_sector_state(last_sector_id: Variant) -> Dictionary:
	return {"last_sector": last_sector_id}


# Saves.getCurrent() (Saves.java.java:200-202):
#     public @Nullable SaveSlot getCurrent(){
#         return current;
# Frame: @Nullable -- the frame hands the slot id as a Variant, null when no save is current.
# Frame: SaveSlot is represented by id (Variant); GD does not model the live SaveSlot object.
static func source_saves_get_current_state(current_id: Variant) -> Dictionary:
	return {"current": current_id}


# Saves.update() (Saves.java:204-235, N2811):
# entity/file descriptor frame confirmed by main thread
# 2026-12-16. Playtime accumulates only with a current
# slot in game and not paused-with-dialog; the campaign
# planet stats playtime is a callee-result increment,
# the F3 stats body is not ported. Autosave time resets
# only inside the save branch (disableSave keeps it
# growing) or when the autosave gate is off; a throwing
# save still logs, schedules saving=false and resets.
static func source_saves_update_state(current_present: bool, is_game: bool, is_paused: bool, has_dialog: bool, last_timestamp: int, now_millis: int, total_playtime: int, is_campaign: bool, planet_stats_playtime: int, game_over: bool, is_autosave: bool, time: float, delta: float, save_interval: int, disable_save: bool, save_throws: bool, error: String) -> Dictionary:
	var ops: Array = []
	var total := total_playtime
	var stats_playtime := planet_stats_playtime
	var last_ts := last_timestamp
	if current_present and is_game and not (is_paused and has_dialog):
		if last_ts != 0:
			var change := now_millis - last_ts
			total += change
			if is_campaign:
				stats_playtime += change
		last_ts = now_millis
	var out_time := time
	var saving := false
	if is_game and not game_over and current_present and is_autosave:
		out_time = PackedFloat32Array([out_time + delta])[0]
		if out_time > float(save_interval * 60) and not disable_save:
			saving = true
			ops.append(["save"])
			if save_throws:
				ops.append(["log_err", error])
			ops.append(["run_task_saving_false", 3.0])
			out_time = 0.0
	else:
		out_time = 0.0
	return {"total_playtime": total, "planet_stats_playtime": stats_playtime, "last_timestamp": last_ts, "time": out_time, "saving": saving, "ops": ops}


# Saves.getTotalPlaytime() (Saves.java.java:237-239):
#     public long getTotalPlaytime(){
#         return totalPlaytime;
# Frame: Java long maps to GD int (64-bit); the proof pins a value above 2^31 to catch 32-bit truncation.
# Frame: totalPlaytime is a plain field read; no live tick is involved.
static func source_saves_get_total_playtime_state(total_playtime: int) -> Dictionary:
	return {"total_playtime": total_playtime}


# Saves.resetSave() (Saves.java:241-243, N2699):
# Frame: state Dictionary mutated in place; the Java body
# only assigns current = null, nothing else is touched.
static func source_saves_reset_save_state(state: Dictionary) -> Dictionary:
	state["current"] = null
	return {"state": state, "current": state["current"]}

# Saves.isSaving() (Saves.java.java:245-247):
#     public boolean isSaving(){
#         return saving;
# Frame: saving is a plain field read; the async save task that clears it is outside the frame.
# Frame: GD only echoes the precomputed boolean.
static func source_saves_is_saving_state(saving: bool) -> Dictionary:
	return {"is_saving": saving}


# Saves.getSectorFile(Sector) (Saves.java.java:249-251):
#     public Fi getSectorFile(Sector sector){
#         return saveDirectory.child("sector-" + sector.planet.name + "-" + sector.id + "." + saveExtension);
# Frame: Fi.child() is modeled by plain path concatenation; saveDirectory and saveExtension arrive precomputed.
# Frame: Sector is represented by planet name + id; GD does not model the live Sector object.
static func source_saves_get_sector_file_state(save_dir: String, planet_name: String, sector_id: int, extension: String) -> Dictionary:
	return {"sector_file": save_dir + "/sector-" + planet_name + "-" + str(sector_id) + "." + extension}


# Saves.saveSector(Sector) (Saves.java:253-263, N2766):
# Frame: save-null creates the slot via the ported
# getSectorFile sibling, setName from
# nameWithoutExtension, appended to a copy of saves;
# setAutosave(true)/save are op descriptors,
# last_sector_save is the slot, settings put carries
# getName. Between getSectorFile (249) and addSave.
static func source_saves_save_sector_state(sector_save: Variant, save_dir: String, planet_name: String, sector_id: int, extension: String, saves: Array) -> Dictionary:
	var slot: Dictionary
	var next_saves: Array = saves.duplicate()
	var settings_ops: Array = []
	var ops: Array = []
	if sector_save == null:
		var file: String = source_saves_get_sector_file_state(save_dir, planet_name, sector_id, extension).get("sector_file")
		var name: String = file.get_file().get_basename()
		slot = {"file": file, "name": name}
		settings_ops.append_array(source_saves_save_slot_set_name_state(file, name).get("settings_ops"))
		next_saves.append(slot)
		ops.append(["create_slot", file])
		ops.append(["set_name", file, name])
		ops.append(["add_to_saves", file])
	else:
		slot = sector_save
	ops.append(["set_autosave", slot.get("file"), true])
	ops.append(["slot_save", slot.get("file")])
	settings_ops.append({"op": "put", "key": "last-sector-save", "value": slot.get("name")})
	return {"sector_save": slot, "saves": next_saves, "last_sector_save": slot, "settings_ops": settings_ops, "ops": ops}

# Saves.addSave(String) (Saves.java:265-271, N2743):
# Frame: getNextSlotFile and setName are ported siblings;
# the slot is a descriptor Dictionary, appended to a copy
# of saves, then slot.save is an op descriptor. Between
# getSectorFile (249) and getNextSlotFile (284).
static func source_saves_add_save_state(save_dir: String, extension: String, existing_files: Array, saves: Array, name: Variant) -> Dictionary:
	var file: String = source_saves_get_next_slot_file_state(save_dir, extension, existing_files).get("file")
	var slot: Dictionary = {"file": file, "name": name}
	var settings_ops: Array = source_saves_save_slot_set_name_state(file, name).get("settings_ops")
	var next_saves: Array = saves.duplicate()
	next_saves.append(slot)
	return {"slot": slot, "saves": next_saves, "settings_ops": settings_ops, "ops": [["set_name", file, name], ["add_to_saves", file], ["slot_save", file]]}

# Saves.importSave(Fi) (Saves.java:273-282, N2766):
# Frame: getNextSlotFile/importFile are ported
# siblings; an importFile throw propagates as
# IOException before setName/add/meta/current. On
# success setName uses the source nameWithoutExtension,
# slot with precomputed meta appended to a copy of
# saves and becomes current. Between addSave (265)
# and getNextSlotFile (284).
static func source_saves_import_save_state(file: String, save_dir: String, extension: String, existing_files: Array, saves: Array, meta: Dictionary, preview_file: String, preview_exists: bool, requested_preview: bool, copy_throws: bool, error: String) -> Dictionary:
	var slot_file: String = source_saves_get_next_slot_file_state(save_dir, extension, existing_files).get("file")
	var imported: Dictionary = source_saves_save_slot_import_file_state(file, slot_file, preview_file, preview_exists, requested_preview, copy_throws, error)
	var ops: Array = imported.get("ops").duplicate()
	if imported.get("throws", false):
		return {"slot": null, "saves": saves.duplicate(), "current": null, "settings_ops": [], "ops": ops, "throws": true, "error": imported.get("error")}
	var name: String = file.get_file().get_basename()
	var slot: Dictionary = {"file": slot_file, "name": name, "meta": meta}
	var settings_ops: Array = source_saves_save_slot_set_name_state(slot_file, name).get("settings_ops")
	var next_saves: Array = saves.duplicate()
	next_saves.append(slot)
	ops.append(["set_name", slot_file, name])
	ops.append(["add_to_saves", slot_file])
	ops.append(["get_meta", slot_file])
	return {"slot": slot, "saves": next_saves, "current": slot, "settings_ops": settings_ops, "ops": ops, "throws": false, "error": ""}

# Saves.getNextSlotFile() (Saves.java:284-291, N2730):
# Frame: exists-list precomputed, Fi.child by
# concatenation. Between getSectorFile and
# getSaveSlots (293).
static func source_saves_get_next_slot_file_state(save_dir: String, extension: String, existing_files: Array) -> Dictionary:
	var i := 0
	while existing_files.has(save_dir + "/" + str(i) + "." + extension):
		i += 1
	return {"file": save_dir + "/" + str(i) + "." + extension, "index": i}

# Saves.getSaveSlots() (Saves.java.java:293-295):
#     public Seq<SaveSlot> getSaveSlots(){
#         return saves;
# Frame: Java Seq<SaveSlot> maps to GD Array of ids (the getBy/list precedent).
# Frame: saves is a plain field read; GD returns the same Array without copying or sorting.
static func source_saves_get_save_slots_state(save_slot_ids: Array) -> Dictionary:
	return {"save_slots": save_slot_ids}


# Saves.deleteAll() (Saves.java:297-303, N2743):
# Frame: slot descriptors carry file + is_sector; GD
# iterates a copy like saves.copy(), deletes every
# non-sector slot, input list is not mutated. After
# getSaveSlots (293).
static func source_saves_delete_all_state(slots: Array) -> Dictionary:
	var remaining: Array = []
	var deleted: Array = []
	var ops: Array = []
	for slot in slots.duplicate():
		if not slot.get("is_sector", false):
			deleted.append(slot)
			ops.append(["delete", slot.get("file")])
		else:
			remaining.append(slot)
	return {"saves": remaining, "deleted": deleted, "ops": ops}

# Saves.SaveSlot family (N2632, batch C8-31
# SLOT-A14 -- Tier A). Fifteen accessors of
# mindustry.game.Saves.SaveSlot (Saves.java:305):
# index (Saves.java:369), previewFile (373),
# loadPreviewFile (377), isHidden (381),
# getPlayTime (385), getTimestamp (389),
# getDate (393), getMap (397), getName (412),
# getMods (420), getSector (424), isSector (429),
# mode (433), getBuild (437), getWave (441).
# All inputs are precomputed frame values -- no live
# save object is read. Function order follows
# the Java order within the family.


# Saves.SaveSlot.load() (N2777): Frame: delegate
# load(world.context) descriptor, SaveException passthrough
# flag, slot identity; callee body is the sibling slice.
static func source_saves_save_slot_load_state(slot: Dictionary, context: Variant, load_throws: bool) -> Dictionary:
	return {"ops": [["load_context", context]], "slot": slot, "throws": load_throws, "error": "SaveException" if load_throws else null}


# Saves.SaveSlot.load(WorldContext) (N2777): Frame:
# SaveIO.load/getMeta descriptors, current=this,
# totalPlaytime=meta.timePlayed, savePreview, any Throwable
# wrapped in SaveException with assignments before the throw
# persisting (throws_at stage descriptor).
static func source_saves_save_slot_load_context_state(slot: Dictionary, file: String, context: Variant, throws_at: String, meta: Dictionary, current: Variant, total_playtime: int) -> Dictionary:
	var ops: Array = [["save_io_load", file, context]]
	if throws_at == "load":
		return {"ops": ops, "meta": slot.get("meta"), "current": current, "total_playtime": total_playtime, "throws": true, "error": "SaveException"}
	ops.append(["get_meta", file])
	if throws_at == "get_meta":
		return {"ops": ops, "meta": slot.get("meta"), "current": current, "total_playtime": total_playtime, "throws": true, "error": "SaveException"}
	ops.append(["set_current", slot.get("name", "")])
	var next_total: int = meta.get("time_played", 0)
	ops.append(["save_preview", file])
	if throws_at == "save_preview":
		return {"ops": ops, "meta": meta, "current": slot, "total_playtime": next_total, "throws": true, "error": "SaveException"}
	return {"ops": ops, "meta": meta, "current": slot, "total_playtime": next_total, "throws": false, "error": null}


# Saves.SaveSlot.previewTexture() (N2777): Frame: preview
# file exists / assets loaded / requestedPreview
# descriptors; missing returns null, loaded returns texture
# identity, unrequested loads AssetDescriptor Texture and
# sets requested then returns null, already requested
# returns null.
static func source_saves_save_slot_preview_texture_state(preview_exists: bool, asset_loaded: bool, requested_preview: bool, load_preview_path: String, texture: Variant) -> Dictionary:
	if not preview_exists:
		return {"ops": [], "texture": null, "requested_preview": requested_preview}
	if asset_loaded:
		return {"ops": [["assets_get", load_preview_path]], "texture": texture, "requested_preview": requested_preview}
	if not requested_preview:
		return {"ops": [["assets_load", load_preview_path, "Texture"]], "texture": null, "requested_preview": true}
	return {"ops": [], "texture": null, "requested_preview": requested_preview}


# Saves.SaveSlot.save() (Saves.java:330-341, N2743):
# Frame: SaveIO.save/getMeta and savePreview are op
# descriptors, meta arrives precomputed with identity;
# totalPlaytime is restored to the pre-save value, and
# current becomes this slot only when is_game. Before
# index (369) in Java order.
static func source_saves_save_slot_save_state(slot: Dictionary, file: String, total_playtime: int, meta: Dictionary, is_game: bool, current: Variant) -> Dictionary:
	var next_current: Variant = slot if is_game else current
	return {"meta": meta, "current": next_current, "total_playtime": total_playtime, "ops": [["save_io_save", file], ["get_meta", file], ["save_preview", file]]}

# Saves.SaveSlot.savePreview() (Saves.java:343-355, N2766):
# Frame: unload only when the load-preview path is
# loaded, then the submit/writePng op;
# requested_preview clears only after a successful
# write, a throw logs err and keeps the flag.
# Between save (330) and index (369).
static func source_saves_save_slot_save_preview_state(load_preview_path: String, asset_loaded: bool, preview_file: String, requested_preview: bool, write_throws: bool, error: String) -> Dictionary:
	var ops: Array = []
	if asset_loaded:
		ops.append(["unload", load_preview_path])
	ops.append(["submit_preview_write", preview_file])
	if write_throws:
		ops.append(["log_err", error])
		return {"ops": ops, "requested_preview": requested_preview}
	return {"ops": ops, "requested_preview": false}

# Saves.SaveSlot.index() (Saves.java:369-371):
#     private String index(){
#         return file.nameWithoutExtension();
# Frame: index() is PRIVATE (Saves.java:369) -- register it as a private accessor, the Administration.debug / GameService.campaign precedent.
# Frame: Fi.nameWithoutExtension() is modeled by GD get_file().get_basename(): the frame hands the full Fi path as a String.
static func source_saves_save_slot_index_state(file_path: String) -> Dictionary:
	return {"index": file_path.get_file().get_basename()}


# Saves.SaveSlot.previewFile() (Saves.java:373-375):
#     private Fi previewFile(){
#         return mapPreviewDirectory.child("save_slot_" + index() + ".png");
# Frame: previewFile() is PRIVATE (Saves.java:373) -- register it as a private accessor.
# Frame: mapPreviewDirectory is a directory Fi; the frame hands its path precomputed. Fi.child() is modeled by plain path concatenation.
static func source_saves_save_slot_preview_file_state(preview_dir: String, index: String) -> Dictionary:
	return {"preview_file": preview_dir + "/save_slot_" + index + ".png"}


# Saves.SaveSlot.loadPreviewFile() (Saves.java:377-379):
#     private Fi loadPreviewFile(){
#         return previewFile().sibling(previewFile().name() + ".spreview");
# Frame: loadPreviewFile() is PRIVATE (Saves.java:377) -- register it as a private accessor.
# Frame: Fi.sibling() keeps the same directory and replaces the name; the frame hands the full preview path, so GD only appends the suffix.
static func source_saves_save_slot_load_preview_file_state(preview_file_path: String) -> Dictionary:
	return {"load_preview_file": preview_file_path + ".spreview"}


# Saves.SaveSlot.isHidden() (Saves.java:381-383):
#     public boolean isHidden(){
#         return isSector();
# Frame: isHidden() delegates to isSector() in the same slice (A14.12) -- the frame hands the delegate result precomputed.
# Frame: A sector save is hidden from the normal save list; GD only echoes the precomputed delegate.
static func source_saves_save_slot_is_hidden_state(is_sector: bool) -> Dictionary:
	return {"is_hidden": is_sector}


# Saves.SaveSlot.getPlayTime() (Saves.java:385-387):
#     public String getPlayTime(){
#         return Strings.formatMillis(current == this ? totalPlaytime : meta.timePlayed);
# Frame: GD does NOT re-format: Strings.formatMillis (arc util, not ported) is received as a precomputed formatted string.
# Frame: The current==this branch is resolved by the frame; GD echoes the chosen formatted time.
static func source_saves_save_slot_get_play_time_state(formatted_time: String) -> Dictionary:
	return {"play_time": formatted_time}


# Saves.SaveSlot.getTimestamp() (Saves.java:389-391):
#     public long getTimestamp(){
#         return meta.timestamp;
# Frame: Java long maps to GD int (64-bit); the proof pins a value above 2^31 to catch 32-bit truncation.
# Frame: meta.timestamp is a plain field read; no live tick is involved.
static func source_saves_save_slot_get_timestamp_state(timestamp: int) -> Dictionary:
	return {"timestamp": timestamp}


# Saves.SaveSlot.getDate() (Saves.java:393-395):
#     public String getDate(){
#         return dateFormat.format(new Date(meta.timestamp));
# Frame: GD does NOT re-format: dateFormat is SimpleDateFormat.getDateTimeInstance() (locale-dependent, no exact GD equivalent) -- the frame hands the formatted string.
# Frame: The Date construction from meta.timestamp is resolved by the frame.
static func source_saves_save_slot_get_date_state(formatted_date: String) -> Dictionary:
	return {"date": formatted_date}


# Saves.SaveSlot.getMap() (Saves.java:397-399):
#     public Map getMap(){
#         return meta.map;
# Frame: Map is represented by name/id (Variant) -- GD does not model the live Map object.
# Frame: meta.map is a plain field read; a null meta map stays null.
static func source_saves_save_slot_get_map_state(map_name: Variant) -> Dictionary:
	return {"map": map_name}


# Saves.SaveSlot.cautiousLoad(Runnable) (Saves.java:401-410, N2743):
# Frame: GD filters meta_mods against the precomputed
# installed list itself (removeAll semantics, duplicates
# of missing mods kept); the confirm text joins missing
# mods with newlines into the bundle template. Between
# getMap (397) and getName (412).
static func source_saves_save_slot_cautious_load_state(meta_mods: Array, installed_mods: Array, bundle_template: String) -> Dictionary:
	var missing: Array = []
	for mod_name in meta_mods:
		if not installed_mods.has(mod_name):
			missing.append(mod_name)
	if not missing.is_empty():
		var joined: String = ""
		for i in missing.size():
			if i > 0:
				joined += "\n"
			joined += str(missing[i])
		return {"missing": missing, "confirmed": true, "ops": [["show_confirm", "@warning", bundle_template.replace("{0}", joined)]]}
	return {"missing": missing, "confirmed": false, "ops": [["run"]]}

# Saves.SaveSlot.getName() (Saves.java:412-414):
#     public String getName(){
#         return Core.settings.getString("save-" + index() + "-name", "untitled");
# Frame: Settings frame: the settings lookup is resolved by the frame (stored_present / stored_value); the default is the literal untitled.
# Frame: The key is save-<index>-name; index() is A14.1 in the same slice.
static func source_saves_save_slot_get_name_state(stored_present: bool, stored_value: String) -> Dictionary:
	return {"name": stored_value if stored_present else "untitled"}


# Saves.SaveSlot.setName(String) (Saves.java:416-418, N2736):
# Frame: file_path feeds the ported index() sibling;
# the settings write is one put descriptor. name is
# untyped: Java allows a null String. After getName
# (412), before getMods (420) in Java order.
static func source_saves_save_slot_set_name_state(file_path: String, name: Variant) -> Dictionary:
	var index: String = source_saves_save_slot_index_state(file_path).get("index")
	return {"settings_ops": [{"op": "put", "key": "save-" + index + "-name", "value": name}]}

# Saves.SaveSlot.getMods() (Saves.java:420-422):
#     public String[] getMods(){
#         return meta.mods;
# Frame: Java String[] maps to GD Array of Strings (the getBy/list precedent).
# Frame: meta.mods is a plain field read; GD returns the same Array without copying or sorting.
static func source_saves_save_slot_get_mods_state(mods: Array) -> Dictionary:
	return {"mods": mods}


# Saves.SaveSlot.getSector() (Saves.java:424-427):
#     public @Nullable Sector getSector(){
#         return meta == null || meta.rules == null ? null : meta.rules.sector;
# Frame: Nullable on both levels: meta null OR rules null yields null; the TODO remap sectors comment in Java is recorded here.
# Frame: Sector is represented by id (Variant); GD does not model the live Sector object.
static func source_saves_save_slot_get_sector_state(meta_present: bool, rules_present: bool, sector_id: Variant) -> Dictionary:
	return {"sector": sector_id if (meta_present and rules_present) else null}


# Saves.SaveSlot.isSector() (Saves.java:429-431):
#     public boolean isSector(){
#         return getSector() != null;
# Frame: isSector() delegates to getSector() in the same slice (A14.11) -- the frame hands the null-ness precomputed.
# Frame: isHidden() (A14.4) delegates to this method in turn.
static func source_saves_save_slot_is_sector_state(sector_present: bool) -> Dictionary:
	return {"is_sector": sector_present}


# Saves.SaveSlot.mode() (Saves.java:433-435):
#     public Gamemode mode(){
#         return meta.rules.mode();
# Frame: Rules.mode() is resolved by the frame to a Gamemode name; GD echoes it.
# Frame: Gamemode is represented by name (String); GD does not model the live Gamemode enum.
static func source_saves_save_slot_mode_state(mode_name: String) -> Dictionary:
	return {"mode": mode_name}


# Saves.SaveSlot.getBuild() (Saves.java:437-439):
#     public int getBuild(){
#         return meta.build;
# Frame: meta.build is a plain field read; no live tick is involved.
# Frame: Java int maps to GD int (64-bit); the proof pins a value above 2^31 via getTimestamp, same family.
static func source_saves_save_slot_get_build_state(build: int) -> Dictionary:
	return {"build": build}


# Saves.SaveSlot.getWave() (Saves.java:441-443):
#     public int getWave(){
#         return meta.wave;
# Frame: meta.wave is a plain field read; no live tick is involved.
# Frame: Java int maps to GD int (64-bit).
static func source_saves_save_slot_get_wave_state(wave: int) -> Dictionary:
	return {"wave": wave}


# Saves.SaveSlot.isAutosave() (Saves.java.java:445-447):
#         public boolean isAutosave(){
#             return Core.settings.getBool("save-" + index() + "-autosave", true);
# Frame: Settings frame: the settings lookup is resolved by the frame (stored_present / stored_value); the default is the literal true.
# Frame: The key is save-<index>-autosave; index() is A14.1 in N2632.
static func source_saves_save_slot_is_autosave_state(stored_present: bool, stored_value: bool) -> Dictionary:
	return {"is_autosave": stored_value if stored_present else true}


# Saves.SaveSlot.setAutosave(boolean) (Saves.java:449-451, N2736):
# Frame: file_path feeds the ported index() sibling;
# the settings write is one put descriptor. The Java
# parameter is named save. After isAutosave (445),
# before isBeingPlayed (453) in Java order.
static func source_saves_save_slot_set_autosave_state(file_path: String, save: bool) -> Dictionary:
	var index: String = source_saves_save_slot_index_state(file_path).get("index")
	return {"settings_ops": [{"op": "put", "key": "save-" + index + "-autosave", "value": save}]}

# Saves.SaveSlot.isBeingPlayed() (Saves.java.java:453-455):
#         public boolean isBeingPlayed(){
#             return getCurrent() == this;
# Frame: Identity comparison getCurrent() == this is resolved by the frame to a boolean; GD never compares objects.
# Frame: getCurrent() is A15.2 in the same slice.
static func source_saves_save_slot_is_being_played_state(is_current: bool) -> Dictionary:
	return {"is_being_played": is_current}


# Saves.SaveSlot.hasExternalAssets() (Saves.java.java:457-459):
#         public boolean hasExternalAssets(){
#             return meta.tags.getBool("hasExternalAssets");
# Frame: The tag lookup meta.tags.getBool("hasExternalAssets") is resolved by the frame; GD echoes the boolean.
# Frame: meta.tags is a plain tag map read; no live meta object is read.
static func source_saves_save_slot_has_external_assets_state(has_external: bool) -> Dictionary:
	return {"has_external_assets": has_external}

# Saves.SaveSlot.importFile(Fi) (Saves.java:461-471, N2743):
# Frame: copy and preview-delete are op descriptors; a
# copy throw wraps as IOException and skips the preview
# leg entirely, requested_preview resets only when a
# preview existed. After hasExternalAssets (457).
static func source_saves_save_slot_import_file_state(from_file: String, file: String, preview_file: String, preview_exists: bool, requested_preview: bool, copy_throws: bool, error: String) -> Dictionary:
	var ops: Array = [["copy_to", from_file, file]]
	if copy_throws:
		return {"ops": ops, "requested_preview": requested_preview, "throws": true, "error": "IOException: " + error}
	var next_requested: bool = requested_preview
	if preview_exists:
		next_requested = false
		ops.append(["delete_preview", preview_file])
	return {"ops": ops, "requested_preview": next_requested, "throws": false, "error": ""}


# Saves.SaveSlot.exportFile(Fi) (Saves.java:473-485, N2743):
# Frame: the embed-assets write branch needs both
# is_being_played and has_external (Java short-circuit);
# otherwise a plain copy op. A throw wraps as IOException.
static func source_saves_save_slot_export_file_state(file: String, to_file: String, is_being_played: bool, has_external: bool, op_throws: bool, error: String) -> Dictionary:
	var embed: bool = is_being_played and has_external
	var ops: Array = [["save_io_write", to_file, true]] if embed else [["copy_to", file, to_file]]
	if op_throws:
		return {"ops": ops, "embed_assets": embed, "throws": true, "error": "IOException: " + error}
	return {"ops": ops, "embed_assets": embed, "throws": false, "error": ""}

# Saves.SaveSlot.delete() (Saves.java:487-500, N2766):
# Frame: backup/file/remove/current-null/asset-unload
# ops in verbatim Java order; backup delete only when
# it exists, identity remove from a copy of saves,
# current nulled only on identity match, preview
# unload only when loaded. After exportFile (473).
static func source_saves_save_slot_delete_state(slot: Dictionary, file: String, backup_file: String, backup_exists: bool, saves: Array, current: Variant, load_preview_path: String, asset_loaded: bool) -> Dictionary:
	var ops: Array = []
	if backup_exists:
		ops.append(["delete_backup", backup_file])
	ops.append(["delete_file", file])
	var remaining: Array = []
	var removed: bool = false
	for entry in saves:
		if not removed and is_same(entry, slot):
			removed = true
		else:
			remaining.append(entry)
	ops.append(["remove_from_saves", file])
	var next_current: Variant = null if is_same(current, slot) else current
	if asset_loaded:
		ops.append(["unload", load_preview_path])
	return {"saves": remaining, "current": next_current, "ops": ops}
