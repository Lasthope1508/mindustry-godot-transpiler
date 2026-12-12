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
