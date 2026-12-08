extends RefCounted
class_name SourceDataManagerState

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
