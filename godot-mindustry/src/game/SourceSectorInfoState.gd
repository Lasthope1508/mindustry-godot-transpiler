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

# SectorInfo import/write family (N2726, batch C8-50
# SLOT-B12 -- Tier B). Four SectorInfo methods
# (SectorInfo.java:141-351), canonical-only.
# All inputs are precomputed frame values -- no live
# game object is read. Function order follows
# the Java order within the family.

# SectorInfo.refreshImportRates(Planet) (SectorInfo.java:141-150):
#     public void refreshImportRates(Planet planet){
#         if(importRateCache == null || importRateCache.length != content.items().size){
#             importRateCache = new float[content.items().size];
#         }else{
#             Arrays.fill(importRateCache, 0f);
#         eachImport(planet, sector -> sector.info.export.each((item, stat) -> {
#             importRateCache[item.id] += stat.mean;
# Frame: cache contents/presence and items_size are
# precomputed; sectors arrive as descriptors in
# planet.sectors order with the eachImport conditions
# precomputed plus export entries. GD reallocates or
# zero-fills like Java, then accumulates export means
# of visited sectors float32; an out-of-bounds item id
# yields throws=true with the partial cache.
static func source_sector_info_refresh_import_rates_state(import_rate_cache: Array, cache_present: bool, items_size: int, sectors: Array) -> Dictionary:
	var cache: Array = []
	if not cache_present or import_rate_cache.size() != items_size:
		if items_size < 0:
			return {"import_rate_cache": cache, "throws": true}
		cache.resize(items_size)
		cache.fill(0.0)
	else:
		cache.resize(items_size)
		cache.fill(0.0)
	for sector in sectors:
		if bool(sector["has_base"]) and not bool(sector["is_self"]) and bool(sector["destination_present"]) and bool(sector["destination_is_self"]) and bool(sector["any_exports"]):
			for entry in sector["exports"]:
				var item_id := int(entry["item"])
				if item_id < 0 or item_id >= cache.size():
					return {"import_rate_cache": cache, "throws": true}
				cache[item_id] = _sector_info_f32(float(cache[item_id]) + float(entry["mean"]))
	return {"import_rate_cache": cache, "throws": false}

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


# SectorInfo.write() (SectorInfo.java:165-196):
#     public void write(){
#         if(state.rules.waveTeam.core() != null){
#             attack = true;
#             if(!state.rules.sector.planet.allowWaves){
#                 winWave = 0;
#         if(winWave <= 0 && !attack && state.rules.sector.planet.allowWaves){
#             winWave = 30;
#         if(state.rules.sector != null && state.rules.sector.preset != null && state.rules.sector.preset.captureWave > 0 && !state.rules.sector.planet.allowWaves){
#             winWave = state.rules.sector.preset.captureWave;
#         state.wave = wave;
#         state.rules.waves = waves;
#         state.rules.waveSpacing = waveSpacing;
#         state.rules.winWave = winWave;
#         state.rules.attackMode = attack;
#         CoreBuild entity = state.rules.defaultTeam.core();
#             entity.items.clear();
#             entity.items.add(items);
#             entity.items.each((i, a) -> entity.items.set(i, Mathf.clamp(a, 0, entity.storageCapacity)));
# Frame: pure state descriptor -- waveTeam core presence,
# planet allowWaves, sector/preset presence, captureWave,
# defaultTeam core presence and storageCapacity are
# precomputed. GD replays the attack/winWave branches in
# Java order and emits state/rules descriptor values plus
# the entity item list after clear+add+clamp; ItemSeq.each
# skips zero amounts. No saveInfo/settings side effects.
static func source_sector_info_write_state(attack: bool, win_wave: int, wave: int, waves: bool, wave_spacing: float, wave_team_core_present: bool, allow_waves: bool, sector_present: bool, preset_present: bool, capture_wave: int, entity_present: bool, items: Array, storage_capacity: int) -> Dictionary:
	var result_attack := attack
	var result_win_wave := win_wave
	if wave_team_core_present:
		result_attack = true
		if not allow_waves:
			result_win_wave = 0
	if result_win_wave <= 0 and not result_attack and allow_waves:
		result_win_wave = 30
	if sector_present and preset_present and capture_wave > 0 and not allow_waves:
		result_win_wave = capture_wave
	var entity_items: Array = []
	if entity_present:
		for entry in items:
			var amount := int(entry["amount"])
			if amount != 0:
				entity_items.append({"item": entry["item"], "amount": clampi(amount, 0, storage_capacity)})
	return {"attack": result_attack, "win_wave": result_win_wave, "state_wave": wave, "rules_waves": waves, "rules_wave_spacing": _sector_info_f32(wave_spacing), "rules_win_wave": result_win_wave, "rules_attack_mode": result_attack, "entity_present": entity_present, "entity_items": entity_items, "throws": false}

# SectorInfo.prepare(Sector) (SectorInfo.java:199-256,
# N2811): entity/file descriptor frame confirmed by main
# thread 2026-12-16. Items clear before the entity check,
# spawnPosition is set only while still 0, best core is
# the max block size (air without a core), lightCoverage
# sums emitting buildings plus unit radius/2, production
# means cap at raw (missing raw inserted as a fresh 0
# stat), export clears without an active launch pad,
# saveInfo always runs, beforeSaveWrite only with a
# generator.
static func source_sector_info_prepare_state(entity_present: bool, entity_items: Array, entity_pos: int, spawn_position: int, wave_spacing: float, wave: int, win_wave: int, waves: bool, attack: bool, cores: Array, entity_storage_capacity: int, spawn_count: int, preset_name: Variant, world_width: int, world_height: int, buildings: Array, unit_light_radii: Array, production: Array, raw_production: Array, pads: Array, export: Array, generator_present: bool) -> Dictionary:
	var items: Array = []
	var spawn_pos := spawn_position
	if entity_present:
		for i in range(entity_items.size()):
			items.append({"item": i, "amount": int(entity_items[i])})
		if spawn_pos == 0:
			spawn_pos = entity_pos
	var has_core := entity_present
	var best_core_type := "air"
	if has_core:
		var best_size := -2147483648
		for core in cores:
			if int(core.get("size", 0)) > best_size:
				best_size = int(core.get("size", 0))
				best_core_type = String(core.get("block", ""))
	var light_coverage := 0.0
	for build in buildings:
		if build.get("emit_light", false):
			light_coverage = _sector_info_f32(light_coverage + _sector_info_f32(float(build.get("light_radius", 0.0)) * float(build.get("efficiency", 0.0))))
	for radius in unit_light_radii:
		light_coverage = _sector_info_f32(light_coverage + _sector_info_f32(float(radius) / 2.0))
	var raw_out: Array = []
	for entry in raw_production:
		raw_out.append({"item": entry.get("item"), "mean": float(entry.get("mean", 0.0))})
	var prod_out: Array = []
	for entry in production:
		var item_id := int(entry.get("item", 0))
		var raw_mean := 0.0
		var found := false
		for raw in raw_out:
			if int(raw.get("item", -1)) == item_id:
				raw_mean = float(raw.get("mean", 0.0))
				found = true
		if not found:
			raw_out.append({"item": item_id, "mean": 0.0})
		var mean := float(entry.get("mean", 0.0))
		var capped := mean if is_nan(mean) or is_nan(raw_mean) else minf(mean, raw_mean)
		prod_out.append({"item": item_id, "mean": capped})
	var export_out: Array = export.duplicate()
	var any_active_pad := false
	for eff in pads:
		if float(eff) > 0.0:
			any_active_pad = true
	if pads.is_empty() or not any_active_pad:
		export_out = []
	var ops: Array = [["save_info"]]
	if generator_present:
		ops.append(["before_save_write"])
	return {"items": items, "spawn_position": spawn_pos, "wave_spacing": wave_spacing, "wave": wave, "win_wave": win_wave, "waves": waves, "attack": attack, "has_core": has_core, "best_core_type": best_core_type, "storage_capacity": entity_storage_capacity if entity_present else 0, "has_spawns": spawn_count > 0, "last_preset_name": preset_name, "last_width": world_width, "last_height": world_height, "light_coverage": light_coverage, "production": prod_out, "raw_production": raw_out, "export": export_out, "ops": ops}


# SectorInfo.update() (SectorInfo.java:260-295, N2811):
# entity/file descriptor frame confirmed by main thread
# 2026-12-16. Net clients return immediately; on refresh
# GD delegates the already-ported updateStats/updateDelta
# siblings in Java order, allocates null delta arrays at
# items size, caps production/export/imports means and
# fills both delta arrays with 0 last.
static func source_sector_info_update_state(net_client: bool, refresh: bool, export: Array, imports: Array, core_deltas: Variant, production_deltas: Variant, items_size: int, production: Array, raw_production: Array, import_rates: Array) -> Dictionary:
	if net_client:
		return {"ops": [], "export": export, "imports": imports, "production": production, "raw_production": raw_production, "core_deltas": core_deltas if core_deltas != null else [], "production_deltas": production_deltas if production_deltas != null else [], "early_return": true}
	var ops: Array = []
	var export_out: Array = export
	var imports_out: Array = imports
	var prod_out: Array = production
	var raw_out: Array = raw_production
	var core_out: Array = core_deltas.duplicate() if core_deltas != null else []
	var prod_deltas_out: Array = production_deltas.duplicate() if production_deltas != null else []
	if refresh:
		ops.append(["update_stats", "export"])
		export_out = source_sector_info_update_stats_state(export_out).get("stats")
		ops.append(["update_stats", "imports"])
		imports_out = source_sector_info_update_stats_state(imports_out).get("stats")
		if core_deltas == null:
			core_out = []
			core_out.resize(items_size)
			core_out.fill(0)
		if production_deltas == null:
			prod_deltas_out = []
			prod_deltas_out.resize(items_size)
			prod_deltas_out.fill(0)
		for i in range(items_size):
			ops.append(["update_delta", "production", i])
			prod_out = source_sector_info_update_delta_state(i, prod_out, core_out).get("stats")
			ops.append(["update_delta", "raw_production", i])
			raw_out = source_sector_info_update_delta_state(i, raw_out, prod_deltas_out).get("stats")
			var prod_mean := 0.0
			var raw_mean := 0.0
			for entry in prod_out:
				if int(entry.get("item", -1)) == i:
					prod_mean = float(entry.get("mean", 0.0))
			for entry in raw_out:
				if int(entry.get("item", -1)) == i:
					raw_mean = float(entry.get("mean", 0.0))
			prod_mean = prod_mean if is_nan(prod_mean) or is_nan(raw_mean) else minf(prod_mean, raw_mean)
			for entry in prod_out:
				if int(entry.get("item", -1)) == i:
					entry["mean"] = prod_mean
			for entry in export_out:
				if int(entry.get("item", -1)) == i:
					var cap := raw_mean + maxf(-prod_mean, 0.0)
					var mean := float(entry.get("mean", 0.0))
					entry["mean"] = mean if is_nan(mean) or is_nan(cap) else minf(mean, cap)
			for entry in imports_out:
				if int(entry.get("item", -1)) == i:
					var rate := float(import_rates[i]) if i < import_rates.size() else 0.0
					var mean := float(entry.get("mean", 0.0))
					entry["mean"] = mean if is_nan(mean) or is_nan(rate) else minf(mean, rate)
		ops.append(["fill", "core_deltas", 0])
		core_out.fill(0)
		ops.append(["fill", "production_deltas", 0])
		prod_deltas_out.fill(0)
	return {"ops": ops, "export": export_out, "imports": imports_out, "production": prod_out, "raw_production": raw_out, "core_deltas": core_out, "production_deltas": prod_deltas_out, "early_return": false}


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

# SectorInfo.updateDelta(Item, ObjectMap, int[]) (SectorInfo.java:311-321):
#     void updateDelta(Item item, ObjectMap<Item, ExportStat> map, int[] deltas){
#         ExportStat stat = map.get(item, ExportStat::new);
#         if(!stat.loaded){
#             stat.means.fill(stat.mean);
#             stat.loaded = true;
#         stat.means.add(deltas[item.id]);
#         stat.mean = stat.means.rawMean();
# Frame: ExportStat descriptors as N2716 plus the deltas
# array. GD get-or-new appends a fresh stat, fills the
# WindowedMean(60) when unloaded (added=window, last
# untouched), adds deltas[item_id] as a float32 sample
# (negative allowed -- no max clamp, unlike updateStats)
# and sets mean=rawMean; counter is not reset. An
# out-of-bounds delta yields throws=true with the
# get-or-new/fill mutation kept, like Java.
static func source_sector_info_update_delta_state(item_id: int, stats: Array, deltas: Array) -> Dictionary:
	var result: Array = []
	var target: Dictionary = {}
	var found := false
	for entry in stats:
		var copy := _sector_info_copy_stat(entry)
		if int(copy["item"]) == item_id and not found:
			target = copy
			found = true
		result.append(copy)
	if not found:
		target = _sector_info_fresh_stat(item_id)
		result.append(target)
	var means: Array = target["means"]
	if not bool(target["loaded"]):
		means.fill(_sector_info_f32(float(target["mean"])))
		target["added"] = means.size()
		target["loaded"] = true
	if item_id < 0 or item_id >= deltas.size():
		return {"stats": result, "throws": true}
	var added := int(target["added"])
	var last := int(target["last"])
	if added < means.size():
		added += 1
	means[last] = _sector_info_f32(float(int(deltas[item_id])))
	last += 1
	if last > means.size() - 1:
		last = 0
	target["added"] = added
	target["last"] = last
	target["mean"] = _sector_info_windowed_raw_mean(means, added, last)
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


# SectorInfo.eachImport(Planet, Cons) (SectorInfo.java:345-351):
#     public void eachImport(Planet planet, Cons<Sector> cons){
#         for(Sector sector : planet.sectors){
#             Sector dest = sector.info.destination;
#             if(sector.hasBase() && sector.info != this && dest != null && dest.info == this && sector.info.anyExports()){
#                 cons.get(sector);
# Frame: sectors arrive as descriptors in planet.sectors
# order with has_base, is_self, destination_present,
# destination_is_self and any_exports precomputed; GD
# evaluates the five conditions in Java order and returns
# the visited sector ids.
static func source_sector_info_each_import_state(sectors: Array) -> Dictionary:
	var visited: Array = []
	for sector in sectors:
		if bool(sector["has_base"]) and not bool(sector["is_self"]) and bool(sector["destination_present"]) and bool(sector["destination_is_self"]) and bool(sector["any_exports"]):
			visited.append(sector["sector"])
	return {"visited": visited, "throws": false}


# SectorInfo.ExportStat.toString() (SectorInfo.java:362-364):
#         public String toString(){
#             return mean + "";
# Frame: Java Float.toString is precomputed -- GD must NOT call str() on a
# float (str(2.0) is "2", Java gives "2.0"); GD echoes the string verbatim.
static func source_sector_info_export_stat_to_string_state(mean_text: String) -> Dictionary:
	return {"to_string": mean_text}
