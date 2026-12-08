extends RefCounted
class_name SourceSectorInfoState


# SectorInfo family (N2634, batch C8-31
# SLOT-A16 -- Tier A). Two accessors of
# mindustry.game.SectorInfo (SectorInfo.java):
# getExport (132), getImportRate (160).
# All inputs are precomputed frame values -- no live
# game object is read. Function order follows
# the Java order within the family.


# SectorInfo.getExport(Item) (SectorInfo.java:132-134):
#     public float getExport(Item item){
#         return export.get(item, ExportStat::new).mean;
# Frame: The frame hands the precomputed mean; GD does not create a fresh ExportStat.
static func source_sector_info_get_export_state(mean: float) -> Dictionary:
	return {"export": mean}


# SectorInfo.getImportRate(Planet, Item) (SectorInfo.java:160-162):
#     public float getImportRate(Planet planet, Item item){
#         return getImportRates(planet)[item.id];
# Frame: The rates array of getImportRates is precomputed; GD indexes by item.id.
static func source_sector_info_get_import_rate_state(import_rates: Array, item_id: int) -> Dictionary:
	return {"import_rate": import_rates[item_id]}
