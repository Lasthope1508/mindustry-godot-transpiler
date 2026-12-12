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

# SectorInfo handle + updateStats family (N2716, batch C8-48
# SLOT-B2 -- Tier B). Six SectorInfo methods
# (SectorInfo.java:106-308), canonical-only.
# All inputs are precomputed frame values -- no live
# game object is read. Function order follows
# the Java order within the family. ExportStat entries
# arrive as dictionaries {item, counter, mean, loaded,
# means, added, last}: means is the WindowedMean(60)
# values array, added/last its addedValues/lastValue.
# GD returns updated copies; inputs are not mutated.


static func _sector_info_f32(value: float) -> float:
	return PackedFloat32Array([value])[0]


static func _sector_info_copy_stat(entry: Dictionary) -> Dictionary:
	return {"item": entry["item"], "counter": entry["counter"], "mean": entry["mean"], "loaded": entry["loaded"], "means": (entry["means"] as Array).duplicate(), "added": entry["added"], "last": entry["last"]}


static func _sector_info_fresh_stat(item_id: int) -> Dictionary:
	var means: Array = []
	means.resize(60)
	means.fill(0.0)
	return {"item": item_id, "counter": 0.0, "mean": 0.0, "loaded": false, "means": means, "added": 0, "last": 0}


static func _sector_info_handle_stat_amount(stats: Array, item_id: int, amount: int) -> Array:
	var result: Array = []
	var found := false
	for entry in stats:
		var copy := _sector_info_copy_stat(entry)
		if int(copy["item"]) == item_id and not found:
			copy["counter"] = _sector_info_f32(float(copy["counter"]) + float(amount))
			found = true
		result.append(copy)
	if not found:
		var fresh := _sector_info_fresh_stat(item_id)
		fresh["counter"] = _sector_info_f32(float(amount))
		result.append(fresh)
	return result


static func _sector_info_windowed_raw_mean(values: Array, added: int, last: int) -> float:
	if added >= values.size():
		var total := 0.0
		for value in values:
			total = _sector_info_f32(total + float(value))
		return _sector_info_f32(total / float(values.size()))
	if added == 0:
		return 0.0
	var partial := 0.0
	for i in range(last):
		partial = _sector_info_f32(partial + float(values[i]))
	return _sector_info_f32(partial / float(added))


# SectorInfo.handleCoreItem(Item, int) (SectorInfo.java:106-109):
#     public void handleCoreItem(Item item, int amount){
#         if(coreDeltas == null) coreDeltas = new int[content.items().size];
#         coreDeltas[item.id] += amount;
# Frame: an empty core_deltas array stands for the null field;
# GD allocates a zeroed items_size array like Java, then adds
# with int32 wrap. Out-of-bounds item_id yields throws=true
# with the (possibly freshly allocated) array.
static func source_sector_info_handle_core_item_state(core_deltas: Array, items_size: int, item_id: int, amount: int) -> Dictionary:
	var deltas: Array = []
	if core_deltas.is_empty():
		if items_size < 0:
			return {"core_deltas": deltas, "throws": true}
		deltas.resize(items_size)
		deltas.fill(0)
	else:
		deltas = core_deltas.duplicate()
	if item_id < 0 or item_id >= deltas.size():
		return {"core_deltas": deltas, "throws": true}
	deltas[item_id] = wrapi(int(deltas[item_id]) + amount, -2147483648, 2147483648)
	return {"core_deltas": deltas, "throws": false}

# SectorInfo.handleProduction(Item, int) (SectorInfo.java:112-115):
#     public void handleProduction(Item item, int amount){
#         if(productionDeltas == null) productionDeltas = new int[content.items().size];
#         productionDeltas[item.id] += amount;
# Frame: an empty production_deltas array stands for the null
# field; same allocation, int32 wrap and throws envelope as
# handleCoreItem above.
static func source_sector_info_handle_production_state(production_deltas: Array, items_size: int, item_id: int, amount: int) -> Dictionary:
	var deltas: Array = []
	if production_deltas.is_empty():
		if items_size < 0:
			return {"production_deltas": deltas, "throws": true}
		deltas.resize(items_size)
		deltas.fill(0)
	else:
		deltas = production_deltas.duplicate()
	if item_id < 0 or item_id >= deltas.size():
		return {"production_deltas": deltas, "throws": true}
	deltas[item_id] = wrapi(int(deltas[item_id]) + amount, -2147483648, 2147483648)
	return {"production_deltas": deltas, "throws": false}

# SectorInfo.handleItemExport(ItemStack) (SectorInfo.java:118-120):
#     public void handleItemExport(ItemStack stack){
#         handleItemExport(stack.item, stack.amount);
# Frame: stack.item/stack.amount arrive precomputed as
# item_id/amount; GD delegates to the sibling
# handleItemExport(Item, int) port below, like Java.
static func source_sector_info_handle_item_export_stack_state(export: Array, item_id: int, amount: int) -> Dictionary:
	return source_sector_info_handle_item_export_state(export, item_id, amount)

# SectorInfo.handleItemExport(Item, int) (SectorInfo.java:123-125):
#     public void handleItemExport(Item item, int amount){
#         export.get(item, ExportStat::new).counter += amount;
# Frame: the export map arrives as an entry array in
# frame-supplied order; GD get-or-new appends a fresh
# ExportStat when absent and adds amount to the float
# counter with float32 narrowing.
static func source_sector_info_handle_item_export_state(export: Array, item_id: int, amount: int) -> Dictionary:
	return {"export": _sector_info_handle_stat_amount(export, item_id, amount), "throws": false}

# SectorInfo.handleItemImport(Item, int) (SectorInfo.java:128-130):
#     public void handleItemImport(Item item, int amount){
#         imports.get(item, ExportStat::new).counter += amount;
# Frame: the imports map arrives as an entry array in
# frame-supplied order; same get-or-new counter add as
# handleItemExport above.
static func source_sector_info_handle_item_import_state(imports: Array, item_id: int, amount: int) -> Dictionary:
	return {"imports": _sector_info_handle_stat_amount(imports, item_id, amount), "throws": false}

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


# SectorInfo.updateStats(ObjectMap) (SectorInfo.java:297-309):
#     void updateStats(ObjectMap<Item, ExportStat> map){
#         map.each((item, stat) -> {
#             if(!stat.loaded){
#                 stat.means.fill(stat.mean);
#                 stat.loaded = true;
#             stat.means.add(Math.max(stat.counter, 0));
#             stat.counter = 0;
#             stat.mean = stat.means.rawMean();
# Frame: the map arrives as an entry array in frame-supplied
# iteration order (per-entry updates are independent, output
# keeps input order). GD replays arc WindowedMean semantics:
# fill sets added=window without touching last, add writes at
# last and wraps, rawMean sums the full window when full else
# values[0:last]/added -- all float32. Math.max(counter, 0)
# keeps NaN and maps -0.0 to +0.0.
static func source_sector_info_update_stats_state(stats: Array) -> Dictionary:
	var result: Array = []
	for entry in stats:
		var stat := _sector_info_copy_stat(entry)
		var means: Array = stat["means"]
		if not bool(stat["loaded"]):
			means.fill(_sector_info_f32(float(stat["mean"])))
			stat["added"] = means.size()
			stat["loaded"] = true
		var counter := float(stat["counter"])
		var sample := counter
		if not is_nan(counter) and counter < 0.0:
			sample = 0.0
		if sample == 0.0:
			sample = 0.0
		var added := int(stat["added"])
		var last := int(stat["last"])
		if added < means.size():
			added += 1
		means[last] = _sector_info_f32(sample)
		last += 1
		if last > means.size() - 1:
			last = 0
		stat["added"] = added
		stat["last"] = last
		stat["counter"] = 0.0
		stat["mean"] = _sector_info_windowed_raw_mean(means, added, last)
		result.append(stat)
	return {"stats": result, "throws": false}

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
