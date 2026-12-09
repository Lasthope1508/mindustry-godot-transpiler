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


# SectorInfo.ExportStat.toString() (SectorInfo.java:362-364):
#         public String toString(){
#             return mean + "";
# Frame: Java Float.toString is precomputed -- GD must NOT call str() on a
# float (str(2.0) is "2", Java gives "2.0"); GD echoes the string verbatim.
static func source_sector_info_export_stat_to_string_state(mean_text: String) -> Dictionary:
	return {"to_string": mean_text}
