extends RefCounted
class_name SourceMapState

# Map.getHightScore() (N2613, Map.java:66-67):
#     public int getHightScore(){
#         return Core.settings.getInt("hiscore" + file.nameWithoutExtension() + tags.get("steamid", ""), 0);
#     }
# The settings read is precomputed: the frame
# carries the built key ("hiscore" + the file
# name without extension + the steamid tag)
# and the resolved getInt value with its 0
# default applied. The upstream "Hight"
# spelling is kept verbatim. Before name()
# (128) in Java order.
static func source_map_get_hight_score_state(settings_key: String, value: int) -> Dictionary:
	return {"hight_score": value}

# Map.name() (N2589, Map.java:128-130):
#     public String name(){
#         return tag("name");
#     }
# A pure delegate into tag("name")
# (Map.java:152-154), which falls back to the
# precomputed bundle value "Unknown"
# (bundle.properties:456) when the "name" tag
# is missing, empty or whitespace-only. The
# frame carries the tags Dictionary and the
# precomputed unknown_text -- never the live
# Map. This is the FIRST function in this file
# -- the Map tag-chain home (draft C8-22 §4);
# later Map slices append after hasTag() in
# Java order.
static func source_map_name_state(tags: Dictionary, unknown_text: String) -> Dictionary:
	return {"name": source_map_tag_state("name", tags, unknown_text)["tag"]}

# Map.author() (N2589, Map.java:132-134):
#     public String author(){
#         return tag("author");
#     }
# A pure delegate into tag("author"), same
# fallback as name().
static func source_map_author_state(tags: Dictionary, unknown_text: String) -> Dictionary:
	return {"author": source_map_tag_state("author", tags, unknown_text)["tag"]}

# Map.description() (N2589, Map.java:136-138):
#     public String description(){
#         return tag("description");
#     }
# A pure delegate into tag("description"),
# same fallback as name().
static func source_map_description_state(tags: Dictionary, unknown_text: String) -> Dictionary:
	return {"description": source_map_tag_state("description", tags, unknown_text)["tag"]}

# Map.tag(String) (N2589, Map.java:152-154):
#     public String tag(String name){
#         return hasTag(name) ? tags.get(name) : Core.bundle.get("unknown", "unknown");
#     }
# Delegates into hasTag(name); the fallback is
# the PRECOMPUTED unknown_text input -- the
# bundle VALUE "Unknown"
# (bundle.properties:456), never the lowercase
# bundle KEY "unknown" (that is the key passed
# to Core.bundle.get, not the value it
# returns). The GD ternary evaluates lazily, so
# tags[name] is only read when hasTag is true.
static func source_map_tag_state(name: String, tags: Dictionary, unknown_text: String) -> Dictionary:
	return {"tag": tags[name] if source_map_has_tag_state(name, tags)["has_tag"] else unknown_text}

# Map.hasTag(String) (N2589, Map.java:156-158):
#     public boolean hasTag(String name){
#         return tags.containsKey(name) && !tags.get(name).trim().isEmpty();
#     }
# True exactly when the key exists AND its
# value is not empty after trimming whitespace
# from both ends. Java short-circuits on &&, so
# .trim() only runs when the key exists; GD
# `and` short-circuits the same way, so
# strip_edges() never runs on a missing key.
# strip_edges() is the GD spelling of Java
# .trim() (main-thread decision).
static func source_map_has_tag_state(name: String, tags: Dictionary) -> Dictionary:
	return {"has_tag": tags.has(name) and str(tags[name]).strip_edges() != ""}

# Map.getSteamID() (N2590, Map.java:161-163):
#     public String getSteamID(){
#         return tags.get("steamid");
#     }
# A pure raw lookup: no hasTag guard, no
# fallback -- Java tags.get("steamid") returns
# null when the key is absent, and GD
# Dictionary.get("steamid") returns null the
# same way. The tags key is the lowercase one
# word "steamid" -- never snaked to "steam_id"
# on the tags-key side. This is the FIRST of
# the four steam-family functions in this file,
# after the N2589 tag-chain family, in Java
# order getSteamID -> steamTitle ->
# steamDescription -> steamTag.
static func source_map_get_steam_id_state(tags: Dictionary) -> Dictionary:
	return {"steam_id": tags.get("steamid")}

# Map.steamTitle() (N2590, Map.java:192-194):
#     public String steamTitle(){
#         return name();
#     }
# A pure delegate into name() (Map.java:128-130,
# N2589), which falls back to the precomputed
# bundle value "Unknown"
# (bundle.properties:456) when the "name" tag
# is missing, empty or whitespace-only.
static func source_map_steam_title_state(tags: Dictionary, unknown_text: String) -> Dictionary:
	return {"steam_title": source_map_name_state(tags, unknown_text)["name"]}

# Map.steamDescription() (N2590, Map.java:197-199):
#     public String steamDescription(){
#         return description();
#     }
# A pure delegate into description()
# (Map.java:136-138, N2589), same fallback as
# steamTitle().
static func source_map_steam_description_state(tags: Dictionary, unknown_text: String) -> Dictionary:
	return {"steam_description": source_map_description_state(tags, unknown_text)["description"]}

# Map.steamTag() (N2590, Map.java:202-204):
#     public String steamTag(){
#         return "map";
#     }
# A trivial-default constant: the Steam publish
# tag is always "map". The function takes no
# params (the N2486/N2422 zero-param
# precedent) -- do not invent an input for it.
static func source_map_steam_tag_state() -> Dictionary:
	return {"steam_tag": "map"}

# Map.previewFile() (N2595, Map.java:74-76):
#     public Fi previewFile(){
#         return Vars.mapPreviewDirectory.child((workshop ? file.parent().name() : file.nameWithoutExtension()) + "_v2.png");
#     }
# Vars.mapPreviewDirectory is the precomputed
# global preview directory (Vars.java:232,
# assigned at Vars.java:339 from
# dataDirectory.child("previews/")) -- the frame
# carries its path String, never the live Vars.
# Fi.child() joins with the platform separator
# (arc Fi.java:732, new File(file, name)); on
# Linux that is "/". The Java File constructor
# strips a trailing separator, so the frame
# directory never ends with "/". The ternary
# picks file.parent().name() for workshop maps
# and file.nameWithoutExtension() otherwise --
# both are precomputed String inputs. This is
# the FIRST of the three path-trio functions in
# this file, after the N2590 steam family, in
# Java order previewFile -> cacheFile -> toString.
static func source_map_preview_file_state(map_preview_directory: String, workshop: bool, file_parent_name: String, file_name_without_extension: String) -> Dictionary:
	return {"preview_file": map_preview_directory + "/" + (file_parent_name if workshop else file_name_without_extension) + "_v2.png"}

# Map.cacheFile() (N2595, Map.java:78-80):
#     public Fi cacheFile(){
#         return Vars.mapPreviewDirectory.child(workshop ? file.parent().name() + "-workshop-cache.dat" : file.nameWithoutExtension() + "-cache_v2.dat");
#     }
# Same frame as previewFile(): the precomputed
# preview-directory path, the workshop flag,
# and the two precomputed name inputs. The
# workshop branch appends "-workshop-cache.dat"
# to the parent name, the non-workshop branch
# appends "-cache_v2.dat" to the name without
# extension -- the SUFFIXES differ per branch,
# so the GD ternary keeps the whole branch
# expression on each side (lazy evaluation, so
# only the taken branch is built).
static func source_map_cache_file_state(map_preview_directory: String, workshop: bool, file_parent_name: String, file_name_without_extension: String) -> Dictionary:
	return {"cache_file": map_preview_directory + "/" + (file_parent_name + "-workshop-cache.dat" if workshop else file_name_without_extension + "-cache_v2.dat")}

# Map.toString() (N2595, Map.java:247-253):
#     public String toString(){
#         return "Map{" +
#         "file='" + file + '\'' +
#         ", custom=" + custom +
#         ", tags=" + tags +
#         '}';
#     }
# `file` is a Fi -- the frame carries its path
# String. `custom` is a bool, rendered
# "true"/"false" lowercase by Java
# String.valueOf(boolean); GD str(true) is
# "true" and str(false) is "false", and
# .to_lower() pins the lowercase spelling.
# `tags` is a StringMap -- the frame carries
# the PRECOMPUTED tags_string in arc
# ObjectMap.toString() format ({k=v, k=v},
# hash-table internal order, verified at
# arc-core ObjectMap.java:638-640); GD does NOT
# reproduce hash order, so the tags are never
# joined from a Dictionary here. This is NOT
# MappableContent.toString() (ctype, `return
# name;` -- N1784): a different class, a
# different return. This is the THIRD (last) of
# the three path-trio functions in this file.
static func source_map_to_string_state(file_path: String, custom: bool, tags_string: String) -> Dictionary:
	return {"to_string": "Map{file='" + file_path + "', custom=" + str(custom).to_lower() + ", tags=" + tags_string + "}"}
