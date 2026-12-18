extends RefCounted
class_name SourceModsState


# Mods outer (N2618, batch C8-28 SLOT-A3 -- Tier A)
# plus Mods spares (N2615, batch C8-27 SLOT-B1 --
# Tier B) plus LoadedMod/ModMeta accessors (N2620,
# batch C8-28 SLOT-A5 -- Tier A) plus Mod accessors
# and Mods.getConfig (N2631, batch C8-31 SLOT-A13 --
# Tier A). All methods of
# Mods.java whose fields and callees are resolved by
# the frame: LoadedMod (Mods.java:1255) and ModMeta
# (Mods.java:1420) are static inner classes of Mods,
# so all functions live in this one file. Function
# order follows the Java order: mainLoader (59),
# getConfig (74), getMod (93), hasScripts (488), requiresReload
# (492), skipModLoading (497), locateMod (610),
# hasContentErrors (845), getModStrings (990),
# list (1018), resolveDependencies (1059), resolve (1089),
# Mod.getConfigFolder,
# Mod.getConfig, LoadedMod.isJava (1293),
# LoadedMod.getRepo (1298), LoadedMod.enabled
# (1306), LoadedMod.shouldBeEnabled (1310),
# LoadedMod.hasUnmetDependencies (1314),
# LoadedMod.hasContentErrors (1318),
# LoadedMod.isSupported (1323),
# LoadedMod.isBlacklisted (1333),
# LoadedMod.isOutdated (1338),
# LoadedMod.getMinMajor (1342), LoadedMod.getSteamID
# (1355), LoadedMod.steamTitle (1370),
# LoadedMod.steamDescription (1375),
# LoadedMod.steamTag (1380),
# LoadedMod.createSteamFolder (1385),
# LoadedMod.createSteamPreview (1390),
# ModMeta.isBlacklisted (1446),
# ModMeta.shortDescription (1450).
# (N2659, batch C8-36 SLOT-B8 -- Tier B, adds
# Mods.getIncompatibility (1007) between
# getModStrings and list, plus ModMeta.cleanup
# (1455) between shortDescription and
# getMinMajor, in Java order.)
# (N2665, batch C8-37 SLOT-C5 -- Tier C, adds
# Mods.resolveDependencies (1059) and Mods.resolve
# (1089) between list and Mod.getConfigFolder,
# in Java order.)


# Mods.mainLoader() — Mods.java:59-61:
#     public ClassLoader mainLoader(){
#         return mainLoader;
#     }
# Frame: passthrough identity -- ClassLoader is not
# modeled, so the frame hands the mainLoader field
# through as-is and the GD function returns it
# unchanged.
static func source_mods_main_loader_state(main_loader: Variant) -> Dictionary:
	return {"main_loader": main_loader}


# Mods.getConfigFolder(Mod) (N2754, Mods.java:64-70):
# Frame: load_name is the metas.get(mod.getClass())
# result name precomputed (null when absent); GD
# throws the exact IllegalArgumentException message,
# else builds modDirectory + "/" + load.name and
# emits the mkdirs op. Before getConfig (74), which
# delegates here in Java, in Java order.
static func source_mods_get_config_folder_state(load_name: Variant, mod_directory: String) -> Dictionary:
	if load_name == null:
		return {"folder": null, "ops": [], "throws": true, "message": "Mod is not loaded yet (or missing)!"}
	var folder: String = mod_directory + "/" + String(load_name)
	return {"folder": folder, "ops": [["mkdirs", folder]], "throws": false, "message": null}

# Mods.getConfig() (Mods.java:74-75):
#     public Fi getConfig(Mod mod){
#         return getConfigFolder(mod).child("config.json");
#     }
# Frame: getConfigFolder(mod) is resolved by the
# frame (see Mods.java:64-69); GD only appends
# "/config.json".
static func source_mods_get_config_state(config_folder_path: String) -> Dictionary:
	return {"config": config_folder_path + "/config.json"}


# Mods.listFiles(String, Cons2) (N2754,
# Mods.java:79-90): Frame: mods arrive in
# orderedMods order with root_exists and child
# descriptors precomputed; GD applies the eachEnabled
# filter through the LoadedMod.enabled sibling, skips
# missing roots, and visits only non-directory
# children in list order. Between getConfig (74) and
# getMod (93) in Java order.
static func source_mods_list_files_state(directory: String, mods: Array) -> Dictionary:
	var visited: Array = []
	for entry in mods:
		if not source_loaded_mod_enabled_state(String(entry.get("state", ""))).get("enabled", false):
			continue
		if not entry.get("root_exists", false):
			continue
		for child in entry.get("children", []):
			if not child.get("is_directory", false):
				visited.append([entry.get("name"), child.get("name")])
	return {"visited": visited}

# Mods.getMod(String) — Mods.java:93-95:
#     public @Nullable LoadedMod getMod(String name){
#         return mods.find(m -> m.name.equals(name));
#     }
# Frame: Seq.find takes the FIRST element whose name
# equals the query; the frame resolves the find and
# hands the found mod name (or null when no mod
# matches) precomputed. This is the String overload
# only -- getMod(Class) is a different method.
static func source_mods_get_mod_string_state(found_name: Variant) -> Dictionary:
	return {"mod": found_name}

# Mods.getMod(Class) (N2684, Mods.java):
#     public @Nullable LoadedMod getMod(Class<? extends Mod> type){
#         return mods.find(m -> m.main != null && m.main.getClass() == type);
# Frame: mods is the loaded-mod list as descriptor Dictionaries (name plus main_class, null when main is null); mod_type is the queried subclass descriptor. GD applies the Seq.find predicate itself: main non-null and class identity equal, first match wins.
static func source_mods_get_mod_by_class_state(mods: Array, mod_type: Variant) -> Dictionary:
	for entry in mods:
		var main_class: Variant = entry.get("main_class")
		if main_class != null and main_class == mod_type:
			return {"mod": entry.get("name")}
	return {"mod": null}

# Mods.importMod(Fi) (N2809, Mods.java:103-140):
# file/settings descriptor frame. GD sanitizes the
# base name (colon and space to underscore), finds
# the first free finalName (count suffix starts at
# 1, appended with no separator), and emits the
# exact op order. An IOException from copy/load is
# rethrown after dest.delete(); any other Throwable
# is wrapped in a new IOException after the delete.
# requiresReload is set only on the success path.
# After getMod(Class) (98), before waitForMain
# (416), Java order.
static func source_mods_import_mod_state(file_name_without_extension: String, existing_zip_names: Array, copy_throws: Variant, load_throws: Variant, loaded_name: String) -> Dictionary:
	var base_name: String = file_name_without_extension.replace(":", "_").replace(" ", "_")
	var final_name: String = base_name
	var count: int = 1
	while (final_name + ".zip") in existing_zip_names:
		final_name = base_name + str(count)
		count += 1
	var dest_name: String = final_name + ".zip"
	var ops: Array = [["copy_to", dest_name]]
	var failure: Variant = copy_throws
	if failure == null:
		ops.append(["load_mod", dest_name, true, true])
		failure = load_throws
	if failure != null:
		ops.append(["delete", dest_name])
		var error: Dictionary = {"type": "IOException", "message": failure.get("message")} if failure.get("kind") == "io" else {"type": "IOException", "cause_class": failure.get("class_name"), "cause_message": failure.get("message")}
		return {"ops": ops, "final_name": final_name, "dest_name": dest_name, "loaded": null, "error": error, "requires_reload": false}
	ops.append(["mods_add", loaded_name])
	ops.append(["new_imports_add", loaded_name])
	ops.append(["set_last_ordered_mods", null])
	ops.append(["set_requires_reload", true])
	ops.append(["settings_put", "mod-" + loaded_name + "-enabled", true])
	ops.append(["sort_mods"])
	ops.append(["post_load_icon", loaded_name])
	ops.append(["fire", "importMod"])
	return {"ops": ops, "final_name": final_name, "dest_name": dest_name, "loaded": loaded_name, "error": null, "requires_reload": true}


# Mods.loadAsync() (Mods.java:144-348, N2854):
# file-descriptor frame; mods/tasks/atlas/content
# are descriptors, callee legs are ops in Java
# order. Anonymous TextureAtlas overrides are
# evidence only, modeled as shadow probe results.
# After importMod (140), before waitForMain (416)
# in Java order.
static func source_mods_load_async_state(mods: Array, tasks: Array, linear_setting: bool, page_type_textures: Dictionary, atlas_regions: Array, packed_names: Array, packed_regions: Dictionary, shadow_textures: Dictionary, shadow_has: Array, probe_names: Array, probe_regions: Array, content_map: Array, texture_resize: Dictionary, atlas_textures_size: int, time_since_ms: int, flush_pixmap_disposed: bool) -> Dictionary:
	var ops: Array = []
	var any_enabled: bool = false
	for mod in mods:
		if mod.get("enabled", false):
			any_enabled = true
			break
	if not any_enabled:
		return {"ops": ops, "returned_early": true, "stage": "no_enabled", "total_sprites": 0, "filter": null, "entries": {}, "shadow_results": [], "total_pages": null, "total_time_ms": null, "flush_get_pixmap": null}
	ops.append(["time_millis"])
	ops.append(["new_multi_packer"])
	var total_sprites: int = 0
	for mod in mods:
		if not mod.get("enabled", false):
			continue
		var sprites: int = mod.get("sprites", 0)
		var overrides: int = mod.get("overrides", 0)
		ops.append(["find_sprites", mod.get("name"), "sprites"])
		ops.append(["find_sprites", mod.get("name"), "sprites-override"])
		if sprites == 0 and overrides == 0:
			continue
		ops.append(["pack_sprites", mod.get("name"), true, sprites])
		ops.append(["pack_sprites", mod.get("name"), false, overrides])
		if mod.get("has_main", false):
			ops.append(["main_pack_sprites", mod.get("name")])
		ops.append(["log_debug_packed", sprites + overrides, mod.get("name")])
		total_sprites += sprites + overrides
	if tasks.is_empty():
		return {"ops": ops, "returned_early": true, "stage": "no_tasks", "total_sprites": total_sprites, "filter": null, "entries": {}, "shadow_results": [], "total_pages": null, "total_time_ms": null, "flush_get_pixmap": null}
	for task in tasks:
		if task.get("get_throws", false):
			ops.append(["task_get_error"])
			continue
		if task.get("pack_null", false):
			ops.append(["task_pack_null"])
			continue
		if task.get("run_throws", false):
			ops.append(["log_err", "Failed to fit image into the spritesheet, skipping."])
			ops.append(["log_err_exception"])
		else:
			ops.append(["pack_run"])
	ops.append(["log_debug_total_sprites", total_sprites])
	var filter: String = "linear" if linear_setting else "nearest"
	var page_order: Array = ["main", "environment", "ui", "rubble"]
	var entries: Dictionary = {}
	var entry_regions: Dictionary = {}
	for page in page_order:
		entries[page] = []
		entry_regions[page] = []
	for region in atlas_regions:
		var page: String = page_type_textures.get(region.get("texture"), "main")
		if not packed_names.has(region.get("name")):
			entry_regions[page].append(region)
	for page in page_order:
		var rects: Array = entry_regions[page]
		var sorted_rects: Array = []
		for rect in rects:
			var key: int = maxi(rect.get("width", 0), rect.get("height", 0))
			var inserted: bool = false
			for i in sorted_rects.size():
				var other: Dictionary = sorted_rects[i]
				if key > maxi(other.get("width", 0), other.get("height", 0)):
					sorted_rects.insert(i, rect)
					inserted = true
					break
			if not inserted:
				sorted_rects.append(rect)
		for entry in sorted_rects:
			entries[page].append(entry.get("name"))
			ops.append(["packer_add", page, entry.get("name"), entry.get("splits"), entry.get("pads")])
	ops.append(["wait_for_main"])
	ops.append(["blank_pixmap"])
	ops.append(["new_texture_white"])
	ops.append(["new_atlas_region_white", 0, 0, 1, 1])
	ops.append(["atlas_dispose"])
	ops.append(["shadow_atlas_install"])
	var shadow_results: Array = []
	shadow_results.append(["white", "white_region"])
	for probe in probe_names:
		if packed_regions.has(probe):
			var base: Array = packed_regions[probe]
			shadow_results.append(["find", probe, shadow_textures.get(probe), base[0], base[1], base[2], base[3], probe, "pixmap_region"])
		else:
			shadow_results.append(["find", probe, "shadow_find"])
		var has_result: bool = shadow_has.has(probe) or packed_regions.has(probe)
		shadow_results.append(["has", probe, has_result])
		shadow_results.append(["find_def", probe, "def" if not has_result else "find"])
		if packed_regions.has(probe):
			shadow_results.append(["get_pixmap", probe, packed_regions[probe]])
		else:
			shadow_results.append(["get_pixmap", probe, packed_regions.get("error")])
	for probe_region in probe_regions:
		shadow_results.append(["is_found", probe_region.get("name"), not probe_region.get("is_error", false)])
	for arr in content_map:
		for content in arr:
			if content.get("unlockable", false) and content.get("has_mod", false):
				ops.append(["content_load", content.get("name")])
				ops.append(["content_load_icon", content.get("name")])
				if content.get("generate_icons", false) and not content.get("pregenerated", false):
					ops.append(["content_create_icons", content.get("name")])
	ops.append(["wait_for_main"])
	ops.append(["white_pixmap_dispose"])
	ops.append(["white_texture_dispose"])
	ops.append(["packer_flush", filter])
	var flush_get_pixmap: Variant = {"throws": "Calling getPixmap outside of createIcons is not supported!"} if flush_pixmap_disposed else {"throws": null}
	for resize_name in texture_resize:
		ops.append(["atlas_find_scale", resize_name, texture_resize[resize_name]])
	ops.append(["set_error_region", "error"])
	ops.append(["log_debug_total_pages", atlas_textures_size])
	ops.append(["packer_print_stats"])
	ops.append(["fire_atlas_pack_event"])
	ops.append(["packer_dispose"])
	ops.append(["log_debug_total_time", time_since_ms])
	return {"ops": ops, "returned_early": false, "stage": "done", "total_sprites": total_sprites, "filter": filter, "entries": entries, "shadow_results": shadow_results, "total_pages": atlas_textures_size, "total_time_ms": time_since_ms, "flush_get_pixmap": flush_get_pixmap}


# Mods.waitForMain(Runnable) (N2754,
# Mods.java:416-427): Frame: run/interrupt outcomes
# are precomputed flags; GD emits post then
# count-down ops, models the run-throws path as
# blocked (countDown is skipped in Java, so
# latch.await() never returns), and the interrupted
# await as a RuntimeException throw. Between
# getMod(Class) (98) and getPage (434) in Java order.
static func source_mods_wait_for_main_state(run_throws: bool, interrupted: bool) -> Dictionary:
	if run_throws:
		return {"ops": [["post_run"]], "throws": false, "blocked": true}
	return {"ops": [["post_run"], ["count_down"]], "throws": interrupted, "blocked": false}


# Mods.loadIcons() (Mods.java:350-354, N2776): one
# load_icon descriptor per mod in visited order,
# duplicates kept. After waitForMain (416) in file
# order of siblings, before loadSync (430).
static func source_mods_load_icons_state(mods: Array) -> Dictionary:
	var ops: Array = []
	for mod in mods:
		ops.append(["load_icon", mod])
	return {"ops": ops, "loaded": mods.duplicate()}


# Mods.loadIcon(LoadedMod) (Mods.java:356-370,
# N2776): headless early-return; icon.png first,
# preview.png fallback, return when neither exists;
# texture/setFilter linear descriptor, Throwable
# caught into the verbatim Log.err message.
# After loadIcons (350), before loadSync (430).
static func source_mods_load_icon_state(mod_name: String, headless: bool, icon_exists: bool, preview_exists: bool, texture_throws: bool) -> Dictionary:
	if headless:
		return {"ops": [], "icon_texture": null, "error": null}
	var ops: Array = [["child", "icon.png"]]
	var icon := "icon.png"
	if not icon_exists:
		ops.append(["child", "preview.png"])
		icon = "preview.png"
		if not preview_exists:
			return {"ops": ops, "icon_texture": null, "error": null}
	ops.append(["new_texture", icon])
	if texture_throws:
		return {"ops": ops, "icon_texture": null, "error": "Failed to load icon for mod '" + mod_name + "'."}
	ops.append(["set_filter", "linear"])
	return {"ops": ops, "icon_texture": icon, "error": null}


# Mods.packSprites(...) (Mods.java:372-414,
# N2824): bleed = linear && !pregenerated; empty
# base name skipped before warn/task; override warn
# only when !prefix and atlas miss (atlas check
# short-circuited by prefix); task futures and the
# returned pack runnable are descriptors executed
# in submission order; category-prefixed names are
# not doubled; resize put only when scale != 1;
# read throw wrapped with the exact message.
# After loadIcon (356), before loadSync (430).
static func source_mods_pack_sprites_state(mod_name: String, prefix: bool, linear_setting: bool, pregenerated: bool, texture_scale: float, sprites: Array) -> Dictionary:
	var bleed: bool = linear_setting and not pregenerated
	var ops: Array = []
	var tasks: Array = []
	var warnings: Array = []
	var atlas_checked: Array = []
	var texture_resize: Dictionary = {}
	for sprite in sprites:
		var base_name: String = sprite.get("base_name", "")
		var region_name: String = base_name.substr(0, base_name.find(".")) if base_name.contains(".") else base_name
		if base_name.is_empty():
			continue
		if not prefix:
			atlas_checked.append(region_name)
			if not sprite.get("atlas_has", false):
				warnings.append([region_name, mod_name])
				ops.append(["log_warn_override", region_name, mod_name])
		tasks.append(sprite.get("file"))
		ops.append(["submit_task", sprite.get("file")])
		if sprite.get("read_throws", false):
			ops.append(["task_error", "Failed to load image " + String(sprite.get("file")) + " for mod " + mod_name, sprite.get("cause")])
			continue
		ops.append(["new_pixmap", sprite.get("file")])
		if bleed:
			ops.append(["bleed", sprite.get("file"), 2])
		var hyphen: int = base_name.find("-")
		var full_name: String = ((mod_name + "-") if (prefix and not (hyphen != -1 and base_name.substr(hyphen + 1).begins_with(mod_name + "-"))) else "") + base_name
		ops.append(["packer_add", sprite.get("page"), full_name, sprite.get("file")])
		if texture_scale != 1.0:
			texture_resize[full_name] = texture_scale
			ops.append(["texture_resize_put", full_name, texture_scale])
		ops.append(["pix_dispose", sprite.get("file")])
	return {"ops": ops, "tasks": tasks, "texture_resize": texture_resize, "warnings": warnings, "atlas_checked": atlas_checked, "bleed": bleed}


# Mods.loadSync() (Mods.java:430-432, N2774): single
# loadIcons() delegate descriptor.
static func source_mods_load_sync_state() -> Dictionary:
	return {"ops": [["load_icons"]]}


# Mods.getPage(Fi) (N2651, Mods.java:434-441):
#     private PageType getPage(Fi file){
#         String path = file.path();
#         return
#             path.contains("sprites/blocks/environment") || path.contains("sprites-override/blocks/environment") ? PageType.environment :
#             path.contains("sprites/rubble") || path.contains("sprites-override/rubble") ? PageType.rubble :
#             path.contains("sprites/ui") || path.contains("sprites-override/ui") ? PageType.ui :
#             PageType.main;
#     }
# Frame: the file path is precomputed; GD runs the
# same ternary chain and returns the PageType name
# as a String. Sixth of the thirteen N2651 bundled
# methods (Mods.java:434), between getModString and
# hasScripts (Mods.java:488) in Java order.
static func source_mods_get_page_state(path: String) -> Dictionary:
	if path.contains("sprites/blocks/environment") or path.contains("sprites-override/blocks/environment"):
		return {"page": "environment"}
	if path.contains("sprites/rubble") or path.contains("sprites-override/rubble"):
		return {"page": "rubble"}
	if path.contains("sprites/ui") or path.contains("sprites-override/ui"):
		return {"page": "ui"}
	return {"page": "main"}


# Mods.removeMod(LoadedMod) (Mods.java:444-480,
# N2776): Android cache branch vs loader close
# catch, ZipFi root delete, deleted &= file delete,
# error message + early return keeps the lists,
# else identity removal, dispose, requiresReload
# only when state != disabled. After getPage (434),
# before getScripts (482), Java order.
static func source_mods_remove_mod_state(mod: Dictionary, mods: Array, new_imports: Array, requires_reload: bool) -> Dictionary:
	var ops: Array = []
	var deleted := true
	if mod.get("loader_present", false):
		if mod.get("android", false):
			ops.append(["cache_dir", mod.get("name", "")])
			if mod.get("cache_dir_exists", false):
				ops.append(["delete_cache_directory"])
				deleted = mod.get("cache_delete_result", false)
		else:
			ops.append(["close_loader"])
			if mod.get("close_throws", false):
				ops.append(["log_err"])
	if mod.get("root_is_zip", false):
		ops.append(["root_delete"])
	if mod.get("file_is_directory", false):
		ops.append(["file_delete_directory"])
	else:
		ops.append(["file_delete"])
	deleted = deleted and mod.get("file_delete_result", false)
	if not deleted:
		ops.append(["show_error_message", "@mod.delete.error"])
		return {"ops": ops, "deleted": false, "error_message": "@mod.delete.error", "mods": mods, "new_imports": new_imports, "requires_reload": requires_reload}
	var kept_mods: Array = []
	for entry in mods:
		if not is_same(entry, mod):
			kept_mods.append(entry)
	var kept_imports: Array = []
	for entry in new_imports:
		if not is_same(entry, mod):
			kept_imports.append(entry)
	ops.append(["remove_mod"])
	ops.append(["remove_new_import"])
	ops.append(["dispose"])
	var reload := requires_reload
	if mod.get("state", "") != "disabled":
		reload = true
	return {"ops": ops, "deleted": true, "error_message": null, "mods": kept_mods, "new_imports": kept_imports, "requires_reload": reload}


# Mods.getScripts() (N2754, Mods.java:482-485):
# Frame: scripts field and platform.createScripts()
# result arrive as descriptors; GD applies the
# lazy-create null branch with identity passthrough.
# Between getPage (434) and hasScripts (488) in Java
# order.
static func source_mods_get_scripts_state(scripts: Variant, created_scripts: Variant) -> Dictionary:
	if scripts == null:
		return {"scripts": created_scripts, "created": true}
	return {"scripts": scripts, "created": false}

# Mods.hasScripts() — Mods.java:488-490:
#     public boolean hasScripts(){
#         return scripts != null;
#     }
# Frame: null-check -- the frame hands the
# scripts-present flag precomputed; GD applies the
# same boolean passthrough. scripts is @Nullable.
static func source_mods_has_scripts_state(scripts_present: bool) -> Dictionary:
	return {"has_scripts": scripts_present}


# Mods.requiresReload() — Mods.java:492-494:
#     public boolean requiresReload(){
#         return requiresReload;
#     }
# Frame: field passthrough -- the frame hands the
# requiresReload field precomputed; GD returns it
# unchanged.
static func source_mods_requires_reload_state(requires_reload: bool) -> Dictionary:
	return {"requires_reload": requires_reload}


# Mods.skipModLoading() — Mods.java:497-499:
#     public boolean skipModLoading(){
#         return failedToLaunch && Core.settings.getBool("modcrashdisable", true);
#     }
# Frame: settings value already resolved -- the frame
# resolves Core.settings.getBool("modcrashdisable",
# true), default true, and hands the boolean
# precomputed; GD applies the &&.
static func source_mods_skip_mod_loading_state(failed_to_launch: bool, modcrashdisable: bool) -> Dictionary:
	return {"skip_mod_loading": failed_to_launch and modcrashdisable}


# Mods.load() (Mods.java:502-571, N2855):
# file/class-map descriptor frame; local and
# workshop files, findMeta/resolveDependencies/
# loadMod results are descriptors, callee legs are
# ops in Java order. Stem mods_load_all avoids the
# plain load symbol. After skipModLoading (497),
# before sortMods (573) in Java order.
static func source_mods_load_all_state(local_files: Array, workshop_files: Array, resolved_entries: Array, initial_mods: Array) -> Dictionary:
	var ops: Array = []
	var meta_files: Array = ["mod.json", "mod.hjson", "plugin.json", "plugin.hjson"]
	var candidates: Array = []
	for f in local_files:
		var meta_checked: bool = false
		var keep: bool = false
		if f.get("ext") == "jar" or f.get("ext") == "zip":
			keep = true
		elif f.get("is_directory"):
			meta_checked = true
			for meta_name in meta_files:
				if meta_name in f.get("meta_children", []):
					keep = true
					break
		ops.append(["meta_checked", f.get("path"), meta_checked])
		if keep:
			candidates.append(f)
			ops.append(["candidate_add", f.get("path"), "local"])
	for f in workshop_files:
		candidates.append(f)
		ops.append(["candidate_add", f.get("path"), "workshop"])
	var mapping: Dictionary = {}
	var metas: Array = []
	var by_path: Dictionary = {}
	for f in candidates:
		by_path[f.get("path")] = f
		ops.append(["find_meta", f.get("path"), "root" if f.get("is_directory") else "zip"])
		var meta: Variant = null if f.get("meta_throws") else f.get("meta")
		if meta == null or meta.get("name") == null:
			continue
		metas.append(meta.get("internal_name"))
		mapping[meta.get("internal_name")] = f.get("path")
	ops.append(["resolve_dependencies", metas.duplicate()])
	var mods: Array = []
	for m in initial_mods:
		mods.append({"name": m.get("name"), "state": m.get("state"), "supported": m.get("supported"), "should_be_enabled": m.get("should_be_enabled"), "steam_ids": m.get("steam_ids", []).duplicate()})
	var workshop_paths: Array = []
	for f in workshop_files:
		workshop_paths.append(f.get("path"))
	var thrown: Variant = null
	for entry in resolved_entries:
		var file_path: Variant = mapping.get(entry.get("key"))
		var steam: bool = file_path != null and file_path in workshop_paths
		ops.append(["workshop_contains", file_path, steam])
		ops.append(["log_debug_loading", file_path])
		ops.append(["load_mod", file_path, false, entry.get("state") == "enabled"])
		var f: Variant = by_path.get(file_path) if file_path != null else null
		var failure: Variant = entry.get("missing_load_throws") if f == null else f.get("load_throws")
		if failure == null and f != null and f.get("loaded_null"):
			thrown = {"type": "NullPointerException", "message": "loadMod returned null"}
			break
		if failure == null:
			var mod_name: String = f.get("meta").get("name")
			ops.append(["set_state", mod_name, entry.get("state")])
			var mod: Dictionary = {"name": mod_name, "state": entry.get("state"), "supported": f.get("supported"), "should_be_enabled": f.get("should_be_enabled"), "steam_ids": []}
			mods.append(mod)
			ops.append(["mods_add", mod_name])
			ops.append(["set_last_ordered_mods", null])
			if steam:
				mod["steam_ids"].append(f.get("name"))
				ops.append(["add_steam_id", mod_name, f.get("name")])
		else:
			if failure.get("class_name") == "java.lang.ClassNotFoundException":
				if failure.get("message") == null:
					thrown = {"type": "NullPointerException", "message": "getMessage() is null"}
					break
				if "mindustry.plugin.Plugin" in failure.get("message"):
					ops.append(["log_warn", "Plugin '" + f.get("name") + "' is outdated and needs to be ported to v7! Update its main class to inherit from 'mindustry.mod.Plugin'."])
					continue
			if steam:
				ops.append(["log_err", "Failed to load mod workshop file " + str(file_path) + ". Skipping."])
			else:
				ops.append(["log_err", "Failed to load mod file " + (str(file_path) if file_path != null else "null") + ". Skipping."])
			ops.append(["log_err_exception", failure.get("class_name"), failure.get("message")])
	if thrown == null:
		for mod in mods:
			ops.append(["update_dependencies", mod.get("name")])
		for mod in mods:
			if mod.get("state") != "enabled":
				ops.append(["is_supported_checked", mod.get("name"), false])
				ops.append(["should_be_enabled_checked", mod.get("name"), false])
				continue
			ops.append(["is_supported_checked", mod.get("name"), true])
			if not mod.get("supported"):
				mod["state"] = "unsupported"
				ops.append(["set_state", mod.get("name"), "unsupported"])
				ops.append(["should_be_enabled_checked", mod.get("name"), false])
			else:
				ops.append(["should_be_enabled_checked", mod.get("name"), true])
				if not mod.get("should_be_enabled"):
					mod["state"] = "disabled"
					ops.append(["set_state", mod.get("name"), "disabled"])
		ops.append(["sort_mods"])
		ops.append(["build_files"])
	var candidate_paths: Array = []
	for f in candidates:
		candidate_paths.append(f.get("path"))
	var out_mods: Array = []
	for mod in mods:
		out_mods.append({"name": mod.get("name"), "state": mod.get("state"), "steam_ids": mod.get("steam_ids")})
	return {"ops": ops, "candidates": candidate_paths, "metas": metas, "mapping": mapping, "mods": out_mods, "thrown": thrown}


# Mods.sortMods() (N2723, Mods.java:573-576): sorts the
# mod list by state ordinal first, then by name, so
# servers handle mods properly and the dialog order is
# right. Frame: mod descriptors {name, state_ordinal}
# in current list order; GD stable-sorts a copy with an
# insertion sort (arc Seq.sort is stable for equal
# comparator keys) and leaves the input list untouched.
# Before updateDependencies (578) in Java order.
static func source_mods_sort_mods_state(mods: Array) -> Dictionary:
	var sorted_mods: Array = mods.duplicate()
	for i in range(1, sorted_mods.size()):
		var current: Dictionary = sorted_mods[i]
		var j := i - 1
		while j >= 0 and _mods_sort_after(sorted_mods[j], current):
			sorted_mods[j + 1] = sorted_mods[j]
			j -= 1
		sorted_mods[j + 1] = current
	return {"mods": sorted_mods}


static func _mods_sort_after(left: Dictionary, right: Dictionary) -> bool:
	if int(left.get("state_ordinal")) != int(right.get("state_ordinal")):
		return int(left.get("state_ordinal")) > int(right.get("state_ordinal"))
	return String(left.get("name")) > String(right.get("name"))


# Mods.updateDependencies(LoadedMod) (N2723,
# Mods.java:578-593): clears the dependency lists, maps
# meta dependency names through locateMod, then
# collects the meta names whose located mod is null
# into missingDependencies / missingSoftDependencies.
# Frame: meta name lists plus the locateMod result per
# name precomputed (located mod name, or null;
# locateMod was ported in N2618). Order is preserved
# and duplicates are kept, like the Java loops. Between
# sortMods (573) and orderedMods (598) in Java order.
static func source_mods_update_dependencies_state(meta_dependencies: Array, meta_soft_dependencies: Array, located_dependencies: Array, located_soft_dependencies: Array) -> Dictionary:
	var missing_dependencies: Array = []
	for i in meta_dependencies.size():
		if located_dependencies[i] == null:
			missing_dependencies.append(meta_dependencies[i])
	var missing_soft_dependencies: Array = []
	for i in meta_soft_dependencies.size():
		if located_soft_dependencies[i] == null:
			missing_soft_dependencies.append(meta_soft_dependencies[i])
	return {"dependencies": located_dependencies.duplicate(), "soft_dependencies": located_soft_dependencies.duplicate(), "missing_dependencies": missing_dependencies, "missing_soft_dependencies": missing_soft_dependencies}


# Mods.orderedMods() (N2679, Mods.java:598-608):
#     public Seq<LoadedMod> orderedMods(){
#         if(lastOrderedMods == null){
#             Seq<LoadedMod> enabled = mods.select(LoadedMod::enabled);
#             var mapping = enabled.asMap(m -> m.meta.internalName);
#             lastOrderedMods = resolveDependencies(enabled.map(m -> m.meta)).orderedKeys().map(mapping::get);
#         }
#         return lastOrderedMods;
#     }
# Frame: the lastOrderedMods cache (Array of mod
# names, or null when dirty), the mod list entries
# {name, internal_name, enabled, dependencies,
# soft_dependencies}, plus the keys/settings frame
# passed through to the already-ported N2665
# resolveDependencies function, called directly.
# The cache test is null, not emptiness: a cached
# empty Array is a hit. orderedKeys includes invalid
# entries, so a mod with a missing dependency still
# appears; a key absent from the mapping maps to
# null, like Java mapping::get. Between
# skipModLoading (497) and locateMod (610) in Java
# order.
static func source_mods_ordered_mods_state(last_ordered_mods: Variant, mods: Array, keys: Array, settings_enabled: Dictionary) -> Dictionary:
	if last_ordered_mods != null:
		return {"ordered_mods": last_ordered_mods, "last_ordered_mods": last_ordered_mods}
	var enabled: Array = []
	var mapping: Dictionary = {}
	for entry in mods:
		if entry.get("enabled", false):
			enabled.append(entry)
			mapping[entry.get("internal_name", "")] = entry.get("name")
	var resolved: Dictionary = source_mods_resolve_dependencies_state(enabled, keys, settings_enabled).get("result", {})
	var ordered: Array = []
	for key in resolved:
		ordered.append(mapping.get(key))
	return {"ordered_mods": ordered, "last_ordered_mods": ordered}


# Mods.locateMod(String) — Mods.java:610-612:
#     public LoadedMod locateMod(String name){
#         return mods.find(mod -> mod.enabled() && mod.name.equals(name));
#     }
# Frame: Seq.find with an enabled() predicate -- the
# frame resolves the find, enabled() included, and
# hands the found mod name (or null when no enabled
# mod matches) precomputed. locateMod differs from
# getMod ONLY by the enabled() predicate, which is
# already encoded in the frame result.
static func source_mods_locate_mod_state(found_name: Variant) -> Dictionary:
	return {"mod": found_name}


# Mods.buildFiles() (N2809, Mods.java:614-653):
# file/bundle descriptor frame. Mods arrive in
# orderedMods() order with root listings and walk
# paths precomputed; GD decides zipFolder, skips
# special folders and root files, computes tree
# paths with the exact Java substring offsets (an
# out-of-range offset is a StringIndexOutOfBounds
# error with the ops prefix kept), collects
# bundle*.properties files, fires FileTreeInitEvent,
# then walks the bundle parent chain loading each
# locale file, logging per-file failures and
# continuing. After locateMod (610), before
# downloadDependencies (768), Java order.
static func source_mods_build_files_state(mods: Array, special_folders: Array, bundle_chain: Array, reader_outcomes: Dictionary) -> Dictionary:
	var ops: Array = []
	var bundles: Dictionary = {}
	for mod in mods:
		var zip_folder: bool = not mod.get("file_is_directory", false) and mod.get("root_parent_present", false)
		var parent_name: Variant = mod.get("root_name") if zip_folder else null
		for file in mod.get("root_list", []):
			if file.get("is_directory", false) and not (file.get("name") in special_folders):
				for path in file.get("walk", []):
					var begin: int = 1 + String(mod.get("file_path", "")).length() if mod.get("file_is_directory", false) else (String(parent_name).length() + 1 if zip_folder else 0)
					if begin > String(path).length():
						return {"ops": ops, "bundles": bundles, "error": {"type": "StringIndexOutOfBoundsException", "begin": begin, "length": String(path).length()}}
					ops.append(["tree_add_file", String(path).substr(begin), path])
		if mod.get("bundles_exists", false):
			for file in mod.get("bundles_list", []):
				if String(file.get("name", "")).begins_with("bundle") and file.get("extension") == "properties":
					var bundle_name: String = file.get("name_without_extension")
					if not bundles.has(bundle_name):
						bundles[bundle_name] = []
					bundles[bundle_name].append(file.get("path"))
					ops.append(["bundles_add", bundle_name, file.get("path")])
	ops.append(["fire", "FileTreeInitEvent"])
	for bundle in bundle_chain:
		var locale_str: String = String(bundle.get("locale", ""))
		var locale: String = "bundle" + ("" if locale_str.is_empty() else "_" + locale_str)
		if not bundles.has(locale):
			bundles[locale] = []
		for path in bundles.get(locale, []):
			var outcome: Dictionary = reader_outcomes.get(path, {})
			if outcome.get("throws", false):
				ops.append(["log_err", "Error loading bundle: " + String(path) + "/" + locale, outcome.get("error")])
			else:
				ops.append(["properties_load", locale, path])
	return {"ops": ops, "bundles": bundles, "error": null}


# Mods.checkWarnings() (Mods.java:657-711, N2824):
# scripts error message only when scripts present
# and errored (hasErrored short-circuited by null);
# errored-content dialog when ANY mod has content
# errors, pane lists only enabled errored mods with
# a details-button descriptor per content; missing
# dependency check only for shouldBeEnabled mods
# with unmet dependencies. Dialog descriptor ops.
# After buildFiles (610), before downloadDependencies
# (768), Java order.
static func source_mods_check_warnings_state(scripts_present: bool, scripts_errored: bool, mods: Array) -> Dictionary:
	var ops: Array = []
	var scripts_errored_checked: bool = scripts_present
	if scripts_present and scripts_errored:
		ops.append(["show_error_message", "@mod.scripts.disable"])
	var any_errors: bool = false
	for mod in mods:
		if mod.get("has_content_errors", false):
			any_errors = true
	if any_errors:
		ops.append(["loadfrag_hide"])
		ops.append(["dialog_new"])
		ops.append(["set_fill_parent", true])
		ops.append(["cont_margin", 15])
		ops.append(["add", "@error.title"])
		ops.append(["row"])
		ops.append(["image", 300, 2, 2, 4, "scarlet"])
		ops.append(["row"])
		ops.append(["add", "@mod.errors"])
		ops.append(["row"])
		for mod in mods:
			if mod.get("enabled", false) and mod.get("has_content_errors", false):
				ops.append(["pane_mod", mod.get("name")])
				ops.append(["row"])
				ops.append(["pane_image", "accent"])
				ops.append(["row"])
				for content in mod.get("errored_content", []):
					ops.append(["add", content.get("source_file")])
					ops.append(["details_button", content.get("source_file"), content.get("error")])
					ops.append(["row"])
				ops.append(["row"])
		ops.append(["row"])
		ops.append(["button", "@ok", 300, 50])
		ops.append(["dialog_show"])
	var to_check: Array = []
	for mod in mods:
		if mod.get("should_be_enabled", false) and mod.get("has_unmet_dependencies", false):
			to_check.append(mod.get("name"))
	if not to_check.is_empty():
		ops.append(["loadfrag_hide"])
		ops.append(["check_dependencies", to_check.duplicate(), false])
	return {"ops": ops, "to_check": to_check, "scripts_errored_checked": scripts_errored_checked, "error_dialog_shown": any_errors}


# Mods.checkDependencies(Seq, boolean)
# (Mods.java:715-766, N2824): span soft ? 3 : 2;
# soft dep lines carry the bundle soft suffix
# (evaluated once per soft dep); download list is
# addUnique missing in order, download-all adds
# soft after missing; portrait row only when soft.
# Dialog descriptor ops, button actions computed.
static func source_mods_check_dependencies_state(mods: Array, soft: bool, portrait: bool, mods_name_text: String, soft_text: String) -> Dictionary:
	var span: int = 3 if soft else 2
	var ops: Array = [["dialog_new"], ["set_fill_parent", true], ["cont_margin", 15], ["add_colspan", "@mod.dependencies.error", span], ["row"], ["image_colspan", 300, span, 2, 4, "scarlet"], ["row"]]
	var soft_text_evaluated: int = 0
	for mod in mods:
		ops.append(["add", mods_name_text + " [accent]" + String(mod.get("display_name", ""))])
		ops.append(["row"])
		for dep in mod.get("missing_dependencies", []):
			ops.append(["add", "[lightgray] > []" + String(dep)])
			ops.append(["row"])
		if soft:
			for dep in mod.get("missing_soft_dependencies", []):
				soft_text_evaluated += 1
				ops.append(["add", "[lightgray] > []" + String(dep) + " [lightgray]" + soft_text])
				ops.append(["row"])
		ops.append(["row"])
	ops.append(["pane_fill_colspan", span])
	ops.append(["row"])
	ops.append(["button", "@cancel", 160, 50])
	ops.append(["button", "@mod.dependencies.downloadreq" if soft else "@mod.dependencies.download", 160, 50])
	var download: Array = []
	for mod in mods:
		for dep in mod.get("missing_dependencies", []):
			if not download.has(dep):
				download.append(dep)
	var download_all: Variant = null
	if soft:
		if portrait:
			ops.append(["portrait_row"])
		ops.append(["button", "@mod.dependencies.downloadall", 160, 50])
		download_all = download.duplicate()
		for mod in mods:
			for dep in mod.get("missing_soft_dependencies", []):
				if not download_all.has(dep):
					download_all.append(dep)
	ops.append(["dialog_show"])
	return {"ops": ops, "span": span, "download": download, "download_all": download_all, "portrait_checked": soft, "soft_text_evaluated": soft_text_evaluated}


# Mods.downloadDependencies(Seq) (N2754,
# Mods.java:768-775): Frame:
# remaining_after_import is what
# ui.mods.importDependencies left in the remaining
# copy; GD applies arc Seq.removeAll semantics
# (first occurrence per remaining entry) to derive
# success, sets requiresReload only when success is
# non-empty, and emits the status-display op with
# (remaining, success). Between locateMod (610) and
# reload (831) in Java order.
static func source_mods_download_dependencies_state(to_import: Array, remaining_after_import: Array) -> Dictionary:
	var remaining: Array = remaining_after_import.duplicate()
	var success: Array = to_import.duplicate()
	for entry in remaining:
		success.erase(entry)
	var ops: Array = [["import_dependencies", to_import.duplicate()], ["display_status", remaining.duplicate(), success.duplicate()]]
	return {"remaining": remaining, "success": success, "requires_reload": not success.is_empty(), "ops": ops}


# Mods.displayDependencyImportStatus(Seq, Seq)
# (Mods.java:778-829, N2824): success section
# before failure section, each only when non-empty;
# reload-exit text and hidden exit handler only
# when success non-empty (handler registered, not
# run); ok button and closeOnBack always. Dialog
# descriptor ops. After downloadDependencies (768),
# before reload (831), Java order.
static func source_mods_display_dependency_import_status_state(failed: Array, success: Array) -> Dictionary:
	var ops: Array = [["dialog_new"], ["set_fill_parent", true], ["cont_margin", 15], ["add", "@mod.dependencies.status", "accent"], ["row"], ["image", 300, 2, 4, "accent"], ["row"]]
	if not success.is_empty():
		ops.append(["add", "@mod.dependencies.success", "accent"])
		ops.append(["row"])
		for dep in success:
			ops.append(["add", "[accent] > []" + String(dep)])
			ops.append(["row"])
		ops.append(["row"])
	if not failed.is_empty():
		ops.append(["add", "@mod.dependencies.failure", "scarlet"])
		ops.append(["row"])
		for dep in failed:
			ops.append(["add", "[scarlet] > []" + String(dep)])
			ops.append(["row"])
	ops.append(["pane_fill"])
	ops.append(["row"])
	var hidden_handler_registered: bool = not success.is_empty()
	if hidden_handler_registered:
		ops.append(["image", 300, 2, 4, "accent"])
		ops.append(["row"])
		ops.append(["add", "@mods.reloadexit"])
		ops.append(["row"])
		ops.append(["hidden_handler", "Exiting to reload mods after dependency auto-import."])
	ops.append(["button", "@ok", 300, 50])
	ops.append(["close_on_back"])
	ops.append(["dialog_show"])
	return {"ops": ops, "hidden_handler_registered": hidden_handler_registered, "close_on_back": true}


# Mods.reload() (N2754, Mods.java:831-843): Frame:
# new_imports descriptors carry the
# post-updateDependencies dependency lists; GD emits
# one update op per import, removes imports with
# both lists empty, then either checks dependencies
# (hasSoft computed over the remaining imports only)
# or emits the reload-exit info op. Between
# downloadDependencies (768) and hasContentErrors
# (845) in Java order.
static func source_mods_reload_state(new_imports: Array) -> Dictionary:
	var ops: Array = []
	for entry in new_imports:
		ops.append(["update_dependencies", entry.get("name")])
	var remaining: Array = []
	var has_soft: bool = false
	for entry in new_imports:
		if entry.get("missing_dependencies", []).is_empty() and entry.get("soft_dependencies", []).is_empty():
			continue
		remaining.append(entry.get("name"))
		if not entry.get("soft_dependencies", []).is_empty():
			has_soft = true
	if not remaining.is_empty():
		ops.append(["check_dependencies", remaining.duplicate(), has_soft])
		return {"ops": ops, "remaining": remaining, "check_dependencies": true}
	ops.append(["show_info_on_hidden", "@mods.reloadexit", "Exiting to reload mods."])
	return {"ops": ops, "remaining": remaining, "check_dependencies": false}


# DataBundleLoader.unload() (N2754,
# DataBundleLoader.java:44-47): Frame:
# original_properties entries arrive in ObjectMap
# iteration order as {bundle, properties}
# descriptors; GD emits one restore op per entry
# with identity passthrough, then the clear op.
# DataBundleLoader is its own Java file; the
# function lives here with the rest of the mod
# package, after reload (831).
static func source_data_bundle_loader_unload_state(original_properties: Array) -> Dictionary:
	var ops: Array = []
	for entry in original_properties:
		ops.append(["set_properties", entry.get("bundle"), entry.get("properties")])
	ops.append(["clear"])
	return {"ops": ops, "cleared": true}

# Mods.hasContentErrors() — Mods.java:845-847:
#     public boolean hasContentErrors(){
#         return mods.contains(LoadedMod::hasContentErrors) || (scripts != null && scripts.hasErrored());
#     }
# Frame: scripts.hasErrored() is a separate ported
# method (C8-28 A5); the frame hands its boolean
# precomputed and does not wait for slice order. The
# scripts branch needs BOTH present and errored.
static func source_mods_has_content_errors_state(any_mod_has_errors: bool, scripts_present: bool, scripts_errored: bool) -> Dictionary:
	return {"has_content_errors": any_mod_has_errors or (scripts_present and scripts_errored)}


# Mods.handleContentError(Content, Throwable)
# (N2708, Mods.java:980-982):
#     public void handleContentError(Content content, Throwable error){
#         parser.markError(content, error);
#     }
# Frame: pure delegate -- GD preloads
# SourceContentParserState and calls its
# mark_error_content function; the parser field
# itself is not modeled. After hasContentErrors
# (845), before addParseListener (985), Java order.
const _content_parser_state := preload("res://src/game/SourceContentParserState.gd")

# Mods.loadScripts() (Mods.java:850-880, N2776):
# skipModCode returns before the try (finally does
# NOT run); per enabled mod with a scripts dir,
# setCurrentMod, single-script main else main.js,
# lazy createScripts once, run descriptor with
# posted Log.err branches, finally clear. After
# hasContentErrors (845), before handleContentError.
static func source_mods_load_scripts_state(skip_mod_code: bool, mods: Array, scripts_present: bool) -> Dictionary:
	if skip_mod_code:
		return {"ops": [], "scripts_present": scripts_present, "current_mod_cleared": false}
	var ops: Array = []
	var present := scripts_present
	for mod in mods:
		if not mod.get("scripts_exists", false):
			continue
		ops.append(["set_current_mod", mod.get("name", "")])
		var files: Array = mod.get("script_files", [])
		var main_name: String = files[0] if files.size() == 1 else "main.js"
		if mod.get("main_exists", false) and not mod.get("main_is_directory", false):
			if not present:
				ops.append(["create_scripts"])
				present = true
			ops.append(["run", mod.get("name", ""), main_name])
			if mod.get("run_throws", false):
				ops.append(["post_log_err", "Error loading main script " + main_name + " for mod " + str(mod.get("meta_name", "")) + "."])
				ops.append(["post_log_err_exception"])
		else:
			ops.append(["post_log_err", "No main.js found for mod " + str(mod.get("meta_name", "")) + "."])
	ops.append(["set_current_mod", null])
	return {"ops": ops, "scripts_present": present, "current_mod_cleared": true}


# Mods.loadContent() (Mods.java:883-978, N2856):
# file/class-map descriptor frame; orderedMods,
# content folders/files and parser outcomes are
# descriptors, callee legs are ops in Java order.
# Stem mods_load_content_all avoids the plain
# loadContent symbol. After loadScripts (850),
# before handleContentError (980) in Java order.
# LoadRun.compareTo is already owned by N2671 and
# is only applied here as the unordered sort key
# (mod name, then file name); the generic decl
# line is owned by N2816 (Mod.loadContent).
static func source_mods_load_content_all_state(ordered_mods: Array, content_types: Array, initial_last_added: Variant) -> Dictionary:
	var ops: Array = []
	var runs: Array = []
	var thrown: Variant = null
	var current_mod: Variant = null
	var last_added: Variant = initial_last_added
	ops.append(["ordered_mods", 1])
	for mod in ordered_mods:
		var hidden_checked: bool = mod.get("has_main", false)
		ops.append(["hidden_checked", mod.get("name"), hidden_checked])
		if hidden_checked and not mod.get("hidden", false):
			current_mod = mod.get("name")
			ops.append(["set_current_mod", current_mod])
			ops.append(["main_load_content", mod.get("name")])
			if mod.get("main_throws") != null:
				thrown = mod.get("main_throws")
				return {"ops": ops, "runs": runs, "thrown": thrown, "current_mod": current_mod}
	current_mod = null
	ops.append(["set_current_mod", null])
	ops.append(["ordered_mods", 2])
	for mod in ordered_mods:
		var unordered: Array = []
		var ordered: Dictionary = {}
		var content_order: Variant = mod.get("content_order")
		var order_set: Variant = null
		if content_order != null:
			order_set = []
			for entry in content_order:
				if entry not in order_set:
					order_set.append(entry)
		var root_exists: bool = mod.get("content_root_exists", false)
		ops.append(["content_root_exists", mod.get("name"), root_exists])
		if root_exists:
			for type_name in content_types:
				var lower: String = str(type_name).to_lower()
				var folder: String = lower + ("" if lower.ends_with("s") else "s")
				var files: Variant = mod.get("folders", {}).get(folder)
				ops.append(["folder_checked", mod.get("name"), folder, files != null])
				if files != null:
					for file in files:
						var kept: bool = file.get("extension") == "json" or file.get("extension") == "hjson"
						ops.append(["file_seen", mod.get("name"), folder, file.get("name"), file.get("extension"), kept])
						if not kept:
							continue
						var run: Dictionary = {"mod": mod, "type": type_name, "file": file}
						if order_set != null and file.get("name_without_extension") in order_set:
							ordered[file.get("name_without_extension")] = run
							ops.append(["ordered_put", mod.get("name"), type_name, file.get("name")])
						else:
							unordered.append(run)
							ops.append(["unordered_add", mod.get("name"), type_name, file.get("name")])
		if content_order != null:
			for content_name in content_order:
				var run: Variant = ordered.get(content_name)
				if run != null:
					runs.append(run)
					ops.append(["runs_add", mod.get("name"), run.get("type"), run.get("file").get("name"), "ordered"])
				else:
					ops.append(["log_warn", "Cannot find content defined in contentOrder: " + str(content_name)])
		var sorted_unordered: Array = []
		for run in unordered:
			var at: int = sorted_unordered.size()
			while at > 0 and str(run.get("file").get("name")) < str(sorted_unordered[at - 1].get("file").get("name")):
				at -= 1
			sorted_unordered.insert(at, run)
		for run in sorted_unordered:
			runs.append(run)
			ops.append(["runs_add", mod.get("name"), run.get("type"), run.get("file").get("name"), "unordered"])
	var out_runs: Array = []
	for run in runs:
		out_runs.append([run.get("mod").get("name"), run.get("type"), run.get("file").get("name")])
	for run in runs:
		var mod: Dictionary = run.get("mod")
		var file: Dictionary = run.get("file")
		var current: Variant = last_added
		ops.append(["get_last_added", current])
		ops.append(["read_string", file.get("name"), "UTF-8"])
		var failure: Variant = file.get("read_throws")
		if failure == null:
			ops.append(["parse", mod.get("name"), file.get("name_without_extension"), run.get("type")])
			failure = file.get("parse_throws")
		if file.has("last_added_after"):
			last_added = file.get("last_added_after")
		if failure == null:
			var shown: String
			if file.get("loaded_null", false):
				shown = "null"
			elif file.get("loaded_unlockable", false):
				shown = str(file.get("loaded_localized_name"))
			else:
				shown = str(file.get("loaded_text"))
			ops.append(["log_debug", "[" + str(mod.get("meta_name")) + "] Loaded '" + shown + "'."])
		else:
			ops.append(["get_last_added", last_added])
			if current != last_added and last_added != null:
				ops.append(["mark_error", last_added, mod.get("name"), file.get("name"), failure.get("type")])
			else:
				ops.append(["mark_error", "ErrorContent:new", mod.get("name"), file.get("name"), failure.get("type")])
	ops.append(["finish_parsing"])
	ops.append(["fire_event", "ModContentLoadEvent"])
	return {"ops": ops, "runs": out_runs, "thrown": thrown, "current_mod": current_mod}


static func source_mods_handle_content_error_state(content: Dictionary, error: Dictionary) -> Dictionary:
	return _content_parser_state.source_content_parser_mark_error_content_state(content, error)


# Mods.addParseListener(ParseListener) (N2684, Mods.java):
#     public void addParseListener(ParseListener hook){
#         parser.listeners.add(hook);
# Frame: listeners is the ContentParser listener sequence as descriptors; hook is the listener descriptor. GD duplicates and appends; the listener is only registered, never invoked.
static func source_mods_add_parse_listener_state(listeners: Array, hook: Variant) -> Dictionary:
	var updated: Array = listeners.duplicate()
	updated.append(hook)
	return {"listeners": updated}

# ModClassLoader.initialValue() (N2823,
# ModClassLoader.java:9-11): anonymous ThreadLocal
# override returning Boolean.FALSE. Before
# addChild (18), Java order.
static func source_mod_class_loader_initial_value_state() -> Dictionary:
	return {"result": false, "ops": []}

# ModClassLoader.addChild(ClassLoader) (N2684, ModClassLoader.java):
#     public void addChild(ClassLoader child){
#         children.add(child);
# Frame: children is the child loader sequence as descriptors; child is the loader descriptor. GD duplicates and appends; no class loading is modeled.
static func source_mod_class_loader_add_child_state(children: Array, child: Variant) -> Dictionary:
	var updated: Array = children.duplicate()
	updated.append(child)
	return {"children": updated}

# ModClassLoader.findClass(String) (N2823,
# ModClassLoader.java:23-48): descriptor frame --
# child loadClass is a callee-result. The inChild
# guard resets the flag and throws a fresh
# ClassNotFoundException; each child attempt sets
# the flag and the finally resets it on success
# and throw alike; the last child exception is
# rethrown, or a fresh one when there are no
# children. After addChild (18), Java order.
static func source_mod_class_loader_find_class_state(name: String, in_child: bool, children: Array) -> Dictionary:
	var ops: Array = []
	if in_child:
		ops.append(["set_in_child", false])
		return {"result": null, "ops": ops, "throws": true, "error_message": name, "error_token": null, "in_child_after": false}
	var last: Variant = null
	for child in children:
		ops.append(["set_in_child", true])
		ops.append(["load_class", child.get("token"), name])
		ops.append(["set_in_child", false])
		if child.get("throws"):
			last = child
		else:
			return {"result": child.get("load_result"), "ops": ops, "throws": false, "error_message": null, "error_token": null, "in_child_after": false}
	if last == null:
		return {"result": null, "ops": ops, "throws": true, "error_message": name, "error_token": null, "in_child_after": false}
	return {"result": null, "ops": ops, "throws": true, "error_message": last.get("error_message"), "error_token": last.get("token"), "in_child_after": false}

# ClassLoaderCloser.close(ClassLoader) (N2768,
# ClassLoaderCloser.java:8-12): close op only when
# the loader is a URLClassLoader; null and non-URL
# loaders are no-ops. Instanceof arrives precomputed
# in the loader descriptor; identity preserved.
# After ModClassLoader.addChild (mod classloader
# family; draft named no home -- deviation).
static func source_class_loader_closer_close_state(loader: Variant) -> Dictionary:
	if loader != null and loader.get("is_url_class_loader"):
		return {"ops": [["close", loader]]}
	return {"ops": []}

# Mods.getModStrings() — Mods.java:990-991:
#     public Seq<String> getModStrings(){
#         return mods.select(l -> !l.meta.hidden && l.enabled()).map(l -> l.name + ":" + l.meta.version);
#     }
# Frame: the mods list is precomputed -- each entry is
# a Dictionary {hidden, enabled, name, version}, with
# hidden read from meta.hidden, enabled from
# LoadedMod.enabled(), name from LoadedMod.name and
# version from meta.version. The GD function performs
# the same select (not hidden, and enabled) and the
# same name:version mapping, preserving list order.
static func source_mods_get_mod_strings_state(mods: Array) -> Dictionary:
	var mod_strings: Array = []
	for entry in mods:
		if not entry["hidden"] and entry["enabled"]:
			mod_strings.append(entry["name"] + ":" + entry["version"])
	return {"mod_strings": mod_strings}


# Mods.setEnabled(LoadedMod, boolean) (N2754,
# Mods.java:995-1003): Frame: enabled() is read
# through the LoadedMod.enabled sibling
# (contentErrors counts as enabled); on change GD
# builds the mod-<name>-enabled settings key, sets
# state before sorting, emits update ops for every
# mod, and delegates sortMods to its sibling with
# the target ordinal updated first. Between
# getModStrings (990) and getIncompatibility (1007)
# in Java order.
static func source_mods_set_enabled_state(mod_name: String, mod_state: String, enabled: bool, mods: Array) -> Dictionary:
	var currently_enabled: bool = source_loaded_mod_enabled_state(mod_state).get("enabled", false)
	if currently_enabled == enabled:
		return {"changed": false, "ops": [], "state": mod_state, "requires_reload": false, "sorted_mods": null}
	var new_state: String = "enabled" if enabled else "disabled"
	var ops: Array = [["put", "mod-" + mod_name + "-enabled", enabled]]
	var sort_input: Array = []
	for entry in mods:
		ops.append(["update_dependencies", entry.get("name")])
		var copy: Dictionary = entry.duplicate()
		if entry.get("name") == mod_name:
			copy["state_ordinal"] = 0 if enabled else 6
		sort_input.append(copy)
	var sorted_mods: Array = source_mods_sort_mods_state(sort_input).get("mods", [])
	return {"changed": true, "ops": ops, "state": new_state, "requires_reload": true, "sorted_mods": sorted_mods}

# Mods.getIncompatibility(Seq) (Mods.java:1007-1016):
#     public Seq<String> getIncompatibility(Seq<String> out){
#         Seq<String> mods = getModStrings();
#         Seq<String> result = mods.copy();
#         for(String mod : mods){
#             if(out.remove(mod)){
#                 result.remove(mod);
#             }
#         }
#         return result;
#     }
# Frame: getModStrings() arrives precomputed as `mods`; `out` arrives as a copy of the caller's Seq (Java mutates its out arg -- the mutation is NOT visible to the caller through the frame). GD copies both, removes each mod found in out from the result (first occurrence; the arc Seq.remove / GD Array.erase match), and returns the remainder.
static func source_mods_get_incompatibility_state(mods: Array, out: Array) -> Dictionary:
	var result: Array = mods.duplicate()
	var out_copy: Array = out.duplicate()
	for mod in mods:
		if out_copy.has(mod):
			out_copy.erase(mod)
			result.erase(mod)
	return {"incompatible": result}


# Mods.list() — Mods.java:1018-1020:
#     public Seq<LoadedMod> list(){
#         return mods;
#     }
# Frame: passthrough alias -- the frame hands the
# mods Seq as an Array and GD returns the same Array,
# preserving order. list() returns the live Seq, so
# the GD alias must not copy or sort.
static func source_mods_list_state(mods: Array) -> Dictionary:
	return {"mods": mods}


# Mods.eachClass(Cons) (N2754, Mods.java:1023-1025):
# Frame: mods arrive in orderedMods order; GD visits
# only non-null mains and delegates each visit to
# the same-slice contextRun sibling, stopping at the
# first wrapped throw with the visited prefix kept.
# Between list (1018) and eachEnabled (1028) in Java
# order.
static func source_mods_each_class_state(mods: Array) -> Dictionary:
	var visited: Array = []
	for entry in mods:
		if entry.get("main") == null:
			continue
		visited.append(entry.get("main"))
		var result: Dictionary = source_mods_context_run_state(String(entry.get("meta_name", "")), bool(entry.get("cons_throws", false)))
		if result.get("throws", false):
			return {"visited": visited, "throws": true, "message": result.get("message")}
	return {"visited": visited, "throws": false, "message": null}


# Mods.eachEnabled(Cons) (N2754,
# Mods.java:1028-1030): Frame: mods arrive in
# orderedMods order; GD filters through the
# LoadedMod.enabled sibling (enabled and
# contentErrors) preserving order. Between eachClass
# (1023) and contextRun (1032) in Java order.
static func source_mods_each_enabled_state(mods: Array) -> Dictionary:
	var visited: Array = []
	for entry in mods:
		if source_loaded_mod_enabled_state(String(entry.get("state", ""))).get("enabled", false):
			visited.append(entry.get("name"))
	return {"visited": visited}


# Mods.contextRun(LoadedMod, Runnable) (N2754,
# Mods.java:1032-1038): Frame: run outcome is a
# precomputed flag; GD builds the exact wrap message
# only on throw. Between eachEnabled (1028) and
# resolveDependencies (1059) in Java order.
static func source_mods_context_run_state(meta_name: String, run_throws: bool) -> Dictionary:
	if run_throws:
		return {"throws": true, "message": "Error loading mod " + meta_name}
	return {"throws": false, "message": null}

# Mods.findMeta(Fi) (N2809, Mods.java:1041-1056):
# file descriptor frame. GD probes metaFiles in
# order, breaking at the first existing child; no
# existing meta file returns null, but an EMPTY
# metaFiles list leaves metaFile null and the
# exists() check itself throws NullPointerException
# (bug-faithful). The read/Jval/fromJson chain
# results arrive precomputed; a null parsed meta
# throws on cleanup(). After contextRun (1032),
# before resolveDependencies (1059), Java order.
static func source_mods_find_meta_state(meta_files: Array, existing_children: Array, read_string: String, plain_text: String, parsed_meta: Variant, parse_throws: Variant) -> Dictionary:
	var ops: Array = []
	var found: Variant = null
	for name in meta_files:
		var exists: bool = name in existing_children
		ops.append(["child", name, exists])
		if exists:
			found = name
			break
	if meta_files.is_empty():
		return {"ops": ops, "meta": null, "error": {"type": "NullPointerException"}}
	if found == null:
		return {"ops": ops, "meta": null, "error": null}
	ops.append(["read_string", found])
	if parse_throws != null and parse_throws.get("stage") == "read":
		return {"ops": ops, "meta": null, "error": {"type": parse_throws.get("class_name"), "message": parse_throws.get("message")}}
	ops.append(["jval_read"])
	if parse_throws != null and parse_throws.get("stage") == "jval":
		return {"ops": ops, "meta": null, "error": {"type": parse_throws.get("class_name"), "message": parse_throws.get("message")}}
	ops.append(["to_string_plain"])
	ops.append(["from_json", "ModMeta", plain_text])
	if parse_throws != null and parse_throws.get("stage") == "from_json":
		return {"ops": ops, "meta": null, "error": {"type": parse_throws.get("class_name"), "message": parse_throws.get("message")}}
	if parsed_meta == null:
		return {"ops": ops, "meta": null, "error": {"type": "NullPointerException"}}
	ops.append(["cleanup"])
	return {"ops": ops, "meta": parsed_meta, "error": null}


# Mods.resolveDependencies(Seq) — Mods.java:1059-1087:
#     public OrderedMap<String, ModState> resolveDependencies(Seq<ModMeta> metas){
#         var context = new ModResolutionContext();
#         ...
#         for(var key : context.dependencies.keys()){
#             if(context.ordered.contains(key)){
#                 continue;
#             }
#             resolve(key, context);
#             context.visited.clear();
#         }
#         ...
#         result.putAll(context.invalid);
#         return result;
#     }
# Frame: the metas arrive precomputed as an Array of
# {internal_name, dependencies, soft_dependencies} dicts
# (ModMeta.dependencies / softDependencies are Seq<String>);
# the settings bools arrive precomputed as a Dictionary
# keyed by mod name (Java reads Core.settings.getBool(
# "mod-" + name + "-enabled", true) inside resolve(),
# default true); the top-level key order arrives
# precomputed as `keys` (Java iterates
# context.dependencies.keys(), arc ObjectMap hash order --
# not insertion order -- so the caller supplies the
# order). GD builds the ModResolutionContext itself and
# recurses through source_mods_resolve_state (this slice).
# The result is an ordered Dictionary: context.ordered
# names first (ModState.enabled), then context.invalid
# entries in putAll order (GD Dictionary assignment to
# an existing key keeps its insertion position, like
# arc OrderedMap.put).
static func source_mods_resolve_dependencies_state(metas: Array, keys: Array, settings_enabled: Dictionary) -> Dictionary:
	var dependencies: Dictionary = {}
	for meta in metas:
		var dep_list: Array = []
		for dep_name in meta.get("dependencies", []):
			dep_list.append({"name": dep_name, "required": true})
		for dep_name in meta.get("soft_dependencies", []):
			dep_list.append({"name": dep_name, "required": false})
		dependencies[meta.get("internal_name", "")] = dep_list
	var context: Dictionary = {"dependencies": dependencies, "ordered": [], "visited": [], "invalid": {}}
	for key in keys:
		if context["ordered"].has(key):
			continue
		var resolved: Dictionary = source_mods_resolve_state(key, context, settings_enabled)
		context = resolved.get("context", context)
		context["visited"] = []
	var result: Dictionary = {}
	for name in context["ordered"]:
		result[name] = "enabled"
	for name in context["invalid"]:
		result[name] = context["invalid"][name]
	return {"result": result}


# Mods.resolve(String, ModResolutionContext) — Mods.java:1089-1112:
#     private boolean resolve(String element, ModResolutionContext context){
#         context.visited.add(element);
#         for(final var dependency : context.dependencies.get(element)){
#             // Circular dependencies ?
#             if(context.visited.contains(dependency.name) && !context.ordered.contains(dependency.name)){
#                 context.invalid.put(dependency.name, ModState.circularDependencies);
#                 return false;
#             }else if(context.dependencies.containsKey(dependency.name)){
#                 if(((!context.ordered.contains(dependency.name) && !resolve(dependency.name, context)) || !Core.settings.getBool("mod-" + dependency.name + "-enabled", true)) && dependency.required){
#                     context.invalid.put(element, ModState.incompleteDependencies);
#                     return false;
#                 }
#             }else if(dependency.required){
#                 context.invalid.put(element, ModState.missingDependencies);
#                 return false;
#             }
#         }
#         if(!context.ordered.contains(element)){
#             context.ordered.add(element);
#         }
#         return true;
#     }
# Frame: the element and the ModResolutionContext arrive
# precomputed (dependencies map, ordered list, visited
# list, invalid map) plus the settings bools map. GD
# recurses itself and mirrors the Java short-circuit
# order exactly: !ordered is evaluated before the
# recursive resolve() call (captured as was_ordered),
# and the call happens only when the dependency is not
# already ordered. GD returns the boolean result
# together with the mutated context (memo in/out). A
# dependency name absent from the dependencies map is
# treated as an empty dependency list (unreachable in
# Java: resolve() is only called for keys and for names
# that passed the containsKey check).
static func source_mods_resolve_state(element: String, context: Dictionary, settings_enabled: Dictionary) -> Dictionary:
	var visited: Array = context.get("visited", [])
	if not visited.has(element):
		visited.append(element)
	context["visited"] = visited
	var dependencies: Dictionary = context.get("dependencies", {})
	var dep_list: Array = dependencies.get(element, [])
	for dependency in dep_list:
		var dep_name: String = dependency.get("name", "")
		var dep_required: bool = dependency.get("required", false)
		if visited.has(dep_name) and not context["ordered"].has(dep_name):
			context["invalid"][dep_name] = "circularDependencies"
			return {"result": false, "context": context}
		elif dependencies.has(dep_name):
			var was_ordered: bool = context["ordered"].has(dep_name)
			var recurse_ok := true
			if not was_ordered:
				var sub: Dictionary = source_mods_resolve_state(dep_name, context, settings_enabled)
				context = sub.get("context", context)
				recurse_ok = bool(sub.get("result", false))
			var enabled: bool = bool(settings_enabled.get(dep_name, true))
			if ((not was_ordered and not recurse_ok) or not enabled) and dep_required:
				context["invalid"][element] = "incompleteDependencies"
				return {"result": false, "context": context}
		elif dep_required:
			context["invalid"][element] = "missingDependencies"
			return {"result": false, "context": context}
	if not context["ordered"].has(element):
		context["ordered"].append(element)
	return {"result": true, "context": context}


# Mods.resolveRoot(Fi) (N2754, Mods.java:1114-1118):
# Frame: is_mac/is_zip and the fi.list() descriptors
# are precomputed; GD emits the mac .DS_Store delete
# op only for non-zip roots and applies the
# single-directory-child rule with identity
# passthrough. Between resolve (1089) and the Mod
# inner-class section in Java order.
static func source_mods_resolve_root_state(is_mac: bool, is_zip: bool, fi: Variant, files: Array) -> Dictionary:
	var ops: Array = []
	if is_mac and not is_zip:
		ops.append(["delete", ".DS_Store"])
	if files.size() == 1 and files[0].get("is_directory", false):
		return {"root": files[0].get("file"), "ops": ops}
	return {"root": fi, "ops": ops}

# Mods.loadMod(Fi,boolean,boolean) (N2857,
# Mods.java:1122-1252): descriptor file frame confirmed
# by main thread at numbering (precedent N2854/N2855).
# Source/meta/mods/env arrive as descriptors; zip,
# meta, classloader and settings legs are ops in Java
# order. Any throw deletes rootZip first when the
# source was not a directory, then rethrows.
static func source_mods_load_mod_state(source: Dictionary, overwrite: bool, initialize: bool, mods: Array, env: Dictionary) -> Dictionary:
	var ops: Array = []
	var settings: Dictionary = env.get("settings", {}).duplicate()
	var remaining: Array = mods.duplicate()
	var root_zip: Variant = null
	if not source.get("is_directory", false):
		root_zip = source.get("path")
		ops.append(["zip_fi", root_zip])
	var zip_path: String = str(source.get("root_path", source.get("path")))
	ops.append(["resolve_root", root_zip if root_zip != null else source.get("path"), zip_path])
	if source.get("resolve_throws") != null:
		if root_zip != null:
			ops.append(["root_zip_delete", root_zip])
		return {"ops": ops, "thrown": source.get("resolve_throws"), "loaded_mod": null, "mods_remaining": _mods_load_mod_names(remaining), "settings": settings}
	ops.append(["find_meta", zip_path])
	if source.get("find_meta_throws") != null:
		if root_zip != null:
			ops.append(["root_zip_delete", root_zip])
		return {"ops": ops, "thrown": source.get("find_meta_throws"), "loaded_mod": null, "mods_remaining": _mods_load_mod_names(remaining), "settings": settings}
	var meta: Variant = source.get("meta")
	if meta == null:
		ops.append(["log_warn", "Mod " + zip_path + " doesn't have a '[mod/plugin].[h]json' file, skipping."])
		if root_zip != null:
			ops.append(["root_zip_delete", root_zip])
		return {"ops": ops, "thrown": {"type": "ModLoadException", "message": "Invalid file: No mod.json found."}, "loaded_mod": null, "mods_remaining": _mods_load_mod_names(remaining), "settings": settings}
	if meta.get("name") == null:
		if root_zip != null:
			ops.append(["root_zip_delete", root_zip])
		return {"ops": ops, "thrown": {"type": "NullPointerException", "message": "meta.name is null"}, "loaded_mod": null, "mods_remaining": _mods_load_mod_names(remaining), "settings": settings}
	var meta_name: String = str(meta.get("name"))
	var camelized: String = meta_name.replace(" ", "")
	var main_class: String = camelized.to_lower() + "." + camelized + "Mod" if meta.get("main") == null else str(meta.get("main"))
	var base_name: String = meta_name.to_lower().replace(" ", "-")
	ops.append(["names", camelized, main_class, base_name])
	var other: Variant = null
	for m in remaining:
		if m.get("name") == base_name:
			other = m
			break
	ops.append(["find_other", base_name, other != null])
	if other != null:
		var steam_checked: bool = overwrite
		ops.append(["overwrite_gate", overwrite, steam_checked, other.get("has_steam_id", false) if steam_checked else null])
		if overwrite and not other.get("has_steam_id", false):
			if not env.get("android", false):
				ops.append(["close_loader", other.get("loader")])
			elif other.get("loader") != null:
				var cache_dir: String = str(env.get("cache_path", "")) + "/mods"
				ops.append(["delete_directory", cache_dir + "/" + str(other.get("file_name_without_extension"))])
			if other.get("root_is_zip", false):
				ops.append(["root_delete", other.get("root_path")])
			if other.get("file_is_directory", false):
				ops.append(["delete_directory", other.get("file_path")])
			else:
				ops.append(["delete_file", other.get("file_path")])
			remaining.erase(other)
			ops.append(["mods_remove", base_name])
		else:
			if root_zip != null:
				ops.append(["root_zip_delete", root_zip])
			return {"ops": ops, "thrown": {"type": "ModLoadException", "message": "A mod with the name '" + base_name + "' is already imported."}, "loaded_mod": null, "mods_remaining": _mods_load_mod_names(remaining), "settings": settings}
	var main_file: String = zip_path
	if env.get("android", false):
		main_file = main_file + "/classes.dex"
	else:
		for part in (main_class.replace(".", "/") + ".class").split("/", false):
			main_file = main_file + "/" + part
	ops.append(["main_file", main_file])
	var enabled_key: String = "mod-" + base_name + "-enabled"
	var gate: bool = true
	var exists_ok: bool = env.get("main_file_exists", false)
	var java_checked: bool = not exists_ok
	ops.append(["gate_leg", "exists_or_java", exists_ok or meta.get("java", false), java_checked])
	gate = exists_ok or meta.get("java", false)
	if gate:
		ops.append(["gate_leg", "not_skip_mod_loading", not env.get("skip_mod_loading", false), true])
		gate = not env.get("skip_mod_loading", false)
	if gate:
		var enabled: bool = settings.get(enabled_key, true)
		ops.append(["gate_leg", "settings_enabled", enabled, true])
		gate = enabled
	if gate:
		ops.append(["gate_leg", "version_at_least", env.get("version_at_least", true), true])
		gate = env.get("version_at_least", true)
	if gate:
		var major_ok: bool = int(meta.get("min_major", 0)) >= int(env.get("min_java_mod_game_version", 0))
		var headless_checked: bool = not major_ok
		var legacy_checked: bool = headless_checked and not env.get("headless", false)
		var leg: bool = major_ok or env.get("headless", false) or meta.get("legacy_compatible", false)
		ops.append(["gate_leg", "major_or_headless_or_legacy", leg, headless_checked, legacy_checked])
		gate = leg
	if gate:
		ops.append(["gate_leg", "not_blacklisted", not meta.get("blacklisted", false), true])
		gate = not meta.get("blacklisted", false)
	if gate:
		ops.append(["gate_leg", "not_skip_mod_code", not env.get("skip_mod_code", false), true])
		gate = not env.get("skip_mod_code", false)
	if gate:
		ops.append(["gate_leg", "initialize", initialize, true])
		gate = initialize
	var loader: Variant = null
	var main_mod: Variant = null
	if gate:
		if env.get("ios", false):
			if root_zip != null:
				ops.append(["root_zip_delete", root_zip])
			return {"ops": ops, "thrown": {"type": "ModLoadException", "message": "Java class mods are not supported on iOS."}, "loaded_mod": null, "mods_remaining": _mods_load_mod_names(remaining), "settings": settings}
		ops.append(["load_jar", source.get("path")])
		if env.get("load_jar_throws") != null:
			if root_zip != null:
				ops.append(["root_zip_delete", root_zip])
			return {"ops": ops, "thrown": env.get("load_jar_throws"), "loaded_mod": null, "mods_remaining": _mods_load_mod_names(remaining), "settings": settings}
		loader = env.get("loader", "loader:" + base_name)
		ops.append(["add_child_loader", loader])
		ops.append(["class_for_name", main_class, loader])
		if env.get("class_for_name_throws") != null:
			if root_zip != null:
				ops.append(["root_zip_delete", root_zip])
			return {"ops": ops, "thrown": env.get("class_for_name_throws"), "loaded_mod": null, "mods_remaining": _mods_load_mod_names(remaining), "settings": settings}
		var superclass_name: String = str(env.get("superclass_name", "mindustry.mod.Mod"))
		var superclass_checked: bool = superclass_name == "mindustry.mod.Plugin" or superclass_name == "mindustry.mod.Mod"
		ops.append(["superclass_check", superclass_name, superclass_checked, env.get("superclass_loader_same", true) if superclass_checked else null])
		if superclass_checked and not env.get("superclass_loader_same", true):
			if root_zip != null:
				ops.append(["root_zip_delete", root_zip])
			return {"ops": ops, "thrown": {"type": "ModLoadException", "message": "This mod/plugin has loaded Mindustry dependencies from its own class loader. You are incorrectly including Mindustry dependencies in the mod JAR - make sure Mindustry is declared as `compileOnly` in Gradle, and that the JAR is created with `runtimeClasspath`!"}, "loaded_mod": null, "mods_remaining": _mods_load_mod_names(remaining), "settings": settings}
		ops.append(["metas_put", main_class, meta_name])
		ops.append(["new_instance", main_class])
		if env.get("constructor_throws") != null:
			if root_zip != null:
				ops.append(["root_zip_delete", root_zip])
			return {"ops": ops, "thrown": env.get("constructor_throws"), "loaded_mod": null, "mods_remaining": _mods_load_mod_names(remaining), "settings": settings}
		main_mod = main_class
	var meta_hidden: bool = meta.get("hidden", false)
	if main_mod != null and env.get("main_is_plugin", false):
		meta_hidden = true
		ops.append(["plugin_hidden", true])
	var meta_version: Variant = meta.get("version")
	if meta_version != null:
		var line: int = str(meta_version).find("\n")
		if line != -1:
			meta_version = str(meta_version).substr(0, line)
		ops.append(["version_truncated", meta_version])
	if env.get("skip_mod_loading", false):
		settings[enabled_key] = false
		ops.append(["settings_put", enabled_key, false])
	if not env.get("headless", false) and settings.get(enabled_key, true):
		ops.append(["log_info", "Loading mod: " + meta_name])
	var loaded: Dictionary = {"file": source.get("path"), "root": zip_path, "main": main_mod, "loader": loader, "meta_name": meta_name, "meta_hidden": meta_hidden, "meta_version": meta_version, "base_name": base_name, "main_class": main_class}
	ops.append(["loaded_mod", base_name, main_mod, loader])
	return {"ops": ops, "thrown": null, "loaded_mod": loaded, "mods_remaining": _mods_load_mod_names(remaining), "settings": settings}


static func _mods_load_mod_names(mods: Array) -> Array:
	var names: Array = []
	for m in mods:
		names.append(m.get("name"))
	return names

# Mod.getConfigFolder() (Mod.java:11-12):
#     public Fi getConfigFolder(){
#         return Vars.mods.getConfigFolder(this);
#     }
# Frame: delegate into Vars.mods.getConfigFolder(this);
# Fi is a path String in the frame.
static func source_mod_get_config_folder_state(folder_path: String) -> Dictionary:
	return {"config_folder": folder_path}


# Mod.getConfig() (Mod.java:16-17):
#     public Fi getConfig(){
#         return Vars.mods.getConfig(this);
#     }
# Frame: delegate into Vars.mods.getConfig(this);
# Fi is a path String in the frame.
static func source_mod_get_config_state(config_path: String) -> Dictionary:
	return {"config": config_path}


# Mod.init() (N2816, Mod.java:21-23): empty lifecycle
# hook, called after all plugins have been created and
# commands have been registered. Base does nothing;
# subclasses override. Zero-param, ops always empty.
static func source_mod_init_state() -> Dictionary:
	return {"ops": []}


# Mod.loadContent() (N2816, Mod.java:26-28): empty
# clientside lifecycle hook; subclasses override to
# load content here. Zero-param, ops always empty.
static func source_mod_load_content_state() -> Dictionary:
	return {"ops": []}


# Mod.packSprites(MultiPacker) (N2816, Mod.java:31-33):
# empty hook called during sprite packing to allow
# adding custom textures. Base adds nothing and never
# touches the packer -- a null packer does not throw.
static func source_mod_pack_sprites_state(packer: Variant) -> Dictionary:
	return {"ops": [], "packer": packer}


# Mod.registerServerCommands(CommandHandler) (N2816,
# Mod.java:36-38): empty hook; base registers no server
# commands and never touches the handler -- a null
# handler does not throw.
static func source_mod_register_server_commands_state(handler: Variant) -> Dictionary:
	return {"ops": [], "handler": handler}


# Mod.registerClientCommands(CommandHandler) (N2816,
# Mod.java:41-43): empty hook; base registers no client
# commands and never touches the handler -- a null
# handler does not throw.
static func source_mod_register_client_commands_state(handler: Variant) -> Dictionary:
	return {"ops": [], "handler": handler}


# LoadedMod.isJava() — Mods.java:1293-1295:
#     public boolean isJava(){
#     return meta.java || main != null || meta.main != null;
# Frame: the meta.java flag and the null-ness of
# main and meta.main arrive precomputed; GD applies
# the three-way or.
static func source_loaded_mod_is_java_state(meta_java: bool, main_present: bool, meta_main_present: bool) -> Dictionary:
	return {"is_java": meta_java or main_present or meta_main_present}


# LoadedMod.getRepo() — Mods.java:1298-1300:
#     public String getRepo(){
#     return Core.settings.getString("mod-" + name + "-repo", meta.repo);
# Frame: the "mod-<name>-repo" settings lookup is
# precomputed; meta.repo is @Nullable, so both the
# stored value and the default are untyped and may
# be null.
static func source_loaded_mod_get_repo_state(stored_present: bool, stored_value, meta_repo) -> Dictionary:
	return {"repo": stored_value if stored_present else meta_repo}


# LoadedMod.setRepo(String) — Mods.java:1302-1304 (N2736):
# Frame: mod_name builds the key in GD; the settings
# write is one put descriptor. repo is untyped: Java
# allows a null String. After getRepo (1298), before
# enabled (1306) in Java order.
static func source_loaded_mod_set_repo_state(mod_name: String, repo: Variant) -> Dictionary:
	return {"settings_ops": [{"op": "put", "key": "mod-" + mod_name + "-repo", "value": repo}]}


# LoadedMod.enabled() — Mods.java:1306-1308:
#     public boolean enabled(){
#     return state == ModState.enabled || state == ModState.contentErrors;
# Frame: the state enum arrives as its name
# String; GD compares against the two enabling
# state names.
static func source_loaded_mod_enabled_state(state_name: String) -> Dictionary:
	return {"enabled": state_name == "enabled" or state_name == "contentErrors"}


# LoadedMod.shouldBeEnabled() — Mods.java:1310-1312:
#     public boolean shouldBeEnabled(){
#     return Core.settings.getBool("mod-" + name + "-enabled", true);
# Frame: the "mod-<name>-enabled" settings
# lookup is precomputed; the Java default is true.
static func source_loaded_mod_should_be_enabled_state(stored_present: bool, stored_value: bool) -> Dictionary:
	return {"should_be_enabled": stored_value if stored_present else true}


# LoadedMod.hasUnmetDependencies() — Mods.java:1314-1316:
#     public boolean hasUnmetDependencies(){
#     return !missingDependencies.isEmpty();
# Frame: only the size of the missingDependencies
# Seq arrives; GD applies the non-empty test.
static func source_loaded_mod_has_unmet_dependencies_state(missing_dependencies_size: int) -> Dictionary:
	return {"has_unmet_dependencies": missing_dependencies_size > 0}


# LoadedMod.hasContentErrors() — Mods.java:1318-1320:
#     public boolean hasContentErrors(){
#     return !erroredContent.isEmpty();
# Frame: only the size of the erroredContent
# ObjectSet arrives; GD applies the non-empty
# test. (Different method from Mods.hasContentErrors
# at Mods.java:845 -- the Mods-level one reads the
# whole mods list plus scripts.)
static func source_loaded_mod_has_content_errors_state(errored_content_size: int) -> Dictionary:
	return {"has_content_errors": errored_content_size > 0}


# Strict Integer.parseInt (java.lang.Integer), reproduced
# as a LOCAL helper for the Version.init parse below:
# an optional leading '-' or '+', at least one digit,
# digits only, and the value must fit int32 (a magnitude
# past 2147483647, or 2147483648 when negative, fails).
# Returns [parsed_ok, value]. This is NOT arc
# Strings.parseInt-with-default and NOT GDScript int()
# (which tolerates surrounding junk).
static func _java_parse_int(text: String) -> Array:
	if text.is_empty():
		return [false, 0]
	var negative: bool = false
	var limit: int = 2147483647
	var i: int = 0
	var first: String = text[0]
	if first == "-":
		negative = true
		limit = 2147483648
		i = 1
	elif first == "+":
		i = 1
	if i >= text.length():
		return [false, 0]
	var result: int = 0
	while i < text.length():
		var ch: String = text[i]
		if ch < "0" or ch > "9":
			return [false, 0]
		var digit: int = int(ch)
		if result > (limit - digit) / 10:
			return [false, 0]
		result = result * 10 + digit
		i += 1
	return [true, -result if negative else result]


# Version.init() build-string parse — Version.java:44-55:
#     if(map.get("build").contains(".")){
#         String[] split = map.get("build").split("\\.");
#         try{
#             build = Integer.parseInt(split[0]);
#             revision = Integer.parseInt(split[1]);
#         }catch(Throwable e){
#             e.printStackTrace();
#             build = -1;
#         }
#     }else{
#         build = Strings.canParseInt(map.get("build")) ? Integer.parseInt(map.get("build")) : -1;
#     }
# Reproduced as a LOCAL helper: the N2615 frame hands
# isSupported the game version as the raw build String
# (the version.properties build value, e.g. 140.1), and
# init() is the code that turns that String into the
# (build, revision) pair Version.isAtLeast(String)
# reads. init() itself is IO and is NOT ported; only
# this parse is reproduced. Java split drops trailing
# empty segments while GD split keeps them, but every
# divergence (a trailing dot, a lone dot, an empty
# middle segment) ends at a failed strict parse here,
# which is the same build = -1 outcome as the Java
# exception path; revision stays 0 whenever any part
# of the dotted parse fails.
static func _version_build_revision(build_string: String) -> Array:
	if build_string.contains("."):
		var split: PackedStringArray = build_string.split(".")
		var parsed_build: Array = _java_parse_int(split[0])
		var parsed_revision: Array = _java_parse_int(split[1]) if split.size() > 1 else [false, 0]
		if parsed_build[0] and parsed_revision[0]:
			return [parsed_build[1], parsed_revision[1]]
		return [-1, 0]
	var parsed: Array = _java_parse_int(build_string)
	if parsed[0]:
		return [parsed[1], 0]
	return [-1, 0]


# LoadedMod.isSupported() — Mods.java:1323-1329:
#     public boolean isSupported(){
#         //no unsupported mods on servers
#         if(headless) return true;
#
#         if(isOutdated() || isBlacklisted()) return false;
#
#         return Version.isAtLeast(meta.minGameVersion);
#     }
# Frame: headless (the Vars.headless static), the
# isOutdated() result (N2615 sibling below) and the
# isBlacklisted() result arrive precomputed, as do
# meta.minGameVersion (may be null) and the game
# version build String. The version comparison itself
# is NOT re-implemented: it delegates to the ported
# Version.isAtLeast(String) (N2552, itself a delegate
# into N2548), fed with the (build, revision) pair the
# Version.init parse above derives from the game
# version String. The callee guard (build <= 0 or a
# null/empty min version -> true) is inherited.
static func source_loaded_mod_is_supported_state(headless: bool, is_outdated: bool, is_blacklisted: bool, min_game_version, game_version: String) -> Dictionary:
	if headless:
		return {"is_supported": true}
	if is_outdated or is_blacklisted:
		return {"is_supported": false}
	var build_revision: Array = _version_build_revision(game_version)
	return {"is_supported": SourceVersionState.source_version_is_at_least_string_state(build_revision[0], build_revision[1], min_game_version)["is_at_least"]}


# LoadedMod.isBlacklisted() — Mods.java:1333-1335:
#     public boolean isBlacklisted(){
#     return meta.isBlacklisted();
# Frame: the two blacklistedMods contains-results
# arrive precomputed; GD delegates to the
# ModMeta.isBlacklisted() function in this same
# file and returns its envelope unchanged.
static func source_loaded_mod_is_blacklisted_state(contains_name: bool, contains_name_version: bool) -> Dictionary:
	return source_mod_meta_is_blacklisted_state(contains_name, contains_name_version)


# Vars.minModGameVersion (Vars.java:53) and
# Vars.minJavaModGameVersion (Vars.java:55), read by
# LoadedMod.isOutdated() through the static import of
# mindustry.Vars.* (Mods.java:31). The values are
# pinned by the N2615 proof against these consts.
const MIN_MOD_GAME_VERSION: int = 136
const MIN_JAVA_MOD_GAME_VERSION: int = 154


# LoadedMod.isOutdated() — Mods.java:1338-1339:
#     public boolean isOutdated(){
#         return getMinMajor() < (isJava() ? minJavaModGameVersion : minModGameVersion) && !meta.legacyCompatible;
#     }
# Frame: getMinMajor() (meta.getMinMajor()), isJava()
# and the meta.legacyCompatible field arrive
# precomputed; the two thresholds are the Vars
# constants above. GDScript ternary is the lazy form,
# same branch selection as the Java ternary.
static func source_loaded_mod_is_outdated_state(min_major: int, is_java: bool, legacy_compatible: bool) -> Dictionary:
	return {"is_outdated": min_major < (MIN_JAVA_MOD_GAME_VERSION if is_java else MIN_MOD_GAME_VERSION) and not legacy_compatible}


# LoadedMod.getMinMajor() — Mods.java:1342-1344:
#     public int getMinMajor(){
#     return meta.getMinMajor();
# Frame: the ModMeta.getMinMajor() result arrives
# precomputed; GD passes it through unchanged.
# (getMinMajor parses meta.minGameVersion -- that
# parse belongs to slot B6, a later slice, so the
# callee is NOT ported here.)
static func source_loaded_mod_get_min_major_state(min_major: int) -> Dictionary:
	return {"min_major": min_major}



# Mods.LoadedMod.dispose() (Mods.java:1347-1352,
# N2774): inner-class dispose; dispose + null only
# when iconTexture present, null is a no-op.
static func source_loaded_mod_dispose_state(icon_texture: Variant) -> Dictionary:
	if icon_texture == null:
		return {"icon_texture": null, "ops": [], "disposed": false}
	return {"icon_texture": null, "ops": [["icon_texture_dispose"]], "disposed": true}


# LoadedMod.getSteamID() — Mods.java:1355-1357:
#     public String getSteamID(){
#     return Core.settings.getString(name + "-steamid", null);
# Frame: the "<name>-steamid" settings lookup is
# precomputed; the Java default is null, so the
# stored value is untyped and may be null.
static func source_loaded_mod_get_steam_id_state(stored_present: bool, stored_value) -> Dictionary:
	return {"steam_id": stored_value if stored_present else null}


# LoadedMod.addSteamID(String) — Mods.java:1360-1362 (N2736):
# Frame: mod_name builds the key in GD; the settings
# write is one put descriptor. id is untyped: Java
# allows a null String. The key has no mod- prefix,
# unlike setRepo. After getSteamID (1355), before
# removeSteamID (1365) in Java order.
static func source_loaded_mod_add_steam_id_state(mod_name: String, id: Variant) -> Dictionary:
	return {"settings_ops": [{"op": "put", "key": mod_name + "-steamid", "value": id}]}


# LoadedMod.removeSteamID() — Mods.java:1365-1367 (N2736):
# Frame: mod_name builds the key in GD; the settings
# write is one remove descriptor with no value.
# After addSteamID (1360), before steamTitle (1370)
# in Java order.
static func source_loaded_mod_remove_steam_id_state(mod_name: String) -> Dictionary:
	return {"settings_ops": [{"op": "remove", "key": mod_name + "-steamid"}]}


# LoadedMod.steamTitle() — Mods.java:1370-1372:
#     public String steamTitle(){
#     return meta.name;
# Frame: meta.name arrives as-is; GD passes it
# through unchanged. (Precedent: Map.steamTitle,
# N2590.)
static func source_loaded_mod_steam_title_state(meta_name: String) -> Dictionary:
	return {"steam_title": meta_name}


# LoadedMod.steamDescription() — Mods.java:1375-1377:
#     public String steamDescription(){
#     return meta.description;
# Frame: meta.description is @Nullable, so the
# parameter is untyped and null passes through
# unchanged.
static func source_loaded_mod_steam_description_state(meta_description) -> Dictionary:
	return {"steam_description": meta_description}


# LoadedMod.steamTag() — Mods.java:1380-1382:
#     public String steamTag(){
#     return "mod";
# Frame: zero-param constant -- no frame input.
# (The tag is "mod", NOT "map" as in
# Map.steamTag, N2590.)
static func source_loaded_mod_steam_tag_state() -> Dictionary:
	return {"steam_tag": "mod"}


# LoadedMod.createSteamFolder(String) — Mods.java:1385-1387:
#     public Fi createSteamFolder(String id){
#     return file;
# Frame: the file Fi arrives as its path String.
# The id parameter is UNUSED by the Java body, so
# it is not a GD parameter at all.
static func source_loaded_mod_create_steam_folder_state(file_path: String) -> Dictionary:
	return {"steam_folder": file_path}


# LoadedMod.createSteamPreview(String) — Mods.java:1390-1392:
#     public Fi createSteamPreview(String id){
#     return file.child("preview.png");
# Frame: the file Fi arrives as its path String.
# The id parameter is UNUSED by the Java body, so
# it is not a GD parameter at all. The child join
# is a plain path append (no trailing-slash or
# empty-base edge is pinned -- arc Fi.child would
# normalize those, GD concat would not).
static func source_loaded_mod_create_steam_preview_state(file_path: String) -> Dictionary:
	return {"steam_preview": file_path + "/preview.png"}


# LoadedMod.prePublish() (N2757, Mods.java:1395-1407):
# Frame: two guards in Java order; the directory
# guard short-circuits before the preview check
# (preview_evaluated pins it). Error keys are
# descriptor ops. After createSteamPreview
# (Java 1390) in Java order.
static func source_loaded_mod_pre_publish_state(is_directory: bool, preview_exists: bool) -> Dictionary:
	if not is_directory:
		return {"result": false, "ops": [{"op": "show_error", "key": "@mod.folder.missing"}], "preview_evaluated": false}
	if not preview_exists:
		return {"result": false, "ops": [{"op": "show_error", "key": "@mod.preview.missing"}], "preview_evaluated": true}
	return {"result": true, "ops": [], "preview_evaluated": true}

# Vars.maxModSubtitleLength (Vars.java:177). The
# shortDescription frame receives max_len as an input;
# the proof passes this exact constant value.
const MAX_MOD_SUBTITLE_LENGTH: int = 40


# arc Strings.truncate(String, int, String) --
# arc-core/src/arc/util/Strings.java:92-94:
#     public static String truncate(String s, int length, String ellipsis){
#         return s.length() <= length ? s : s.substring(0, length) + ellipsis;
#     }
# Reproduced as a LOCAL helper (the callee is not
# ported as its own slice; precedent: the local
# semantic helpers of SourceVersionState.gd). Java
# length()/substring count UTF-16 code units while GD
# length()/substr count Unicode code points; the two
# agree on the BMP text this method truncates.
static func _strings_truncate(text: String, length: int, ellipsis: String) -> String:
	return text if text.length() <= length else text.substr(0, length) + ellipsis


# ModMeta.isBlacklisted() — Mods.java:1446-1448:
#     public boolean isBlacklisted(){
#     return blacklistedMods.contains(name) || blacklistedMods.contains(name + ":" + version);
# Frame: the two blacklistedMods contains-results
# arrive precomputed; GD applies the or. The
# blacklistedMods set is a static ObjectSet
# (Mods.java:36) and is never read from GD.
static func source_mod_meta_is_blacklisted_state(contains_name: bool, contains_name_version: bool) -> Dictionary:
	return {"is_blacklisted": contains_name or contains_name_version}


# ModMeta.shortDescription() — Mods.java:1450-1451:
#     public String shortDescription(){
#         return Strings.truncate(subtitle == null ? (description == null || description.length() > maxModSubtitleLength ? "" : description) : subtitle, maxModSubtitleLength, "...");
#     }
# Frame: the subtitle and description fields arrive
# as-is (either may be null -- the parameters are
# untyped so null passes through and stays distinct
# from the empty string), and max_len is
# maxModSubtitleLength. Branch order is the Java
# ternary order: a non-null subtitle wins outright; a
# null subtitle falls back to the description only
# when it is non-null and NOT longer than max_len,
# else the empty string; the chosen string then goes
# through truncate (a no-op on the fallback branch,
# where the length is already within max_len).
static func source_mod_meta_short_description_state(subtitle, description, max_len: int) -> Dictionary:
	var base: String = ""
	if subtitle != null:
		base = subtitle
	elif description != null and description.length() <= max_len:
		base = description
	return {"short_description": _strings_truncate(base, max_len, "...")}

# arc Strings.stripColors (N2626, C8-28 SLOT-B5):
# Strings.java:190-213 + parseColorMarkup
# (arc Strings.java:228-256), frame decided in
# C8-25 7.1 -- the same helper as SourceMapState
# and SourceAdministrationState (one copy per
# home, per the C8-28 SLOT-B5 draft). Scans one
# char at a time; on "[" tries to parse a color
# tag after it: "#" + 1-8 hex digits + "]" is
# stripped; "[[" is an escape (keeps ONE "[" and
# re-examines the second "[" as a new tag); "[]"
# (pop) is stripped; a known color name + "]" is
# stripped only when the name is in the
# arc-default Colors table (Colors.java:55-103
# reset(): 38 UPPER names plus the lowercase
# no-underscore copy of each); an unknown name
# keeps the whole "[name]" literally; a "["
# at the end of the string is kept.
# Colors.get is an exact map lookup, so the
# match is case-sensitive. LIMIT: color names
# registered by mods at runtime (outside the
# arc-default table) are out of frame (C8-25 7.1).
const _STRIP_COLOR_NAMES := {
	"CLEAR": true, "BLACK": true, "WHITE": true, "LIGHT_GRAY": true, "GRAY": true, "DARK_GRAY": true, "LIGHT_GREY": true, "GREY": true, "DARK_GREY": true, "BLUE": true, "NAVY": true, "ROYAL": true, "SLATE": true, "SKY": true, "CYAN": true, "TEAL": true, "GREEN": true, "ACID": true, "LIME": true, "FOREST": true, "OLIVE": true, "YELLOW": true, "GOLD": true, "GOLDENROD": true, "ORANGE": true, "BROWN": true, "TAN": true, "BRICK": true, "RED": true, "SCARLET": true, "CRIMSON": true, "CORAL": true, "SALMON": true, "PINK": true, "MAGENTA": true, "PURPLE": true, "VIOLET": true, "MAROON": true,
	"clear": true, "black": true, "white": true, "lightgray": true, "gray": true, "darkgray": true, "lightgrey": true, "grey": true, "darkgrey": true, "blue": true, "navy": true, "royal": true, "slate": true, "sky": true, "cyan": true, "teal": true, "green": true, "acid": true, "lime": true, "forest": true, "olive": true, "yellow": true, "gold": true, "goldenrod": true, "orange": true, "brown": true, "tan": true, "brick": true, "red": true, "scarlet": true, "crimson": true, "coral": true, "salmon": true, "pink": true, "magenta": true, "purple": true, "violet": true, "maroon": true,
}


static func _is_hex_digit(ch: String) -> bool:
	return (ch >= "0" and ch <= "9") or (ch >= "a" and ch <= "f") or (ch >= "A" and ch <= "F")


static func _parse_color_markup(text: String, start: int) -> int:
	if start >= text.length():
		return -1
	var first: String = text.substr(start, 1)
	if first == "#":
		var j := start + 1
		while j < text.length():
			var ch: String = text.substr(j, 1)
			if ch == "]":
				if j < start + 2 or j > start + 9:
					break
				return j - start
			if not _is_hex_digit(ch):
				break
			j += 1
		return -1
	if first == "[":
		return -2
	if first == "]":
		return 0
	var j := start + 1
	while j < text.length():
		var ch: String = text.substr(j, 1)
		if ch != "]":
			j += 1
			continue
		if not _STRIP_COLOR_NAMES.has(text.substr(start, j - start)):
			return -1
		return j - start
	return -1


static func _strip_colors(text: String) -> String:
	var out := ""
	var i := 0
	while i < text.length():
		var c: String = text.substr(i, 1)
		if c == "[":
			var length := _parse_color_markup(text, i + 1)
			if length >= 0:
				i += length + 2
			else:
				out += c
				i += 1
		else:
			out += c
			i += 1
	return out


# ModMeta.cleanup() (Mods.java:1455-1464):
#     public void cleanup(){
#         if(name != null) name = Strings.stripColors(name);
#         if(displayName != null) displayName = Strings.stripColors(displayName);
#         if(displayName == null) displayName = name;
#         if(version == null) version = "0";
#         if(author != null) author = Strings.stripColors(author);
#         if(description != null) description = Strings.stripColors(description);
#         if(subtitle != null) subtitle = Strings.stripColors(subtitle).replace("\n", "");
#         if(name != null) internalName = name.toLowerCase(Locale.ROOT).replace(" ", "-");
#     }
# Frame: the six nullable text fields arrive as-is (Variant so null stays distinct from ""); GD strips colors with the per-home _strip_colors helper (the N2626 copy), applies the displayName fallback and the "0" version default in Java order, and returns the cleaned dict. VOID in Java -- GD returns the 7 mutated fields (the draft's "8 fields" counts the 8 assignment statements; displayName is assigned twice, in two branches). toLowerCase(Locale.ROOT) is ASCII-lower for mod names; GD to_lower() matches on ASCII input.
static func source_mod_meta_cleanup_state(name, display_name, version, author, description, subtitle) -> Dictionary:
	var clean_name = name if name == null else _strip_colors(name)
	var clean_display = display_name if display_name == null else _strip_colors(display_name)
	if clean_display == null:
		clean_display = clean_name
	var clean_version: String = "0" if version == null else str(version)
	var clean_author = author if author == null else _strip_colors(author)
	var clean_description = description if description == null else _strip_colors(description)
	var clean_subtitle = subtitle if subtitle == null else _strip_colors(subtitle).replace("\n", "")
	var internal_name = null
	if clean_name != null:
		internal_name = str(clean_name).to_lower().replace(" ", "-")
	return {"name": clean_name, "display_name": clean_display, "version": clean_version, "author": clean_author, "description": clean_description, "subtitle": clean_subtitle, "internal_name": internal_name}

# ModMeta.getMinMajor() (N2627, Mods.java:1466-1470):
#     public int getMinMajor(){
#         String ver = minGameVersion == null ? "0" : minGameVersion;
#         int dot = ver.indexOf(".");
#         return dot != -1 ? Strings.parseInt(ver.substring(0, dot), 0) : Strings.parseInt(ver, 0);
#     }
# The frame carries minGameVersion as-is (null or String). Fifth of
# the six N2627 bundled methods, after shortDescription (1450) in
# Java order.
# TRAP (parseInt, not to_int): arc Strings.parseInt returns the
# default 0 for ANY string that is not a pure integer (with an
# optional sign), while GD to_int() reads a numeric prefix ("12a"
# -> 12). The GD port validates the whole head with is_valid_int()
# first -- is_valid_int() was checked against arc Strings.parseInt
# (arc-core Strings.java:506-515) in a headless Godot run: it
# accepts an optional sign and digits only, and rejects "", "abc",
# "12a", "8.1" and " 8" exactly like arc. The head is the part
# before the first dot, or the whole version when there is no dot.
static func source_mod_meta_get_min_major_state(min_game_version: Variant) -> Dictionary:
	var ver: String = "0" if min_game_version == null else str(min_game_version)
	var dot: int = ver.find(".")
	var head: String = ver.substr(0, dot) if dot != -1 else ver
	return {"min_major": int(head) if head.is_valid_int() else 0}

# ModListing.toString() (N2627, ModListing.java:11-24):
#     public String toString(){
#         return "ModListing{" +
#         "repo='" + repo + '\'' +
#         ", name='" + name + '\'' +
#         ", internalName='" + internalName + '\'' +
#         ", author='" + author + '\'' +
#         ", lastUpdated='" + lastUpdated + '\'' +
#         ", description='" + description + '\'' +
#         ", minGameVersion='" + minGameVersion + '\'' +
#         ", hasScripts=" + hasScripts +
#         ", hasJava=" + hasJava +
#         ", stars=" + stars +
#         '}';
#     }
# A pure concatenation of the ten toString fields in Java order
# (repo/name/internalName/author/lastUpdated/description/
# minGameVersion + hasScripts/hasJava + stars); the other ModListing
# fields (iosCompatible, legacyCompatible, contentTypes) are NOT in
# the Java body and are never read here. Sixth of the six N2627
# bundled methods, after getMinMajor in the Mods family file.
# TRAP (bools as "true"/"false"): Java prints booleans as
# "true"/"false"; GD str(bool) does the same -- the proof pins the
# exact full string (the Map.toString N2595 precedent).
static func source_mod_listing_to_string_state(repo: String, name: String, internal_name: String, author: String, last_updated: String, description: String, min_game_version: String, has_scripts: bool, has_java: bool, stars: int) -> Dictionary:
	return {"to_string": "ModListing{repo='" + repo + "', name='" + name + "', internalName='" + internal_name + "', author='" + author + "', lastUpdated='" + last_updated + "', description='" + description + "', minGameVersion='" + min_game_version + "', hasScripts=" + str(has_scripts).to_lower() + ", hasJava=" + str(has_java).to_lower() + ", stars=" + str(stars) + "}"}

# Mods.LoadedMod.toString() (N2644, Mods.java:1410-1415):
#     public String toString(){
#         return "LoadedMod{" +
#         "file=" + file +
#         ", root=" + root +
#         ", name='" + name + '\'' +
#         '}';
#     }
# Frame: Fi file/root arrive precomputed as their path
# Strings; name is the internal lower-case dash name
# (Mods.java:1280, meta.name lower-cased with spaces
# replaced by "-"). First of the two Mods toStrings, in
# Java order (LoadedMod 1410 before ModMeta 1473).
static func source_loaded_mod_to_string_state(file_path: String, root_path: String, name: String) -> Dictionary:
	return {"to_string": "LoadedMod{file=" + file_path + ", root=" + root_path + ", name='" + name + "'}"}

# Mods.ModMeta.toString() (N2644, Mods.java:1473-1491):
#     public String toString(){
#         return "ModMeta{" +
#         "name='" + name + '\'' +
#         ", minGameVersion='" + minGameVersion + '\'' +
#         ", displayName='" + displayName + '\'' +
#         ", author='" + author + '\'' +
#         ", description='" + description + '\'' +
#         ", subtitle='" + subtitle + '\'' +
#         ", version='" + version + '\'' +
#         ", main='" + main + '\'' +
#         ", repo='" + repo + '\'' +
#         ", dependencies=" + dependencies +
#         ", softDependencies=" + softDependencies +
#         ", hidden=" + hidden +
#         ", java=" + java +
#         ", texturescale=" + texturescale +
#         ", pregenerated=" + pregenerated +
#         '}';
#     }
# Frame: the nine String fields arrive as-is (any may be
# null -- untyped so null passes through; Java concat prints
# null as "null" but GD str(null) is "<null>" (verified
# headless 2026-12-09), so each field gets an explicit null
# ternary); dependencies/softDependencies arrive precomputed
# as their Java Seq toString text; texturescale arrives
# preformatted as Java Float.toString text (GD str(1.0) is
# "1" but Java prints "1.0"). Bools print "true"/"false" on
# both sides (the ModListing.toString N2627 precedent).
# Second of the two Mods toStrings, after LoadedMod in Java order.
static func source_mod_meta_to_string_state(name, min_game_version, display_name, author, description, subtitle, version, main, repo, dependencies_text: String, soft_dependencies_text: String, hidden: bool, java: bool, texturescale_text: String, pregenerated: bool) -> Dictionary:
	return {"to_string": "ModMeta{name='" + ("null" if name == null else str(name)) + "', minGameVersion='" + ("null" if min_game_version == null else str(min_game_version)) + "', displayName='" + ("null" if display_name == null else str(display_name)) + "', author='" + ("null" if author == null else str(author)) + "', description='" + ("null" if description == null else str(description)) + "', subtitle='" + ("null" if subtitle == null else str(subtitle)) + "', version='" + ("null" if version == null else str(version)) + "', main='" + ("null" if main == null else str(main)) + "', repo='" + ("null" if repo == null else str(repo)) + "', dependencies=" + dependencies_text + ", softDependencies=" + soft_dependencies_text + ", hidden=" + str(hidden).to_lower() + ", java=" + str(java).to_lower() + ", texturescale=" + texturescale_text + ", pregenerated=" + str(pregenerated).to_lower() + "}"}

# Mods.LoadRun.compareTo(LoadRun) (N2671, Mods.java:908-912):
#     public int compareTo(LoadRun l){
#         int mod = this.mod.name.compareTo(l.mod.name);
#         if(mod != 0) return mod;
#         return this.file.name().compareTo(l.file.name());
#     }
# Inner class LoadRun (Mods.java:896). Frame: the four name
# strings precomputed. GD implements Java String.compareTo
# exactly via the helper below -- GD String comparison
# operators do not return the Java int. Appended at the end
# of the Mods family in this file.
static func _java_string_compare_to(a: String, b: String) -> int:
	var limit: int = mini(a.length(), b.length())
	for i in limit:
		var diff: int = a.unicode_at(i) - b.unicode_at(i)
		if diff != 0:
			return diff
	return a.length() - b.length()

static func source_mods_load_run_compare_to_state(mod_name: String, file_name: String, other_mod_name: String, other_file_name: String) -> Dictionary:
	var mod: int = _java_string_compare_to(mod_name, other_mod_name)
	if mod != 0:
		return {"compare_to": mod}
	return {"compare_to": _java_string_compare_to(file_name, other_file_name)}
