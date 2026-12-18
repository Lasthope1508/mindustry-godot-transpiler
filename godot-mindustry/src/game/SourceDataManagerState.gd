extends RefCounted
class_name SourceDataManagerState

const source_data_asset_state := preload("res://src/game/SourceDataAssetState.gd")

# DataManager reload family (N2758, batch C8-56,
# research C8-37 SLOT-B1 -- Tier B). The six
# functions below sit in Java order before
# rebuildOrderedAssets (228): reloadContent (24),
# reloadPatches (165), reloadImages (174),
# reloadImages(Seq) (181), reloadAudio (187),
# unload (215). Frame: patcher/packer/soundLoader
# descriptor ops in Java order, list identity
# passthrough, identity checks pinned with is_same,
# rebuildOrderedAssets delegated to the N2723
# sibling below.

# DataManager.reloadContent(boolean) (N2758,
# DataManager.java:24-30): unapply then apply with
# the reloadArrays flag, then rebuild. Frame:
# patches/content are the getPatches()/getContent()
# lists precomputed; types feeds the sibling.
static func source_data_manager_reload_content_state(reload_arrays: bool, patches: Array, content: Array, types: Array) -> Dictionary:
	var rebuilt: Dictionary = source_data_manager_rebuild_ordered_assets_state(types)
	return {"ops": [["patcher_unapply", reload_arrays], ["patcher_apply", patches, content, reload_arrays], ["rebuild_ordered_assets"]], "ordered_assets": rebuilt.get("ordered_assets"), "ordered_external_assets": rebuilt.get("ordered_external_assets")}

# DataManager.regenerateContentSprites(boolean)
# (N2858, DataManager.java:32-163): pack icons for
# patcher-added unlockable content whose generated
# images are missing. Frame: file/Pixmap descriptor
# (main thread confirmed at numbering, Pixmap-frame
# precedent N2761). added_content descriptors
# {name, is_unlockable, has_asset, hash,
# create_icons_ops, load_icon_throws, load_throws};
# create_icons_ops are the saver calls createIcons
# makes in order: ["add", type, name, width,
# write_png_throws], ["has", name],
# ["has_type", type, name], ["get", name],
# ["get_region", name], ["throw", descriptor] --
# a throw aborts the remaining ops of that content
# and is caught as Log.err(e). The anon MultiPacker
# overrides add/has/has/get/get are evidence only,
# no separate credit. images descriptors {name,
# path, pixmap_throws}; isGenerated and the parent
# hash segment are computed in GD. regionPrefix is
# "dp-" (DataImagePacker.java:22).
static func source_data_manager_regenerate_content_sprites_state(force_pack: bool, added_content: Array, images: Array, headless: bool) -> Dictionary:
	var ops: Array = [["get_added_content"]]
	if added_content.is_empty():
		if force_pack:
			ops.append(["reload_images"])
		return {"ops": ops, "packed": 0, "images": images, "content_to_pack": [], "early_return": true}
	var content_to_pack: Array = []
	for content in added_content:
		if content.get("is_unlockable", false) and content.get("has_asset", false):
			content_to_pack.append(content)
	var existing_hashes: Array = []
	var hashes: Dictionary = {}
	for content in content_to_pack:
		var hash_value := str(content.get("hash", ""))
		hashes[str(content.get("name", ""))] = hash_value
		if not existing_hashes.has(hash_value):
			existing_hashes.append(hash_value)
	ops.append(["get_images"])
	var images_with_hashes: Array = []
	var kept_images: Array = []
	for image in images:
		var path := str(image.get("path", ""))
		if path.begins_with("generated/"):
			var segments := path.split("/")
			var parent_name := str(segments[segments.size() - 2]) if segments.size() >= 2 else ""
			if not images_with_hashes.has(parent_name):
				images_with_hashes.append(parent_name)
			if existing_hashes.has(parent_name):
				kept_images.append(image)
			else:
				ops.append(["remove_image", path])
		else:
			kept_images.append(image)
	images = kept_images
	var remaining_content: Array = []
	for content in content_to_pack:
		if images_with_hashes.has(hashes.get(str(content.get("name", "")))):
			ops.append(["skip_content", str(content.get("name", ""))])
		else:
			remaining_content.append(content)
	content_to_pack = remaining_content
	var image_map: Dictionary = {}
	for image in images:
		image_map["dp-" + str(image.get("name", ""))] = image
	var packed := 0
	var image_pixmaps: Dictionary = {}
	var pixmap_order: Array = []
	for content in content_to_pack:
		var content_name := str(content.get("name", ""))
		var current_hash := str(hashes.get(content_name, ""))
		ops.append(["current_content", content_name, current_hash])
		for saver_op in content.get("create_icons_ops", []):
			var kind := str(saver_op[0])
			if kind == "throw":
				ops.append(["log_err", saver_op[1]])
				break
			elif kind == "add":
				var add_name := str(saver_op[2])
				var width := int(saver_op[3])
				if width > 2000:
					ops.append(["log_err", "Failed to pack image " + add_name, {"type": "java.lang.IllegalArgumentException", "message": "Max image size exceeded"}])
				elif saver_op.size() > 4 and saver_op[4] != null:
					ops.append(["log_err", "Failed to pack image " + add_name, saver_op[4]])
				else:
					var stripped := add_name.substr(3) if add_name.begins_with("dp-") else add_name
					var new_path := "generated/" + current_hash + "/" + stripped + ".png"
					ops.append(["pack_image", str(saver_op[1]), stripped, new_path])
					images.append({"name": stripped, "path": new_path})
					packed += 1
			elif kind == "has":
				ops.append(["saver_has", str(saver_op[1]), image_map.has(str(saver_op[1]))])
			elif kind == "has_type":
				ops.append(["saver_has", str(saver_op[2]), image_map.has(str(saver_op[2]))])
			elif kind == "get" or kind == "get_region":
				var get_name := str(saver_op[1])
				if image_pixmaps.has(get_name):
					ops.append(["saver_get", get_name, image_pixmaps[get_name]])
				elif not image_map.has(get_name):
					ops.append(["saver_get", get_name, "error"])
				else:
					var image: Dictionary = image_map[get_name]
					if image.get("pixmap_throws", null) != null:
						ops.append(["log_err", "Failed loading image: " + str(image.get("path", "")), image.get("pixmap_throws")])
						image_pixmaps[get_name] = "error"
						pixmap_order.append(get_name)
						ops.append(["saver_get", get_name, "error"])
					else:
						image_pixmaps[get_name] = "pixmap:" + get_name
						pixmap_order.append(get_name)
						ops.append(["saver_get", get_name, "pixmap:" + get_name])
	for key in pixmap_order:
		ops.append(["dispose_pixmap", key, image_pixmaps[key]])
	ops.append(["dispose_error"])
	if packed > 0 or force_pack:
		ops.append(["reload_images"])
		if not headless:
			for cont in content_to_pack:
				var cont_name := str(cont.get("name", ""))
				if cont.get("load_icon_throws", null) != null:
					ops.append(["log_err", "Failed to load icons for " + cont_name, cont.get("load_icon_throws")])
				else:
					ops.append(["load_icon", cont_name])
					if cont.get("load_throws", null) != null:
						ops.append(["log_err", "Failed to load icons for " + cont_name, cont.get("load_throws")])
					else:
						ops.append(["load", cont_name])
	var content_names: Array = []
	for content in content_to_pack:
		content_names.append(str(content.get("name", "")))
	return {"ops": ops, "packed": packed, "images": images, "content_to_pack": content_names, "early_return": false}


# DataManager.reloadPatches(Seq<PatchAsset>)
# (N2758, DataManager.java:165-172): a patches list
# that is not the current getPatches() list is
# copied in with set first; apply always receives
# the patches param. Frame: current_patches is the
# getPatches() list precomputed; the set copy keeps
# the elements but not the param identity.
static func source_data_manager_reload_patches_state(patches: Array, current_patches: Array, content: Array, types: Array) -> Dictionary:
	var ops: Array = []
	var set_applied: bool = not is_same(patches, current_patches)
	var effective: Array = current_patches
	if set_applied:
		effective = patches.duplicate()
		ops.append(["set_patches", patches])
	ops.append(["patcher_unapply"])
	ops.append(["patcher_apply", patches, content])
	ops.append(["rebuild_ordered_assets"])
	var rebuilt: Dictionary = source_data_manager_rebuild_ordered_assets_state(types)
	return {"ops": ops, "set_applied": set_applied, "current_patches": effective, "ordered_assets": rebuilt.get("ordered_assets"), "ordered_external_assets": rebuilt.get("ordered_external_assets")}


# DataManager.reloadImages() (N2758,
# DataManager.java:174-179): packer unload then
# pack the getImages() list, then rebuild.
static func source_data_manager_reload_images_state(images: Array, types: Array) -> Dictionary:
	var rebuilt: Dictionary = source_data_manager_rebuild_ordered_assets_state(types)
	return {"ops": [["packer_unload"], ["packer_pack", images], ["rebuild_ordered_assets"]], "ordered_assets": rebuilt.get("ordered_assets"), "ordered_external_assets": rebuilt.get("ordered_external_assets")}


# DataManager.reloadImages(Seq<ImageAsset>)
# (N2758, DataManager.java:181-185): a images list
# that is not the current getImages() list is
# copied in with set first, then the no-arg
# reloadImages() sibling above runs over the
# effective list.
static func source_data_manager_reload_images_list_state(images: Array, current_images: Array, types: Array) -> Dictionary:
	var ops: Array = []
	var set_applied: bool = not is_same(images, current_images)
	var effective: Array = current_images
	if set_applied:
		effective = images.duplicate()
		ops.append(["set_images", images])
	var reloaded: Dictionary = source_data_manager_reload_images_state(effective, types)
	ops.append_array(reloaded.get("ops"))
	return {"ops": ops, "set_applied": set_applied, "current_images": effective, "ordered_assets": reloaded.get("ordered_assets"), "ordered_external_assets": reloaded.get("ordered_external_assets")}


# DataManager.reloadAudio() (N2758,
# DataManager.java:187-192): soundLoader unload
# then load sounds/music, then rebuild.
static func source_data_manager_reload_audio_state(sounds: Array, music: Array, types: Array) -> Dictionary:
	var rebuilt: Dictionary = source_data_manager_rebuild_ordered_assets_state(types)
	return {"ops": [["sound_loader_unload"], ["sound_loader_load", sounds, music], ["rebuild_ordered_assets"]], "ordered_assets": rebuilt.get("ordered_assets"), "ordered_external_assets": rebuilt.get("ordered_external_assets")}


# DataManager.load(Seq<DataAsset>) (N2772,
# DataManager.java:194-213): unload first, empty
# early-return, group assets by type in GD, sound
# load always, bundle/packer only when not headless,
# patcher apply, rebuild ordered lists by type
# ordinal (patch, content, bundle, image, sound,
# music; external excludes embedded patch/content).
static func source_data_manager_load_state(new_assets: Array, headless: bool) -> Dictionary:
	var ops: Array = [["unload"]]
	if new_assets.is_empty():
		return {"ops": ops, "grouped": {}, "ordered_assets": [], "ordered_external_assets": [], "early_return": true}
	var grouped: Dictionary = {}
	for asset in new_assets:
		var type_name := str(asset.get("type", ""))
		if not grouped.has(type_name):
			grouped[type_name] = []
		grouped[type_name].append(str(asset.get("name", "")))
	ops.append(["sound_loader_load", grouped.get("sound", []), grouped.get("music", [])])
	if not headless:
		ops.append(["bundle_loader_load", grouped.get("bundle", [])])
		ops.append(["packer_pack", grouped.get("image", [])])
	ops.append(["patcher_apply", grouped.get("patch", []), grouped.get("content", [])])
	var ordered_assets: Array = []
	var ordered_external_assets: Array = []
	for type_name in ["patch", "content", "bundle", "image", "sound", "music"]:
		if grouped.has(type_name):
			ordered_assets.append_array(grouped[type_name])
			if type_name != "patch" and type_name != "content":
				ordered_external_assets.append_array(grouped[type_name])
	ops.append(["rebuild_ordered_assets"])
	return {"ops": ops, "grouped": grouped, "ordered_assets": ordered_assets, "ordered_external_assets": ordered_external_assets, "early_return": false}


# DataManager.unload() (N2758,
# DataManager.java:215-226): patcher unapply,
# bundle/packer unload only when not headless,
# soundLoader unload, then all three lists cleared
# in place (identity kept).
static func source_data_manager_unload_state(headless: bool, assets: Array, ordered_assets: Array, ordered_external_assets: Array) -> Dictionary:
	var ops: Array = [["patcher_unapply"]]
	if not headless:
		ops.append(["bundle_loader_unload"])
		ops.append(["packer_unload"])
	ops.append(["sound_loader_unload"])
	assets.clear()
	ordered_assets.clear()
	ordered_external_assets.clear()
	ops.append(["clear_assets"])
	ops.append(["clear_ordered_assets"])
	ops.append(["clear_ordered_external_assets"])
	return {"ops": ops, "assets": assets, "ordered_assets": ordered_assets, "ordered_external_assets": ordered_external_assets}


# DataManager.rebuildOrderedAssets() (N2723,
# DataManager.java:228-237): clears both ordered lists,
# then walks DataAssetType.all in ordinal order,
# appending each type seq to orderedAssets and, for
# non-embedded types only, to orderedExternalAssets.
# Frame: one descriptor per type in ordinal order,
# {embedded, has_seq, assets}; has_seq false models
# assets.get(type) returning null. Before
# getMissingAssets (240) in Java order.
static func source_data_manager_rebuild_ordered_assets_state(types: Array) -> Dictionary:
	var ordered_assets: Array = []
	var ordered_external_assets: Array = []
	for type_entry in types:
		if type_entry.get("has_seq"):
			ordered_assets.append_array(type_entry.get("assets"))
			if not type_entry.get("embedded"):
				ordered_external_assets.append_array(type_entry.get("assets"))
	return {"ordered_assets": ordered_assets, "ordered_external_assets": ordered_external_assets}


# DataManager.getMissingAssets() (N2684, DataManager.java):
#     public Seq<DataAsset> getMissingAssets(){
#         return orderedExternalAssets.select(d -> !d.isCached());
# Frame: ordered_external_assets carries each asset name plus the three isCached predicate inputs; GD calls the already-ported N2651 DataAsset.isCached function per asset and selects the uncached names in order.
static func source_data_manager_get_missing_assets_state(ordered_external_assets: Array) -> Dictionary:
	var missing: Array = []
	for asset in ordered_external_assets:
		var cached: Dictionary = source_data_asset_state.source_data_asset_is_cached_state(asset.get("override_cache_file_present", false), asset.get("string_hash_present", false), asset.get("asset_cache_has_hash", false))
		if not cached.get("is_cached", false):
			missing.append(asset.get("name"))
	return {"missing_assets": missing}

# DataManager asset queries (N2614, batch
# C8-27 SLOT-A4 -- Tier A; N2619, batch
# C8-28 SLOT-A4 -- Tier A). The file holds the
# fourteen accessors of DataManager.java:247-307
# in Java order: getAllAssets (247), hasAssetPath
# (251), hasAssetName (255), hasAssetNameOrPath
# (259), hasExternalAssets (264),
# getAllExternalAssets (269), isPatched (273),
# getAssets (277), getImages (285), getPatches
# (289), getMusic (293), getSounds (297),
# getBundles (301), getContent (305). The N2614
# hasAsset* block was moved to its Java position
# during N2619 verification (was at the end of
# the file). Frame: the frame supplies the assets
# of the requested type as Arrays already read --
# the GD functions only pass them through, apply
# the size/contains predicates, or delegate to
# getAssets.

# DataManager.getAllAssets() (DataManager.java:247-249):
#     public Seq<DataAsset> getAllAssets(){
#         return orderedAssets;
# The full asset list, passed through unchanged.
static func source_data_manager_get_all_assets_state(ordered_assets: Array) -> Dictionary:
	return {"assets": ordered_assets}

# DataManager.hasAssetPath(DataAssetType, String) (DataManager.java:251-252):
#     public boolean hasAssetPath(DataAssetType type, String path){
#         return getAssets(type).contains(a -> a.path.equals(path));
#     }
# True when any asset of the type has exactly
# this path.
static func source_data_manager_has_asset_path_state(asset_paths: Array, path: String) -> Dictionary:
	return {"has": asset_paths.has(path)}

# DataManager.hasAssetName(DataAssetType, String) (DataManager.java:255-256):
#     public boolean hasAssetName(DataAssetType type, String name){
#         return getAssets(type).contains(a -> a.name.equals(name));
#     }
# True when any asset of the type has exactly
# this name.
static func source_data_manager_has_asset_name_state(asset_names: Array, name: String) -> Dictionary:
	return {"has": asset_names.has(name)}

# DataManager.hasAssetNameOrPath(DataAssetType, String, String) (DataManager.java:259-260):
#     public boolean hasAssetNameOrPath(DataAssetType type, String name, String path){
#         return getAssets(type).contains(a -> a.name.equals(name) || a.path.equals(path));
#     }
# True when any asset matches by name or by
# path. The per-asset disjunction distributes
# over the contains, so testing the name list
# and the path list separately is equivalent.
static func source_data_manager_has_asset_name_or_path_state(asset_names: Array, asset_paths: Array, name: String, path: String) -> Dictionary:
	return {"has": asset_names.has(name) or asset_paths.has(path)}

# DataManager.hasExternalAssets() (DataManager.java:264-266):
#     public boolean hasExternalAssets(){
#         return orderedExternalAssets.size > 0;
# True when at least one external asset is loaded.
static func source_data_manager_has_external_assets_state(ordered_external_assets_size: int) -> Dictionary:
	return {"has_external_assets": ordered_external_assets_size > 0}

# DataManager.getAllExternalAssets() (DataManager.java:269-271):
#     public Seq<DataAsset> getAllExternalAssets(){
#         return orderedExternalAssets;
# The external assets, passed through unchanged.
static func source_data_manager_get_all_external_assets_state(ordered_external_assets: Array) -> Dictionary:
	return {"external_assets": ordered_external_assets}

# DataManager.isPatched(Object) (DataManager.java:273-275):
#     public boolean isPatched(Object content){
#         return patcher.isPatched(content);
# Frame: the patcher verdict is precomputed;
# the GD function only returns it.
static func source_data_manager_is_patched_state(patched: bool) -> Dictionary:
	return {"is_patched": patched}

# DataManager.getAssets(DataAssetType) (DataManager.java:277-279):
#     public <T extends DataAsset> Seq<T> getAssets(DataAssetType type){
#         return assets.get(type, Seq::new).as();
# A type absent from the map yields an empty
# Seq, never null -- the frame passes an empty
# Array in that case. Callee of getImages,
# getPatches, getMusic, getSounds, getBundles,
# getContent below.
static func source_data_manager_get_assets_state(type_assets: Array) -> Dictionary:
	return {"assets": type_assets}

# DataManager.clearGeneratedImages() (N2684, DataManager.java):
#     public void clearGeneratedImages(){
#         getImages().removeAll(ImageAsset::isGenerated);
# Frame: type_assets is the image asset list as name/path descriptors; GD delegates to the already-ported getImages and calls the already-ported N2631 ImageAsset.isGenerated per image, keeping the non-generated names.
static func source_data_manager_clear_generated_images_state(type_assets: Array) -> Dictionary:
	var images: Array = source_data_manager_get_images_state(type_assets).get("assets", [])
	var kept: Array = []
	for image in images:
		var generated: Dictionary = source_data_asset_state.source_image_asset_is_generated_state(image.get("path", ""))
		if not generated.get("is_generated", false):
			kept.append(image.get("name"))
	return {"images": kept}

# DataManager.getImages() (DataManager.java:285-287):
#     public Seq<ImageAsset> getImages(){
#         return getAssets(DataAssetType.image);
# Delegates to getAssets above.
static func source_data_manager_get_images_state(type_assets: Array) -> Dictionary:
	return source_data_manager_get_assets_state(type_assets)

# DataManager.getPatches() (DataManager.java:289-291):
#     public Seq<PatchAsset> getPatches(){
#         return getAssets(DataAssetType.patch);
# Delegates to getAssets above.
static func source_data_manager_get_patches_state(type_assets: Array) -> Dictionary:
	return source_data_manager_get_assets_state(type_assets)

# DataManager.getMusic() (DataManager.java:293-295):
#     public Seq<MusicAsset> getMusic(){
#         return getAssets(DataAssetType.music);
# Delegates to getAssets above.
static func source_data_manager_get_music_state(type_assets: Array) -> Dictionary:
	return source_data_manager_get_assets_state(type_assets)

# DataManager.getSounds() (DataManager.java:297-299):
#     public Seq<SoundAsset> getSounds(){
#         return getAssets(DataAssetType.sound);
# Delegates to getAssets above.
static func source_data_manager_get_sounds_state(type_assets: Array) -> Dictionary:
	return source_data_manager_get_assets_state(type_assets)

# DataManager.getBundles() (DataManager.java:301-303):
#     public Seq<BundleAsset> getBundles(){
#         return getAssets(DataAssetType.bundle);
# Delegates to getAssets above.
static func source_data_manager_get_bundles_state(type_assets: Array) -> Dictionary:
	return source_data_manager_get_assets_state(type_assets)

# DataManager.getContent() (DataManager.java:305-307):
#     public Seq<ContentAsset> getContent(){
#         return getAssets(DataAssetType.content);
# Delegates to getAssets above.
static func source_data_manager_get_content_state(type_assets: Array) -> Dictionary:
	return source_data_manager_get_assets_state(type_assets)

# DataImagePacker.pack(Seq<ImageAsset>) (N2841,
# DataImagePacker.java:27-169): Pixmap descriptor
# frame confirmed by main thread at numbering
# (precedents N2761/N2773/N2801/N2812). Image
# descriptors carry name/path/generated/cache_file
# plus PNG size-probe fields (header/type/width/
# height/size_error) and pixmap/pack error
# descriptors; packer/atlas/reserve are descriptor
# values, no live Pixmap/Texture is ported. Task
# bodies run in supplied order (executor/await are
# ops). The patchAtlas null-check line is owned by
# N2775 and not re-claimed in the register.
static func source_data_image_packer_pack_state(context: Dictionary) -> Dictionary:
	var ops: Array = []
	var logs: Array = []
	var patch_atlas: Variant = context.get("patch_atlas")
	var unload_called: bool = false
	if patch_atlas != null:
		unload_called = true
		ops.append(["unload"])
		patch_atlas = null
	var images: Array = context.get("images", [])
	if images.is_empty():
		return {"ops": ops, "logs": logs, "patch_atlas": patch_atlas, "unload_called": unload_called, "early_return": true, "thrown": null, "total_sum_area": 0, "max_size": 0, "target_power": 0, "target_size": 0, "any_env": false, "env_checked": 0, "to_pack": [], "size_results": [], "pack_results": [], "failed_env": false, "filter": null, "env_regions": [], "atlas_textures_added": [], "atlas_region_map_added": {}}
	ops.append(["time_mark"])
	var total_sum_area: int = 0
	var max_size: int = 0
	var size_results: Array = []
	for image in images:
		ops.append(["submit_size_task", image.get("name")])
		var res: Dictionary = {"name": image.get("name"), "outcome": "ignored", "header_checked": false, "type_checked": false, "width_checked": false, "height_checked": false}
		if image.get("cache_file") != null and not image.get("size_error", false):
			res["header_checked"] = true
			if image.get("header_ok", false):
				res["type_checked"] = true
				if image.get("type_ok", false):
					var w: int = int(image.get("width", 0))
					var h: int = int(image.get("height", 0))
					res["width_checked"] = true
					var bad: bool = w <= 0
					if not bad:
						res["height_checked"] = true
						bad = h <= 0
					if not bad:
						total_sum_area = wrapi(total_sum_area + wrapi(w * h, -2147483648, 2147483648), -2147483648, 2147483648)
						max_size = maxi(max_size, maxi(w, h))
						res["outcome"] = "counted"
		size_results.append(res)
	ops.append(["await_all", "size_tasks"])
	var scaled: int = int(sqrt(float(total_sum_area)) * 1.35)
	var target_power: int = 1
	if scaled != 0:
		var v: int = scaled - 1
		v = v | (v >> 1)
		v = v | (v >> 2)
		v = v | (v >> 4)
		v = v | (v >> 8)
		v = v | (v >> 16)
		target_power = v + 1
	var cap: int = mini(4096, int(context.get("max_texture_size", 2048)))
	var target_size: int = maxi(mini(maxi(target_power, max_size), cap), 128)
	ops.append(["new_packer", target_size, target_size, 2, true])
	var any_env: bool = false
	var env_checked: int = 0
	for image in images:
		env_checked += 1
		if str(image.get("path", "")).contains("blocks/environment/"):
			any_env = true
			break
	var reserve: Variant = context.get("env_reserve")
	ops.append(["atlas_find", "data-patch-reserved-env"])
	var env_packer: Variant = null
	if any_env:
		if reserve == null:
			return {"ops": ops, "logs": logs, "patch_atlas": patch_atlas, "unload_called": unload_called, "early_return": false, "thrown": "NullPointerException", "total_sum_area": total_sum_area, "max_size": max_size, "target_power": target_power, "target_size": target_size, "any_env": any_env, "env_checked": env_checked, "to_pack": [], "size_results": size_results, "pack_results": [], "failed_env": false, "filter": null, "env_regions": [], "atlas_textures_added": [], "atlas_region_map_added": {}}
		env_packer = {"width": int(reserve.get("width", 0)), "height": int(reserve.get("height", 0)), "padding": 2, "duplicate_border": true}
		ops.append(["new_env_packer", env_packer.get("width"), env_packer.get("height"), 2, true])
	var to_pack: Array = []
	var pending: Array = []
	var generated_names: Array = []
	for image in images:
		if image.get("generated", false):
			if not generated_names.has(image.get("name")):
				generated_names.append(image.get("name"))
			to_pack.append(image)
		else:
			pending.append(image)
	for image in pending:
		if not generated_names.has(image.get("name")):
			to_pack.append(image)
	var failed_env: bool = false
	var pack_results: Array = []
	var main_packed: Array = []
	var env_packed: Array = []
	for image in to_pack:
		ops.append(["submit_pack_task", image.get("name")])
		var pres: Dictionary = {"name": image.get("name"), "outcome": "skipped_no_cache", "env_path_checked": false, "disposed": false}
		if image.get("cache_file") != null:
			var err: Variant = image.get("pixmap_error")
			var region_name: String = "dp-" + str(image.get("name"))
			pres["region_name"] = region_name
			if err == null:
				var is_env: bool = false
				if any_env:
					pres["env_path_checked"] = true
					is_env = str(image.get("path", "")).contains("blocks/environment/")
				var pack_err: Variant = image.get("pack_error")
				if is_env:
					if failed_env:
						pres["outcome"] = "env_skipped_failed"
						pres["disposed"] = true
						ops.append(["dispose_pixmap", region_name])
					elif pack_err != null:
						err = pack_err
					else:
						env_packed.append(region_name)
						pres["outcome"] = "env_packed"
						pres["disposed"] = true
						ops.append(["env_pack", region_name])
						ops.append(["dispose_pixmap", region_name])
				else:
					if pack_err != null:
						err = pack_err
					else:
						main_packed.append(region_name)
						pres["outcome"] = "packed"
						pres["disposed"] = true
						ops.append(["pack", region_name])
						ops.append(["dispose_pixmap", region_name])
			if err != null:
				if err.get("kind") == "arc_runtime" and err.get("message") == null:
					return {"ops": ops, "logs": logs, "patch_atlas": patch_atlas, "unload_called": unload_called, "early_return": false, "thrown": "NullPointerException", "total_sum_area": total_sum_area, "max_size": max_size, "target_power": target_power, "target_size": target_size, "any_env": any_env, "env_checked": env_checked, "to_pack": to_pack.map(func(i): return i.get("name")), "size_results": size_results, "pack_results": pack_results, "failed_env": failed_env, "filter": null, "env_regions": [], "atlas_textures_added": [], "atlas_region_map_added": {}}
				if err.get("kind") == "arc_runtime" and str(err.get("message", "")).contains("one page"):
					failed_env = true
					pres["outcome"] = "failed_one_page"
				else:
					logs.append(["err", "Invalid patch image: " + str(image.get("path", "")), err.get("message")])
					pres["outcome"] = "logged_error"
		pack_results.append(pres)
	ops.append(["await_all", "tasks"])
	if env_packer != null and failed_env:
		logs.append(["warn", "[Patch Atlas] Unable to fit all environment images into a " + str(env_packer.get("width")) + "x" + str(env_packer.get("height")) + " page. Reduce the size or number of images."])
	var linear: bool = context.get("linear_setting", not context.get("mobile", false))
	var filter_name: String = "linear" if linear else "nearest"
	var patch_regions: Array = []
	var patch_region_map: Dictionary = {}
	for n in main_packed:
		patch_regions.append({"name": n})
		patch_region_map[n] = {"name": n}
	patch_atlas = {"textures": context.get("patch_textures", ["patch_texture"]), "regions": patch_regions, "region_map": patch_region_map}
	ops.append(["generate_texture_atlas", filter_name, filter_name, false])
	var env_regions: Array = []
	var env_pages: Array = context.get("env_pages", [])
	if env_packer != null and env_pages.size() > 0:
		var page: Dictionary = env_pages[0]
		ops.append(["draw_reserve", page.get("pixmap"), int(reserve.get("x", 0)), int(reserve.get("y", 0))])
		for rect_name in page.get("added_rects", []):
			var rect: Dictionary = page.get("rects", {}).get(rect_name, {})
			var region: Dictionary = {"texture": reserve.get("texture"), "x": int(rect.get("x", 0.0)) + int(reserve.get("x", 0)), "y": int(rect.get("y", 0.0)) + int(reserve.get("y", 0)), "width": int(rect.get("width", 0.0)), "height": int(rect.get("height", 0.0)), "name": rect_name, "offset_x": rect.get("offset_x", 0), "offset_y": int(int(rect.get("original_height", 0)) - rect.get("height", 0.0) - rect.get("offset_y", 0.0)), "original_width": rect.get("original_width", 0), "original_height": rect.get("original_height", 0)}
			if rect.get("splits") != null:
				region["splits"] = rect.get("splits")
				region["pads"] = rect.get("pads")
			env_regions.append(region)
			patch_regions.append(region)
			patch_region_map[rect_name] = region
	ops.append(["print_stats", env_packer != null])
	ops.append(["force_dispose_packer"])
	if env_packer != null:
		ops.append(["force_dispose_env_packer"])
	ops.append(["atlas_add_textures", patch_atlas.get("textures")])
	ops.append(["atlas_put_region_map", patch_region_map.keys()])
	logs.append(["debug", "[Patch Atlas] Time to pack: @ms", context.get("elapsed_ms", 0)])
	return {"ops": ops, "logs": logs, "patch_atlas": patch_atlas, "unload_called": unload_called, "early_return": false, "thrown": null, "total_sum_area": total_sum_area, "max_size": max_size, "target_power": target_power, "target_size": target_size, "any_env": any_env, "env_checked": env_checked, "to_pack": to_pack.map(func(i): return i.get("name")), "generated_names": generated_names, "size_results": size_results, "pack_results": pack_results, "main_packed": main_packed, "env_packed": env_packed, "failed_env": failed_env, "filter": filter_name, "env_packer": env_packer, "env_regions": env_regions, "atlas_textures_added": patch_atlas.get("textures"), "atlas_region_map_added": patch_region_map}


# DataImagePacker.unload() (N2775,
# DataImagePacker.java:171-183): null patchAtlas
# is a no-op; a present atlas descriptor
# {textures, regions, region_map} yields removed
# textures/region names in visited order, a
# pruned region_map copy (input not mutated), a
# dispose descriptor and patch_atlas nulled. Live
# Seq remove-while-iterating semantics are not
# ported; the descriptor end-state is pinned. The
# generic decl line is owned by N2754/N2758 and
# not re-quoted in the register.
static func source_data_image_packer_unload_state(patch_atlas: Variant) -> Dictionary:
	if patch_atlas == null:
		return {"patch_atlas": null, "removed_textures": [], "removed_regions": [], "region_map": {}, "ops": []}
	var removed_regions: Array = []
	var region_map: Dictionary = patch_atlas.get("region_map", {}).duplicate()
	for region in patch_atlas.get("regions", []):
		var region_name: Variant = region.get("name")
		removed_regions.append(region_name)
		region_map.erase(region_name)
	return {"patch_atlas": null, "removed_textures": patch_atlas.get("textures", []).duplicate(), "removed_regions": removed_regions, "region_map": region_map, "ops": [["dispose_patch_atlas"]]}

# DataImagePacker.printStats(PixmapPacker,
# PixmapPacker) (N2842, DataImagePacker.java:
# 185-204): Pixmap descriptor frame confirmed by
# main thread at numbering (precedents N2761,
# N2801). Packer descriptors carry pages with
# rects_size, rect_areas and pixmap width/height;
# Log.debug calls are descriptor logs with the
# Java format string and args verbatim. Non-debug
# level returns before packers are evaluated;
# null packers skip; label is identity-based, so
# the same packer in both slots labels Main twice.
static func source_data_image_packer_print_stats_state(context: Dictionary) -> Dictionary:
	var logs: Array = []
	var totals: Array = []
	if not context.get("log_level_debug", false):
		return {"ops": [], "logs": logs, "totals": totals, "early_return": true, "packers_checked": false}
	var main_packer: Variant = context.get("main_packer")
	for packer in [main_packer, context.get("env_packer")]:
		if packer == null:
			continue
		var pages: Array = packer.get("pages", [])
		var total: int = 0
		for page in pages:
			total += int(page.get("rects_size", 0))
		totals.append(total)
		var label: String = "Main: " if is_same(packer, main_packer) else "Env: "
		var marker: String = "&fb&lr" if pages.size() > 1 else "&lg"
		logs.append(["debug", "[Patch Atlas] " + label + marker + "@ page@&lc (" + str(total) + " sprites)", pages.size(), "s" if pages.size() > 1 else ""])
		var i: int = 0
		for page in pages:
			var total_area: float = 0.0
			for area in page.get("rect_areas", []):
				total_area += float(area)
			var w: int = int(page.get("width", 0))
			var h: int = int(page.get("height", 0))
			logs.append(["debug", "[Patch Atlas] - [@] @x@ (&lk@% used&fr)", i, w, h, int(total_area / float(w * h) * 100.0)])
			i += 1
	return {"ops": [], "logs": logs, "totals": totals, "early_return": false, "packers_checked": true}

# DataAudioLoader.load(Seq<SoundAsset>,
# Seq<MusicAsset>) (N2793, DataAudioLoader.java:
# 19-46): sound/music asset list descriptor in
# visited order, headless branch verbatim. Frame:
# each asset descriptor carries name + cache_file
# token (null when absent); a headless or
# cache-less asset yields a fresh empty sound/music
# whose file is null, otherwise a streamed one
# carrying the cache file. Sounds register with
# ids from soundIdOffset + 1 = 100001 upward in
# visited order (music gets no id); the asset
# manager registration with the dp- prefix is
# skipped when headless, audio uninitialized, or
# the created file is null. Inputs not mutated.
static func source_data_audio_loader_load_state(headless: bool, audio_initialized: bool, sounds: Array, musics: Array) -> Dictionary:
	var ops: Array = []
	var loaded_sounds: Array = []
	var loaded_music: Array = []
	var registered: Array = []
	var next_sound_id: int = 100001
	for asset in sounds:
		var cache_file: Variant = asset.get("cache_file")
		var fresh: bool = headless or cache_file == null
		var sound: Dictionary = {"asset": asset.get("name"), "kind": "new" if fresh else "stream", "file": null if fresh else cache_file}
		ops.append(["create_sound", asset.get("name"), sound.get("kind")])
		loaded_sounds.append(sound)
		ops.append(["register_sound", asset.get("name"), next_sound_id])
		next_sound_id += 1
		if headless or not audio_initialized or sound.get("file") == null:
			continue
		ops.append(["add_asset", "dp-" + str(asset.get("name")), "Sound"])
		registered.append("dp-" + str(asset.get("name")))
	for asset in musics:
		var cache_file: Variant = asset.get("cache_file")
		var fresh: bool = headless or cache_file == null
		var music: Dictionary = {"asset": asset.get("name"), "kind": "new" if fresh else "create", "file": null if fresh else cache_file}
		ops.append(["create_music", asset.get("name"), music.get("kind")])
		loaded_music.append(music)
		if headless or not audio_initialized or music.get("file") == null:
			continue
		ops.append(["add_asset", "dp-" + str(asset.get("name")), "Music"])
		registered.append("dp-" + str(asset.get("name")))
	return {"ops": ops, "loaded_sounds": loaded_sounds, "loaded_music": loaded_music, "registered": registered, "next_sound_id": next_sound_id}

# DataAudioLoader.unload() (N2823,
# DataAudioLoader.java:48-67): descriptor frame --
# sounds dispose then unregister interleaved,
# music only disposes, registered assets unload
# only when not headless, and the three clears
# run last; a dispose/unload throw propagates
# with the lists still holding their tokens.
# After load (17), Java order.
static func source_data_audio_loader_unload_state(loaded_sounds: Array, loaded_music: Array, registered: Array, headless: bool) -> Dictionary:
	var ops: Array = []
	var sounds_after: Array = []
	for sound in loaded_sounds:
		sounds_after.append(sound.get("token"))
	var music_after: Array = []
	for music in loaded_music:
		music_after.append(music.get("token"))
	var registered_after: Array = []
	for reg in registered:
		registered_after.append(reg.get("name"))
	var out: Dictionary = {"ops": ops, "loaded_sounds_after": sounds_after, "loaded_music_after": music_after, "registered_after": registered_after, "error": null, "clears_done": false}
	for sound in loaded_sounds:
		ops.append(["dispose_sound", sound.get("token")])
		if sound.get("dispose_throws"):
			out["error"] = "dispose_sound_throws"
			return out
		ops.append(["unregister_sound", sound.get("token")])
	for music in loaded_music:
		ops.append(["dispose_music", music.get("token")])
		if music.get("dispose_throws"):
			out["error"] = "dispose_music_throws"
			return out
	if not headless:
		for reg in registered:
			ops.append(["assets_unload", reg.get("name")])
			if reg.get("throws"):
				out["error"] = "assets_unload_throws"
				return out
	ops.append(["clear_loaded_sounds"])
	ops.append(["clear_loaded_music"])
	ops.append(["clear_registered"])
	out["loaded_sounds_after"] = []
	out["loaded_music_after"] = []
	out["registered_after"] = []
	out["clears_done"] = true
	return out

# DataBundleLoader.load(Seq<BundleAsset>) (N2793,
# DataBundleLoader.java:12-42): bundle asset list
# descriptor in visited order. Frame: empty assets
# return at once; cache-less assets are skipped
# while grouping by asset name; the bundle chain
# descriptors (locale + properties) are walked in
# order, target file bundle or bundle_<locale>,
# originals saved before the first replacement
# load, each replacement merges its loaded
# properties, a throwing load logs and continues
# with the next asset. Inputs not mutated.
static func source_data_bundle_loader_load_state(assets: Array, bundles: Array) -> Dictionary:
	var properties: Array = []
	for bundle in bundles:
		properties.append(bundle.get("properties", {}).duplicate())
	if assets.is_empty():
		return {"ops": [], "locale_to_bundles": {}, "original_properties": {}, "properties": properties}
	var ops: Array = []
	var locale_to_bundles: Dictionary = {}
	var grouped: Dictionary = {}
	for asset in assets:
		if asset.get("cache_file") == null:
			continue
		var group_name: String = str(asset.get("name"))
		if not grouped.has(group_name):
			grouped[group_name] = []
			locale_to_bundles[group_name] = []
		grouped[group_name].append(asset)
		locale_to_bundles[group_name].append(asset.get("name"))
	var original_properties: Dictionary = {}
	for index in bundles.size():
		var locale_name: String = str(bundles[index].get("locale", ""))
		var target: String = "bundle" + ("" if locale_name.is_empty() else "_" + locale_name)
		if not grouped.has(target):
			continue
		original_properties[str(index)] = properties[index].duplicate()
		ops.append(["save_original", target])
		for asset in grouped[target]:
			if asset.get("load_throws", false):
				ops.append(["log_err", "Error loading bundles", asset.get("name")])
				continue
			for key in asset.get("loaded_properties", {}):
				properties[index][key] = asset.get("loaded_properties", {})[key]
			ops.append(["load_properties", target, asset.get("name")])
	return {"ops": ops, "locale_to_bundles": locale_to_bundles, "original_properties": original_properties, "properties": properties}
