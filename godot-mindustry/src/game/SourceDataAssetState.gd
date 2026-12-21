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

# BundleAsset.tryLoadCache() (N2790,
# BundleAsset.java:11-22): no-op when a bundle
# is already cached; otherwise an empty map is
# assigned BEFORE the cache file is read, so a
# failure leaves the empty map in place and is
# only logged. Frame: cache-file descriptor --
# the file token, the PropertiesUtils.load
# result and any error arrive precomputed; GD
# decides the early return, the empty-map
# assignment and the op order. Before
# updateData (25) in Java order.
static func source_bundle_asset_try_load_cache_state(cached_bundle: Variant, cache_file: Variant, loaded_bundle: Variant, error: Variant) -> Dictionary:
	if cached_bundle != null:
		return {"cached_bundle": cached_bundle, "ops": []}
	var ops: Array = [["get_cache_file"]]
	if cache_file == null:
		return {"cached_bundle": {}, "ops": ops}
	ops.append(["properties_load", cache_file])
	if error != null:
		ops.append(["log_err", error])
		return {"cached_bundle": {}, "ops": ops}
	return {"cached_bundle": loaded_bundle, "ops": ops}


# BundleAsset.updateData(byte[]) (N2723,
# BundleAsset.java:25-28): runs the super
# DataAsset.updateData port first, then clears
# cachedBundle to null. Frame: the same data plus
# file-descriptor frame as DataAsset.updateData in
# this slice, plus the current cached bundle value.
# Before getType (31) in Java order.
static func source_bundle_asset_update_data_state(data: Array, hash_to_file: Dictionary, cache_directory: String, existing_file_length: int, cached_bundle: Variant) -> Dictionary:
	var result: Dictionary = source_data_asset_update_data_state(data, hash_to_file, cache_directory, existing_file_length)
	result["cached_bundle"] = null
	return result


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

# ContentAsset.readOverride(String, Fi,
# ContentType) (N2790, ContentAsset.java:39-43):
# type is assigned and setPath runs BEFORE the
# file is read, so a read failure keeps the new
# type/path and the old data. Frame: file
# descriptor -- the readString result and any
# error arrive precomputed; GD calls the
# already-ported setPath sibling itself.
# Before getData (51) in Java order.
static func source_content_asset_read_override_state(path: String, file: Variant, type: String, file_text: String, old_data: String, error: Variant) -> Dictionary:
	var set_path: Dictionary = source_data_asset_set_path_state(path)
	var ops: Array = [["read_string", file]]
	if error != null:
		return {"type": type, "path": set_path.get("path"), "name": set_path.get("name"), "data": old_data, "ops": ops, "error": error}
	return {"type": type, "path": set_path.get("path"), "name": set_path.get("name"), "data": file_text, "ops": ops, "error": null}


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

# ContentAsset.read(DataInput) (N2790,
# ContentAsset.java:61-67): short type ordinal,
# int length, then exactly that many bytes
# decoded as UTF-8. Frame: stream descriptor --
# the readShort/readInt/readFully results
# arrive precomputed; GD indexes the type list
# (out-of-range and negative length keep the
# Java exception shapes) and decodes itself.
# The generic decl line is already owned by
# N2740 and is not re-extracted. After getType
# (56) in Java order.
static func source_content_asset_read_state(content_types: Array, type_ordinal: int, length: int, bytes: Array) -> Dictionary:
	var ops: Array = [["read_short"], ["read_int"], ["read_fully", length]]
	if type_ordinal < 0 or type_ordinal >= content_types.size():
		return {"type": null, "data": null, "ops": ops, "error": {"error": "ArrayIndexOutOfBoundsException", "index": type_ordinal}}
	if length < 0:
		return {"type": content_types[type_ordinal], "data": null, "ops": ops, "error": {"error": "NegativeArraySizeException", "length": length}}
	var packed := PackedByteArray()
	for value in bytes:
		packed.append(int(value))
	return {"type": content_types[type_ordinal], "data": packed.get_string_from_utf8(), "ops": ops, "error": null}


# ContentAsset.write(DataOutput) (N2790,
# ContentAsset.java:70-75): short type ordinal,
# int byte length, then the UTF-8 bytes.
# Frame: stream descriptor -- GD encodes the
# data itself and emits the three ops in Java
# order. The generic decl line is already
# owned by N2740 and is not re-extracted.
static func source_content_asset_write_state(type_ordinal: int, data: String) -> Dictionary:
	var packed := data.to_utf8_buffer()
	var bytes: Array = []
	for value in packed:
		bytes.append(int(value))
	return {"ops": [["write_short", type_ordinal], ["write_int", bytes.size()], ["write", bytes]], "byte_length": bytes.size()}


# ContentAsset.compareTo(DataAsset) (N2873,
# ContentAsset.java:78-85): twin-register owner N2621
# (decl line not re-claimed). ContentAsset other compares
# ContentType ordinal diff first; zero or non-content
# falls to super: getType content (1) vs other ordinal,
# then path Java String.compareTo magnitude. Null asset:
# instanceof false, super NPEs.
static func source_content_asset_compare_to_state(asset_present: bool, type_ordinal: int, other_is_content: bool, other_content_type_ordinal: int, other_asset_type_ordinal: int, path: String, other_path: String) -> Dictionary:
	var content_evaluated: bool = asset_present and other_is_content
	if content_evaluated:
		var cmp: int = type_ordinal - other_content_type_ordinal
		if cmp != 0:
			return {"compare_to": cmp, "content_cmp_evaluated": true, "super_evaluated": false, "error": null}
	if not asset_present:
		return {"compare_to": null, "content_cmp_evaluated": false, "super_evaluated": true, "error": "NullPointerException"}
	var type_cmp: int = 1 - other_asset_type_ordinal
	if type_cmp != 0:
		return {"compare_to": type_cmp, "content_cmp_evaluated": content_evaluated, "super_evaluated": true, "error": null}
	var limit: int = mini(path.length(), other_path.length())
	for i in limit:
		var diff: int = path.unicode_at(i) - other_path.unicode_at(i)
		if diff != 0:
			return {"compare_to": diff, "content_cmp_evaluated": content_evaluated, "super_evaluated": true, "error": null}
	return {"compare_to": path.length() - other_path.length(), "content_cmp_evaluated": content_evaluated, "super_evaluated": true, "error": null}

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

# PatchAsset.readFromZip(String, Fi) (N2790,
# PatchAsset.java:39-42): setPath runs before
# the file is read, so a read failure keeps
# the new path and the old patch; unlike the
# base readFromZip there is no hash/cache
# bookkeeping. Frame: zip file descriptor --
# the readString result and any error arrive
# precomputed; GD calls the setPath sibling.
# Before getData (34) in Java order.
static func source_patch_asset_read_from_zip_state(path: String, file: Variant, file_text: String, old_patch: String, error: Variant) -> Dictionary:
	var set_path: Dictionary = source_data_asset_set_path_state(path)
	var ops: Array = [["read_string", file]]
	if error != null:
		return {"path": set_path.get("path"), "name": set_path.get("name"), "patch": old_patch, "ops": ops, "error": error}
	return {"path": set_path.get("path"), "name": set_path.get("name"), "patch": file_text, "ops": ops, "error": null}


# PatchAsset.readOverride(String, Fi) (N2790,
# PatchAsset.java:45-48): setPath first, then
# the patch is the plain-format reprint of the
# parsed file text; a failure keeps the new
# path and the old patch, with no hash/cache
# bookkeeping unlike the base readOverride.
# Frame: file descriptor -- the readString and
# plain-format results arrive precomputed.
static func source_patch_asset_read_override_state(path: String, file: Variant, file_text: String, plain_text: String, old_patch: String, error: Variant) -> Dictionary:
	var set_path: Dictionary = source_data_asset_set_path_state(path)
	var ops: Array = [["read_string", file], ["jval_read", file_text], ["to_string", "plain"]]
	if error != null:
		return {"path": set_path.get("path"), "name": set_path.get("name"), "patch": old_patch, "ops": ops, "error": error}
	return {"path": set_path.get("path"), "name": set_path.get("name"), "patch": plain_text, "ops": ops, "error": null}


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


# PatchAsset.read(DataInput) (N2808,
# PatchAsset.java:56-61): int length, exactly
# that many bytes decoded as UTF-8 into patch;
# unlike the base read there is no empty
# special case -- length 0 assigns the empty
# string. Negative length and short stream
# keep the Java exception shapes and the old
# patch. Frame: file/stream descriptor
# confirmed by the main thread at numbering
# 2026-12-16 -- the readInt result and
# available bytes arrive precomputed; GD
# decodes itself. The generic decl and
# readFully lines are already owned by
# N2740/N2790 and are not re-extracted.
# Between getType (51) and write (64) in
# Java order.
static func source_patch_asset_read_stream_state(length: int, bytes: Array, old_patch: String) -> Dictionary:
	if length < 0:
		return {"patch": old_patch, "ops": [["read_int"]], "error": {"error": "NegativeArraySizeException", "length": length}}
	var ops: Array = [["read_int"], ["read_fully", length]]
	if bytes.size() < length:
		return {"patch": old_patch, "ops": ops, "error": {"error": "EOFException"}}
	var packed := PackedByteArray()
	for value in bytes.slice(0, length):
		packed.append(int(value))
	return {"patch": packed.get_string_from_utf8(), "ops": ops, "error": null}


# PatchAsset.write(DataOutput) (N2808,
# PatchAsset.java:64-68): int UTF-8 byte
# length, then the bytes. Frame: file/stream
# descriptor confirmed by the main thread at
# numbering 2026-12-16 -- GD encodes the
# patch itself and emits the ops in Java
# order. The generic decl and write lines are
# already owned by N2740/N2790 and are not
# re-extracted. Between read (56) and
# toString (71) in Java order.
static func source_patch_asset_write_state(patch: String) -> Dictionary:
	var packed := patch.to_utf8_buffer()
	var bytes: Array = []
	for value in packed:
		bytes.append(int(value))
	return {"ops": [["write_int", bytes.size()], ["write", bytes]], "byte_length": bytes.size()}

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

# DataAsset.updateData(byte[]) (N2723,
# DataAsset.java:27-29): caches the data through
# DataAssetCache.add and feeds the returned hash to
# setHash. Frame: data bytes as an Array of ints
# (0-255) plus the file-descriptor frame confirmed by
# the main thread at numbering for this slot (hash map,
# cache directory and existing file length
# precomputed, disk write as the wrote descriptor). GD
# delegates to the same-slot cache add port, then the
# already-ported N2679 setHash function. Before setHash
# (31) in Java order.
static func source_data_asset_update_data_state(data: Array, hash_to_file: Dictionary, cache_directory: String, existing_file_length: int) -> Dictionary:
	var added: Dictionary = source_data_asset_cache_add_state(data, hash_to_file, cache_directory, existing_file_length)
	var hash_result: Dictionary = source_data_asset_set_hash_state(added.get("hash"))
	return {"byte_hash": hash_result.get("byte_hash"), "string_hash": hash_result.get("string_hash"), "hash_to_file": added.get("hash_to_file"), "wrote": added.get("wrote")}


# DataAsset.setHash(byte[]) (N2679,
# DataAsset.java:31-35):
#     public void setHash(byte[] value){
#         if(value.length != 32) throw new IllegalArgumentException(...);
#         byteHash = value;
#         stringHash = DataAssetCache.encodeHash(value);
#     }
# Frame: the byte array as an Array of ints. GD
# validates the length itself -- before assigning,
# so a wrong length leaves both fields null in the
# error envelope (the N2654 precedent) with the
# exact Java message -- and calls the already-ported
# N2664 encodeHash function directly. byteHash is
# assigned by reference, so the input Array is
# returned as-is. Before setPath (37) in Java order.
static func source_data_asset_set_hash_state(value: Array) -> Dictionary:
	if value.size() != 32:
		return {"byte_hash": null, "string_hash": null, "error": "hash must be 32 bytes long: " + str(value.size())}
	return {"byte_hash": value, "string_hash": source_data_asset_cache_encode_hash_state(value).get("hash")}

# DataAsset.setPath(String) (N2679,
# DataAsset.java:37-40): path is normalized to
# forward slashes, but name comes from arc
# Strings.getFileNameWithoutExtension applied to
# the ORIGINAL argument (Strings.java:64-73:
# getFileName splits only on the last forward
# slash, then the last-dot extension is stripped)
# -- so a backslash path keeps its backslashes in
# name. GD implements that arc logic itself.
# Between setHash (31) and getFullPath (44) in
# Java order.
static func source_data_asset_set_path_state(path: String) -> Dictionary:
	var file_name := path
	var slash_index := path.rfind("/")
	if slash_index >= 0:
		file_name = path.substr(slash_index + 1)
	var dot_index := file_name.rfind(".")
	var asset_name := file_name if dot_index == -1 else file_name.substr(0, dot_index)
	return {"path": path.replace("\\", "/"), "name": asset_name}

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

# DataAsset.getData() (N2816, DataAsset.java:49-51):
#     public byte[] getData(){
#         throw new UnsupportedOperationException("Not implemented");
#     }
# The base implementation always throws; only embedded
# subclasses override it (ContentAsset/PatchAsset
# getData, ported N2631). Zero-param: the frame carries
# no state and the result is always the throw envelope
# with data null -- never an empty byte array.
static func source_data_asset_get_data_state() -> Dictionary:
	return {"data": null, "error": "UnsupportedOperationException: Not implemented"}

# DataAsset.isAlwaysEmbedded() (DataAsset.java:53-55):
#     public boolean isAlwaysEmbedded(){
#         return getType().embedded;
#     }
# The frame supplies the embedded flag of
# the asset type already read; GD only
# passes it through.
static func source_data_asset_is_always_embedded_state(type_embedded: bool) -> Dictionary:
	return {"is_always_embedded": type_embedded}

# DataAsset.isCached() (N2651, DataAsset.java:57-59):
#     public boolean isCached(){
#         return overrideCacheFile != null || (stringHash != null && Vars.assetCache.has(stringHash));
#     }
# Frame: the three predicate inputs are precomputed
# bools (the live Vars.assetCache is NOT read in GD);
# GD only evaluates the `||` / `&&` chain, preserving
# Java precedence. Eleventh of the thirteen N2651
# bundled methods (DataAsset.java:57), between
# isAlwaysEmbedded (DataAsset.java:53) and toString
# (DataAsset.java:118) in Java order.
static func source_data_asset_is_cached_state(override_cache_file_present: bool, string_hash_present: bool, asset_cache_has_hash: bool) -> Dictionary:
	return {"is_cached": override_cache_file_present or (string_hash_present and asset_cache_has_hash)}

# DataAsset.getCacheFileNoNull() (N2671, DataAsset.java:61-65):
#     public Fi getCacheFileNoNull(){
#         Fi file = getCacheFile();
#         if(file == null) throw new RuntimeException(...);
#         return file;
#     }
# Frame: override descriptor + string hash + the precomputed
# hashToFile map + path. GD calls this slice own getCacheFile
# below; the Java throw is the error envelope (the N2654
# precedent) -- success carries only cache_file, failure
# carries cache_file null plus the exact Java message.
# Between isCached (57) and getCacheFile (67) in Java order.
static func source_data_asset_get_cache_file_no_null_state(override_cache_file: Variant, string_hash: Variant, file_by_hash: Dictionary, path: String) -> Dictionary:
	var file: Variant = source_data_asset_get_cache_file_state(override_cache_file, string_hash, file_by_hash).get("cache_file")
	if file == null:
		return {"cache_file": null, "error": "Cache file for asset " + path + " not found!"}
	return {"cache_file": file}

# DataAsset.getCacheFile() (N2671, DataAsset.java:67-69):
#     public @Nullable Fi getCacheFile(){
#         return overrideCacheFile != null ? overrideCacheFile : Vars.assetCache.get(stringHash);
#     }
# Frame: override descriptor + string hash + the precomputed
# hashToFile map. The cache lookup calls the already-ported
# N2651 get(String) function (call-share), which carries the
# DataAssetCache.get(String) null-hash guard. Between
# getCacheFileNoNull (61) and toString (118) in Java order.
static func source_data_asset_get_cache_file_state(override_cache_file: Variant, string_hash: Variant, file_by_hash: Dictionary) -> Dictionary:
	if override_cache_file != null:
		return {"cache_file": override_cache_file}
	return {"cache_file": source_data_asset_cache_get_state(string_hash, file_by_hash).get("file")}

# DataAsset.readFromZip(String, Fi) (N2808,
# DataAsset.java:71-75): the always-embedded
# guard throws BEFORE setPath, so the old
# path/name survive; otherwise setPath runs
# before the bytes are read, so a read failure
# keeps the new path and no hash. Frame:
# file/stream descriptor confirmed by the main
# thread at numbering 2026-12-16 (precedent
# N2790/N2791/N2797) -- file/readBytes result
# and error arrive precomputed; GD calls the
# setPath and updateData siblings itself.
# PatchAsset overrides this (N2790) with no
# hash bookkeeping. Between getCacheFile (67)
# and readOverride (78) in Java order.
static func source_data_asset_read_from_zip_state(path: String, file: Variant, file_bytes: Array, type_embedded: bool, old_path: String, old_name: String, hash_to_file: Dictionary, cache_directory: String, existing_file_length: int, error: Variant) -> Dictionary:
	if type_embedded:
		return {"path": old_path, "name": old_name, "byte_hash": null, "string_hash": null, "hash_to_file": hash_to_file, "wrote": false, "ops": [], "error": {"error": "UnsupportedOperationException", "message": "Always-embedded assets need custom implementations for reading."}}
	var set_path: Dictionary = source_data_asset_set_path_state(path)
	var ops: Array = [["read_bytes", file]]
	if error != null:
		return {"path": set_path.get("path"), "name": set_path.get("name"), "byte_hash": null, "string_hash": null, "hash_to_file": hash_to_file, "wrote": false, "ops": ops, "error": error}
	var updated: Dictionary = source_data_asset_update_data_state(file_bytes, hash_to_file, cache_directory, existing_file_length)
	return {"path": set_path.get("path"), "name": set_path.get("name"), "byte_hash": updated.get("byte_hash"), "string_hash": updated.get("string_hash"), "hash_to_file": updated.get("hash_to_file"), "wrote": updated.get("wrote"), "ops": ops, "error": null}


# DataAsset.readOverride(String, Fi) (N2808,
# DataAsset.java:78-84): setPath first, then
# setHash(file.sha256()), the override file
# assignment, and addOverride -- a sha256 or
# setHash failure keeps the new path with no
# override registered. Frame: file/stream
# descriptor confirmed by the main thread at
# numbering 2026-12-16 -- the sha256 result
# and error arrive precomputed; GD calls the
# setPath, setHash and addOverride siblings.
# PatchAsset overrides this (N2790) with no
# hash bookkeeping. Between readFromZip (71)
# and read (86) in Java order.
static func source_data_asset_read_override_state(path: String, file: Variant, file_hash: Array, hash_to_file: Dictionary, error: Variant) -> Dictionary:
	var set_path: Dictionary = source_data_asset_set_path_state(path)
	var ops: Array = [["sha256", file]]
	if error != null:
		return {"path": set_path.get("path"), "name": set_path.get("name"), "byte_hash": null, "string_hash": null, "override_cache_file": null, "hash_to_file": hash_to_file, "ops": ops, "error": error}
	var hash_result: Dictionary = source_data_asset_set_hash_state(file_hash)
	if hash_result.has("error"):
		return {"path": set_path.get("path"), "name": set_path.get("name"), "byte_hash": null, "string_hash": null, "override_cache_file": null, "hash_to_file": hash_to_file, "ops": ops, "error": hash_result.get("error")}
	var added: Dictionary = source_data_asset_cache_add_override_state(hash_to_file, hash_result.get("string_hash"), file)
	ops.append(["add_override", hash_result.get("string_hash"), file])
	return {"path": set_path.get("path"), "name": set_path.get("name"), "byte_hash": hash_result.get("byte_hash"), "string_hash": hash_result.get("string_hash"), "override_cache_file": file, "hash_to_file": added.get("hash_to_file"), "ops": ops, "error": null}


# DataAsset.read(DataInput) (N2808,
# DataAsset.java:86-96): int length; length 0
# only logs and returns with no update;
# negative length keeps the Java
# NegativeArraySize shape; a short stream is
# the readFully EOF shape; otherwise exactly
# length bytes go to updateData. Frame:
# file/stream descriptor confirmed by the
# main thread at numbering 2026-12-16 -- the
# readInt result and available bytes arrive
# precomputed. The generic decl line is
# already owned by N2740 and is not
# re-extracted. Between readOverride (78)
# and write (98) in Java order.
static func source_data_asset_read_state(length: int, bytes: Array, path: String, hash_to_file: Dictionary, cache_directory: String, existing_file_length: int) -> Dictionary:
	if length == 0:
		return {"byte_hash": null, "string_hash": null, "hash_to_file": hash_to_file, "wrote": false, "ops": [["read_int"], ["log_err", "Empty asset in save: @", path]], "error": null}
	if length < 0:
		return {"byte_hash": null, "string_hash": null, "hash_to_file": hash_to_file, "wrote": false, "ops": [["read_int"]], "error": {"error": "NegativeArraySizeException", "length": length}}
	var ops: Array = [["read_int"], ["read_fully", length]]
	if bytes.size() < length:
		return {"byte_hash": null, "string_hash": null, "hash_to_file": hash_to_file, "wrote": false, "ops": ops, "error": {"error": "EOFException"}}
	var updated: Dictionary = source_data_asset_update_data_state(bytes.slice(0, length), hash_to_file, cache_directory, existing_file_length)
	return {"byte_hash": updated.get("byte_hash"), "string_hash": updated.get("string_hash"), "hash_to_file": updated.get("hash_to_file"), "wrote": updated.get("wrote"), "ops": ops, "error": null}


# DataAsset.write(DataOutput) (N2808,
# DataAsset.java:98-115): a null or missing
# cache file logs and writes length 0 (the
# exists check short-circuits on null); the
# readBytes ArcRuntimeException is caught,
# logged, and also writes length 0; success
# writes the int length then the bytes.
# Frame: file/stream descriptor confirmed by
# the main thread at numbering 2026-12-16 --
# exists/readBytes results and the caught
# error arrive precomputed; GD resolves the
# cache file via the getCacheFile sibling.
# The generic decl line is already owned by
# N2740 and is not re-extracted. Between
# read (86) and toString (118) in Java order.
static func source_data_asset_write_state(override_cache_file: Variant, string_hash: Variant, file_by_hash: Dictionary, file_exists: bool, file_bytes: Array, path: String, error: Variant) -> Dictionary:
	var file: Variant = source_data_asset_get_cache_file_state(override_cache_file, string_hash, file_by_hash).get("cache_file")
	if file == null:
		return {"cache_file": null, "exists_checked": false, "ops": [["log_err", "Failed to embed asset in save: missing cache file: " + path], ["write_int", 0]], "error": null}
	if not file_exists:
		return {"cache_file": file, "exists_checked": true, "ops": [["log_err", "Failed to embed asset in save: missing cache file: " + path], ["write_int", 0]], "error": null}
	if error != null:
		return {"cache_file": file, "exists_checked": true, "ops": [["read_bytes", file], ["log_err", "Failed to write asset to save: " + path, error], ["write_int", 0]], "error": null}
	return {"cache_file": file, "exists_checked": true, "ops": [["read_bytes", file], ["write_int", file_bytes.size()], ["write", file_bytes]], "error": null}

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


# ContentAsset.hashData() (N2645, ContentAsset.java:35-36):
#     public String hashData(){
#         return type.name() + "_" + DataAssetCache.encodeHash(Strings.sha256(data));
#     }
# Frame: GD ports both helpers for real -- SHA-256 via Godot HashingContext
# (same standard) and DataAssetCache.encodeHash (DataAssetCache.java:52+)
# verbatim: base32 without padding over the 32 digest bytes (alphabet
# ABCDEFGHIJKLMNOPQRSTUVWXYZ234567), 6 groups of 5 bytes -> 8 chars plus
# the last 2 bytes -> 4 chars, 52 chars total. Strings.sha256 hashes the
# UTF-8 bytes of the string. GD has no unsigned right shift, but the
# 40-bit accumulator is non-negative so >> equals >>> here. String[idx]
# returns an int in GDScript, so chars come from substr(idx, 1).
# HashingContext.update() errors on an empty buffer, so the empty string
# skips the update -- finish() then yields the SHA-256 of empty input.
# Fifth of
# the six N2645 bundled methods, before getFullPath (Java 46) in the
# ContentAsset family.
static func source_content_asset_hash_data_state(type_name: String, data: String) -> Dictionary:
	var ctx := HashingContext.new()
	ctx.start(HashingContext.HASH_SHA256)
	var data_bytes: PackedByteArray = data.to_utf8_buffer()
	if not data_bytes.is_empty():
		ctx.update(data_bytes)
	var digest: PackedByteArray = ctx.finish()
	var alphabet := "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"
	var encoded := ""
	var di := 0
	for i in 6:
		var bits: int = ((digest[di] & 0xFF) << 32) | ((digest[di + 1] & 0xFF) << 24) | ((digest[di + 2] & 0xFF) << 16) | ((digest[di + 3] & 0xFF) << 8) | (digest[di + 4] & 0xFF)
		di += 5
		encoded += alphabet.substr((bits >> 35) & 0x1F, 1)
		encoded += alphabet.substr((bits >> 30) & 0x1F, 1)
		encoded += alphabet.substr((bits >> 25) & 0x1F, 1)
		encoded += alphabet.substr((bits >> 20) & 0x1F, 1)
		encoded += alphabet.substr((bits >> 15) & 0x1F, 1)
		encoded += alphabet.substr((bits >> 10) & 0x1F, 1)
		encoded += alphabet.substr((bits >> 5) & 0x1F, 1)
		encoded += alphabet.substr(bits & 0x1F, 1)
	var b0: int = digest[di] & 0xFF
	var b1: int = digest[di + 1] & 0xFF
	encoded += alphabet.substr((b0 >> 3) & 0x1F, 1)
	encoded += alphabet.substr(((b0 << 2) & 0x1C) | ((b1 >> 6) & 0x03), 1)
	encoded += alphabet.substr((b1 >> 1) & 0x1F, 1)
	encoded += alphabet.substr((b1 << 4) & 0x1F, 1)
	return {"hash": type_name + "_" + encoded}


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


# DataAssetCache.load() (DataAssetCache.java:14-19,
# N2774): file paths in visited order; keyed by
# basename (file.name()), puts into the existing map
# without clearing, later duplicates overwrite.
static func source_data_asset_cache_load_state(files: Array, hash_to_file: Dictionary) -> Dictionary:
	var result: Dictionary = hash_to_file.duplicate()
	var loaded: int = 0
	for path in files:
		result[String(path).get_file()] = path
		loaded += 1
	return {"hash_to_file": result, "loaded": loaded}


# DataAssetCache.addOverride(String, Fi) (N2684, DataAssetCache.java):
#     public synchronized void addOverride(String hash, Fi source){
#         hashToFile.put(hash, source);
# Frame: hash_to_file is the precomputed ObjectMap as a Dictionary; hash and source are the arguments. GD duplicates and puts; the synchronized qualifier has no GD equivalent and is not modeled.
static func source_data_asset_cache_add_override_state(hash_to_file: Dictionary, hash: String, source: Variant) -> Dictionary:
	var updated: Dictionary = hash_to_file.duplicate()
	updated[hash] = source
	return {"hash_to_file": updated}

# DataAssetCache.add(byte[]) (N2723,
# DataAssetCache.java:26-36): sha256 of the bytes, the
# base32 encodeHash name, the child file under the
# cache directory, a write only when the existing file
# length differs from the byte count, then the map put
# and the hash return. FILE-DESCRIPTOR FRAME confirmed
# by the main thread at numbering (draft C8-35 SLOT-B9
# conditional): GD computes the sha256 itself with
# HashingContext (empty input guarded, since update
# errors on an empty buffer) and the name via the
# already-ported N2664 encodeHash; the cache directory
# path and existing file length (0 for a missing file)
# arrive precomputed and the disk write is the wrote
# descriptor. The synchronized qualifier has no GD
# equivalent. Between addOverride (21) and get (40) in
# Java order.
static func source_data_asset_cache_add_state(bytes: Array, hash_to_file: Dictionary, cache_directory: String, existing_file_length: int) -> Dictionary:
	var context := HashingContext.new()
	context.start(HashingContext.HASH_SHA256)
	if not bytes.is_empty():
		var packed := PackedByteArray()
		for value in bytes:
			packed.append(int(value) & 0xFF)
		context.update(packed)
	var digest: PackedByteArray = context.finish()
	var hash: Array = []
	for value in digest:
		hash.append(int(value))
	var name: String = source_data_asset_cache_encode_hash_state(hash).get("hash")
	var file := cache_directory + "/" + name
	var updated: Dictionary = hash_to_file.duplicate()
	updated[name] = file
	return {"hash": hash, "name": name, "file": file, "hash_to_file": updated, "wrote": existing_file_length != bytes.size()}


# DataAssetCache.get(String) (N2651, DataAssetCache.java:42-45):
#     public synchronized @Nullable Fi get(String shaHash){
#         if(shaHash == null) return null;
#         return hashToFile.get(shaHash);
#     }
# Frame: the hash and the hashToFile map are
# precomputed; GD only does the nullable lookup.
# The returned Fi is represented by its file path
# String (or null). The `synchronized` qualifier
# has no GD equivalent and is not modeled. Ninth
# of the thirteen N2651 bundled methods
# (DataAssetCache.java:42), a new DataAssetCache
# cluster at the end of this file. C4's
# get(byte[]) depends on this.
static func source_data_asset_cache_get_state(sha_hash: Variant, file_by_hash: Dictionary) -> Dictionary:
	return {"file": null if sha_hash == null else file_by_hash.get(sha_hash, null)}

# DataAssetCache.get(byte[]) (N2664, DataAssetCache.java:47-49):
#     public @Nullable Fi get(byte[] shaHash){
#         return get(encodeHash(shaHash));
#     }
# Frame: the byte array and the hashToFile map arrive precomputed;
# GD calls this slice's own encodeHash and then the N2651
# get(String) function. The byte[] overload has its own
# _array-suffixed symbol (the N2654 precedent) -- it does NOT
# reuse source_data_asset_cache_get_state (N2651, the String
# overload). A wrong-length byte array is the encodeHash error,
# passed through with a null file (the N2654 error-envelope
# precedent). First of the two N2664 methods (DataAssetCache.java:47),
# before encodeHash (Java 52) in Java order.
static func source_data_asset_cache_get_array_state(sha_hash_bytes: Array, file_by_hash: Dictionary) -> Dictionary:
	var hash_result: Dictionary = source_data_asset_cache_encode_hash_state(sha_hash_bytes)
	if hash_result.has("error"):
		return {"file": null, "error": hash_result.get("error")}
	return source_data_asset_cache_get_state(hash_result.get("hash"), file_by_hash)

# DataAssetCache.encodeHash(byte[]) (N2664, DataAssetCache.java:52-84):
#     public static String encodeHash(byte[] data){
#         if(data.length != 32) throw new IllegalArgumentException("Data must be exactly 32 bytes (length: " + data.length + ")");
#         char[] out = new char[52];
#         ...
#         return new String(out);
#     }
# Frame: the 32 digest bytes arrive precomputed as an Array of
# ints (0-255). GD implements the base32-without-padding algorithm
# itself -- 6 groups of 5 bytes -> 8 chars plus the last 2 bytes ->
# 4 chars, 52 chars total, alphabet ABCDEFGHIJKLMNOPQRSTUVWXYZ234567.
# This DUPLICATES the algorithm N2645 inlined in hashData; it does
# NOT refactor N2645 (the N2645 function stays untouched). GD has
# no unsigned right shift, but the 40-bit accumulator is
# non-negative so >> equals >>> here. A wrong-length array is the
# Java throw, modeled as the error envelope (the N2654 precedent).
# Second of the two N2664 methods (DataAssetCache.java:52), after
# get(byte[]) (Java 47) in Java order.
static func source_data_asset_cache_encode_hash_state(data: Array) -> Dictionary:
	if data.size() != 32:
		return {"hash": null, "error": "Data must be exactly 32 bytes (length: " + str(data.size()) + ")"}
	var alphabet := "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"
	var encoded := ""
	var di := 0
	for i in 6:
		var bits: int = ((data[di] & 0xFF) << 32) | ((data[di + 1] & 0xFF) << 24) | ((data[di + 2] & 0xFF) << 16) | ((data[di + 3] & 0xFF) << 8) | (data[di + 4] & 0xFF)
		di += 5
		encoded += alphabet.substr((bits >> 35) & 0x1F, 1)
		encoded += alphabet.substr((bits >> 30) & 0x1F, 1)
		encoded += alphabet.substr((bits >> 25) & 0x1F, 1)
		encoded += alphabet.substr((bits >> 20) & 0x1F, 1)
		encoded += alphabet.substr((bits >> 15) & 0x1F, 1)
		encoded += alphabet.substr((bits >> 10) & 0x1F, 1)
		encoded += alphabet.substr((bits >> 5) & 0x1F, 1)
		encoded += alphabet.substr(bits & 0x1F, 1)
	var b0: int = data[di] & 0xFF
	var b1: int = data[di + 1] & 0xFF
	encoded += alphabet.substr((b0 >> 3) & 0x1F, 1)
	encoded += alphabet.substr(((b0 << 2) & 0x1C) | ((b1 >> 6) & 0x03), 1)
	encoded += alphabet.substr((b1 >> 1) & 0x1F, 1)
	encoded += alphabet.substr((b1 << 4) & 0x1F, 1)
	return {"hash": encoded}
