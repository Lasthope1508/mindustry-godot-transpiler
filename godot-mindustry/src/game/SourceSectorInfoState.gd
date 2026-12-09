extends RefCounted
class_name SourceSectorInfoState


# SectorInfo family (N2634, batch C8-31
# SLOT-A16 -- Tier A). Two accessors of
# mindustry.game.SectorInfo (SectorInfo.java):
# getExport (132), getImportRate (160).
# All inputs are precomputed frame values -- no live
# game object is read. Function order follows
# the Java order within the family.


# SectorInfo.sectorDataMatches(Sector) (SectorInfo.java:98-103):
#     public boolean sectorDataMatches(Sector sector){
#         if(sector.preset != null && (sector.preset.generator.map.width != lastWidth || sector.preset.generator.map.height != lastHeight)){
#             return false;
#         }
#         return Structs.eq(sector.preset == null ? null : sector.preset.name, lastPresetName);
# Frame: The frame hands the preset presence, the preset map width/height,
# the last saved width/height and the preset names already read; Structs.eq
# is a null-safe comparison and GD == is null-safe too.
static func source_sector_info_sector_data_matches_state(preset_present: bool, map_width: int, map_height: int, last_width: int, last_height: int, preset_name: Variant, last_preset_name: Variant) -> Dictionary:
	return {"matches": false if (preset_present and (map_width != last_width or map_height != last_height)) else (preset_name == last_preset_name)}

# SectorInfo.getExport(Item) (SectorInfo.java:132-134):
#     public float getExport(Item item){
#         return export.get(item, ExportStat::new).mean;
# Frame: The frame hands the precomputed mean; GD does not create a fresh ExportStat.
static func source_sector_info_get_export_state(mean: float) -> Dictionary:
	return {"export": mean}


# SectorInfo.hasExport(Item) (SectorInfo.java:136-139):
#     public boolean hasExport(Item item){
#         var exp = export.get(item);
#         return exp != null && exp.mean > 0f;
# Frame: The frame hands the export-stat presence and its precomputed mean;
# GD only evaluates the one-line boolean verbatim.
static func source_sector_info_has_export_state(present: bool, mean: float) -> Dictionary:
	return {"has_export": present and mean > 0.0}

# SectorInfo.getImportRates(Planet) (SectorInfo.java:152-157):
#     public float[] getImportRates(Planet planet){
#         if(importRateCache == null){
#             refreshImportRates(planet);
#         }
#         return importRateCache;
# Frame: The import-rate cache is precomputed (refreshImportRates is a void
# cache-mutating side effect and is NOT ported); GD echoes the array.
static func source_sector_info_get_import_rates_state(import_rates: Array) -> Dictionary:
	return {"import_rates": import_rates}

# SectorInfo.getImportRate(Planet, Item) (SectorInfo.java:160-162):
#     public float getImportRate(Planet planet, Item item){
#         return getImportRates(planet)[item.id];
# Frame: The rates array of getImportRates is precomputed; GD indexes by item.id.
static func source_sector_info_get_import_rate_state(import_rates: Array, item_id: int) -> Dictionary:
	return {"import_rate": import_rates[item_id]}


# SectorInfo + objectives x5 (N2647, batch C8-34
# SLOT-B14 -- Tier B). Three SectorInfo methods
# (SectorInfo.java:323-342), canonical-only.
# All inputs are precomputed frame values -- no live
# game object is read. Function order follows
# the Java order within the family.

# SectorInfo.exportRates() (SectorInfo.java:323-327):
#     public ObjectFloatMap<Item> exportRates(){
#         ObjectFloatMap<Item> map = new ObjectFloatMap<>();
#         export.each((item, value) -> map.put(item, value.mean));
#         return map;
#     }
# Frame: the export map arrives precomputed as an array
# of {item, mean} entries; GD builds the item -> mean
# dictionary (map.put overwrites a duplicate item).
static func source_sector_info_export_rates_state(exports: Array) -> Dictionary:
	var rates := {}
	for entry in exports:
		rates[entry["item"]] = entry["mean"]
	return {"rates": rates}


# SectorInfo.anyExports() (SectorInfo.java:329-334):
#     public boolean anyExports(){
#         if(export.size == 0) return false;
#         returnf = 0f;
#         export.each((i, e) -> returnf += e.mean);
#         return returnf >= 0.01f;
#     }
# Frame: the export means arrive precomputed as a float
# array; the scratch field `returnf` must NOT become a
# GD field -- GD sums into a local. The empty-export
# early return is the empty array.
static func source_sector_info_any_exports_state(means: Array) -> Dictionary:
	if means.is_empty():
		return {"any_exports": false}
	var total := 0.0
	for mean in means:
		total += mean
	return {"any_exports": total >= 0.01}


# SectorInfo.importStats(Planet) (SectorInfo.java:338-342):
#     public ObjectMap<Item, ExportStat> importStats(Planet planet){
#         ObjectMap<Item, ExportStat> imports = new ObjectMap<>();
#         eachImport(planet, sector -> sector.info.export.each((item, stat) -> imports.get(item, ExportStat::new).mean += stat.mean));
#         return imports;
#     }
# Frame: eachImport's sector walk arrives precomputed --
# an array of sectors, each with its export entries
# {item, mean}; GD sums the means per item across
# sectors (get-or-new then += mean, same as Java).
static func source_sector_info_import_stats_state(sectors: Array) -> Dictionary:
	var imports := {}
	for sector in sectors:
		for entry in sector["exports"]:
			var item: String = entry["item"]
			imports[item] = imports.get(item, 0.0) + entry["mean"]
	return {"imports": imports}


# SectorInfo.ExportStat.toString() (SectorInfo.java:362-364):
#         public String toString(){
#             return mean + "";
# Frame: Java Float.toString is precomputed -- GD must NOT call str() on a
# float (str(2.0) is "2", Java gives "2.0"); GD echoes the string verbatim.
static func source_sector_info_export_stat_to_string_state(mean_text: String) -> Dictionary:
	return {"to_string": mean_text}
