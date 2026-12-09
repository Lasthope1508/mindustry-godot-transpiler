extends RefCounted
class_name SourceDataAssetState

# DataAsset family (N2621, batch C8-29 SLOT-A6 -- Tier A)
# plus ContentAsset/PatchAsset.getData, ImageAsset.isGenerated
# and DataAssetType.create/localized (N2631, batch C8-31
# SLOT-A13 -- Tier A).
# Ten accessors of mindustry.mod.data: the six
# getType() overrides (BundleAsset.java:31,
# ContentAsset.java:56, ImageAsset.java:17,
# MusicAsset.java:6, PatchAsset.java:51,
# SoundAsset.java:6) plus DataAsset.getFullPath
# (44), DataAsset.isAlwaysEmbedded (53),
# DataAsset.toString (118) and DataAsset.compareTo
# (123). Frame: the frame supplies the enum
# folder / embedded flag / effective class name /
# ordinals and paths already read -- the GD
# functions only return the constant, join the
# strings, pass the flag through, or apply the
# ordinal-then-path sign rule.
# Function order follows the Java order within
# the family.

# BundleAsset.getType() (BundleAsset.java:31-33):
#     @Override
#     public DataAssetType getType(){
#         return DataAssetType.bundle;
#     }
# Zero-param constant: the asset type as
# the enum name String (the N2493
# ContentType precedent). The base
# DataAsset.getType() is abstract
# (DataAsset.java:42), so there are
# exactly six overrides; this is one.
static func source_bundle_asset_get_type_state() -> Dictionary:
	return {"type": "DataAssetType.bundle"}

# ContentAsset.getData() (ContentAsset.java:51-52):
#     @Override
#     public byte[] getData(){
#         return data.getBytes(Strings.utf8);
#     }
# Frame: pure String-to-bytes transform -- Strings.utf8
# is the UTF-8 charset; GD `to_utf8_buffer()` is the
# same encoding.
static func source_content_asset_get_data_state(data: String) -> Dictionary:
	return {"data_bytes": data.to_utf8_buffer()}

# ContentAsset.getType() (ContentAsset.java:56-58):
#     @Override
#     public DataAssetType getType(){
#         return DataAssetType.content;
#     }
# Zero-param constant: the asset type as
# the enum name String (the N2493
# ContentType precedent). The base
# DataAsset.getType() is abstract
# (DataAsset.java:42), so there are
# exactly six overrides; this is one.
static func source_content_asset_get_type_state() -> Dictionary:
	return {"type": "DataAssetType.content"}

# ImageAsset.isGenerated() (ImageAsset.java:12-13):
#     public boolean isGenerated(){
#         return path.startsWith("generated/");
#     }
# Frame: String prefix check; GD `begins_with` is
# the same check as Java startsWith.
static func source_image_asset_is_generated_state(path: String) -> Dictionary:
	return {"is_generated": path.begins_with("generated/")}

# ImageAsset.getType() (ImageAsset.java:17-19):
#     @Override
#     public DataAssetType getType(){
#         return DataAssetType.image;
#     }
# Zero-param constant: the asset type as
# the enum name String (the N2493
# ContentType precedent). The base
# DataAsset.getType() is abstract
# (DataAsset.java:42), so there are
# exactly six overrides; this is one.
static func source_image_asset_get_type_state() -> Dictionary:
	return {"type": "DataAssetType.image"}

# MusicAsset.getType() (MusicAsset.java:6-8):
#     @Override
#     public DataAssetType getType(){
#         return DataAssetType.music;
#     }
# Zero-param constant: the asset type as
# the enum name String (the N2493
# ContentType precedent). The base
# DataAsset.getType() is abstract
# (DataAsset.java:42), so there are
# exactly six overrides; this is one.
static func source_music_asset_get_type_state() -> Dictionary:
	return {"type": "DataAssetType.music"}

# PatchAsset.getData() (PatchAsset.java:34-35):
#     @Override
#     public byte[] getData(){
#         return patch.getBytes(Strings.utf8);
#     }
# Frame: same shape as ContentAsset.getData, with
# the `patch` field.
static func source_patch_asset_get_data_state(patch: String) -> Dictionary:
	return {"data_bytes": patch.to_utf8_buffer()}

# PatchAsset.getType() (PatchAsset.java:51-53):
#     @Override
#     public DataAssetType getType(){
#         return DataAssetType.patch;
#     }
# Zero-param constant: the asset type as
# the enum name String (the N2493
# ContentType precedent). The base
# DataAsset.getType() is abstract
# (DataAsset.java:42), so there are
# exactly six overrides; this is one.
static func source_patch_asset_get_type_state() -> Dictionary:
	return {"type": "DataAssetType.patch"}

# SoundAsset.getType() (SoundAsset.java:6-8):
#     @Override
#     public DataAssetType getType(){
#         return DataAssetType.sound;
#     }
# Zero-param constant: the asset type as
# the enum name String (the N2493
# ContentType precedent). The base
# DataAsset.getType() is abstract
# (DataAsset.java:42), so there are
# exactly six overrides; this is one.
static func source_sound_asset_get_type_state() -> Dictionary:
	return {"type": "DataAssetType.sound"}

# DataAssetType.create() (DataAssetType.java:30-31):
#     public DataAsset create(){
#         return constructor.get();
#     }
# Frame: factory through the supplier registered per
# enum constant (DataAssetType.java:8-13); the frame
# hands the kind name and GD returns the asset dict
# for that kind.
static func source_data_asset_type_create_state(asset_kind: String) -> Dictionary:
	return {"asset": {"type": asset_kind}}


# DataAssetType.localized() (DataAssetType.java:34-35):
#     public String localized(){
#         return Core.bundle.get("asset." + name());
#     }
# Frame: Core.bundle lookup arrives precomputed as
# `localized`; GD only echoes it (the
# KickReason.toString precedent, N2630).
static func source_data_asset_type_localized_state(type_name: String, localized: String) -> Dictionary:
	return {"localized": localized}

# DataAsset.getFullPath() (DataAsset.java:44-46):
#     public String getFullPath(){
#         return getType().folder + "/" + path;
#     }
# The frame supplies the type folder and
# the path already read; GD only joins
# them with "/". ContentAsset overrides
# getFullPath (ContentAsset.java:46-48, adds
# type.folderName) -- that override is a
# separate method and is NOT in this slice.
static func source_data_asset_get_full_path_state(type_folder: String, path: String) -> Dictionary:
	return {"full_path": type_folder + "/" + path}

# DataAsset.isAlwaysEmbedded() (DataAsset.java:53-55):
#     public boolean isAlwaysEmbedded(){
#         return getType().embedded;
#     }
# The frame supplies the embedded flag of
# the asset type already read; GD only
# passes it through.
static func source_data_asset_is_always_embedded_state(type_embedded: bool) -> Dictionary:
	return {"is_always_embedded": type_embedded}

# DataAsset.toString() (DataAsset.java:118-120):
#     @Override
#     public String toString(){
#         return getClass().getSimpleName() + "{" + path + "}";
#     }
# The frame supplies the effective class
# simple name and the path already read;
# GD only formats them. PatchAsset
# overrides toString (PatchAsset.java:71-74,
# returns the patch JSON) -- that override
# is a separate method and is NOT in this
# slice. class_name is a GDScript keyword,
# so the input is class_name_value (the
# N2613 precedent).
static func source_data_asset_to_string_state(class_name_value: String, path: String) -> Dictionary:
	return {"to_string": class_name_value + "{" + path + "}"}

# DataAsset.compareTo(DataAsset) (DataAsset.java:123-127):
#     @Override
#     public int compareTo(DataAsset asset){
#         int cmp = getType().compareTo(asset.getType());
#         if(cmp != 0) return cmp;
#         return path.compareTo(asset.path);
#     }
# Ordinal sign first (enum compareTo is
# the ordinal difference sign, the N2603
# Content.compareTo pattern), then the
# path String.compareTo sign composed
# from < and > -- int/String compare,
# never a float helper. ContentAsset
# overrides compareTo (ContentAsset.java:78-85,
# compares ContentType first) -- that
# override is a separate method and is
# NOT in this slice.
static func source_data_asset_compare_to_state(type_ordinal: int, other_type_ordinal: int, path: String, other_path: String) -> Dictionary:
	return {"compare_to": 1 if type_ordinal > other_type_ordinal else -1 if type_ordinal < other_type_ordinal else (1 if path > other_path else -1 if path < other_path else 0)}


# ContentAsset.getFullPath() (ContentAsset.java:46-48):
#     public String getFullPath(){
#         return getType().folder + "/" + type.folderName + "/" + path;
# Frame: getType() was ported in N2621 (A6); the frame hands the type folder,
# the type folder name and the path already read; GD only joins them with "/".
# This is the ContentAsset override -- DataAsset.getFullPath() (N2621) has no
# folderName segment and its own GD function.
static func source_content_asset_get_full_path_state(type_folder: String, folder_name: String, path: String) -> Dictionary:
	return {"full_path": type_folder + "/" + folder_name + "/" + path}


# PatchAsset.toString() (PatchAsset.java:71-74):
#     public String toString(){
#         return !json.isObject() ? patch : json.prettyPrint(OutputType.minimal, 2);
# Frame: json.prettyPrint (JsonIO family F2) is precomputed; GD only picks
# the pretty string when the JSON is an object, else the raw patch.
# This is the PatchAsset override -- DataAsset.toString() (N2621) is a
# different method and is NOT this slice.
static func source_patch_asset_to_string_state(is_object: bool, patch: String, pretty: String) -> Dictionary:
	return {"to_string": pretty if is_object else patch}
