extends RefCounted
class_name SourceDataManagerState

# DataManager asset queries (N2614, batch
# C8-27 SLOT-A4 -- Tier A). Three contains
# queries over getAssets(type) in
# DataManager.java:251-260. Frame: getAssets
# itself is not ported; the frame supplies
# the asset names and paths of the requested
# type as parallel arrays already read --
# the GD functions only apply the contains
# predicates. Function order follows the
# Java order (251 -> 259).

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
