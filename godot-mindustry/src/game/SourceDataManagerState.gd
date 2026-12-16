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
