extends RefCounted
class_name SourceContentRegistryRuntimeState

static func source_item_catalog_state(content_catalog: Object) -> Dictionary:
	var items: Array = content_catalog.call("get_many", "item")
	var item_facts_by_name: Dictionary = {}
	var item_facts_by_field: Dictionary = {}
	var item_names_by_id: Array = []
	for index in range(items.size()):
		var item = items[index]
		assert(not item_facts_by_name.has(item.id) and not item_facts_by_field.has(item.field))
		var facts := {"id": index, "hardness": item.hardness, "low_priority": item.low_priority}
		item_facts_by_name[item.id] = facts
		item_facts_by_field[item.field] = facts
		item_names_by_id.append(item.id)
	return {"item_facts_by_name": item_facts_by_name, "item_facts_by_field": item_facts_by_field, "item_names_by_id": item_names_by_id}

static func source_liquid_catalog_state(content_catalog: Object) -> Dictionary:
	var liquids: Array = content_catalog.call("get_many", "liquid")
	var content_liquid_ids: Array = []
	var liquid_id_by_name: Dictionary = {}
	for index in range(liquids.size()):
		content_liquid_ids.append(index)
		liquid_id_by_name[liquids[index].id] = index
	return {"content_liquid_ids": content_liquid_ids, "liquid_id_by_name": liquid_id_by_name}

# TeamEntry.displayExtra(Table) (N2924,
# TeamEntry.java:21-24): presentation-descriptor;
# the table chain is modeled as ops in exact
# Java order. The text is the bundle key built by
# string concatenation, so a null name becomes
# the literal null text instead of throwing; the
# leading at-sign is left for the label bundle
# lookup in the callee, never resolved here. A
# null table throws at the add call after the
# text was already built. Before getContentType
# (26) in Java order.
static func source_team_entry_display_extra_state(table: Variant, name: Variant, chain_throws: bool) -> Dictionary:
	var name_text: String = "null" if name == null else str(name)
	var text: String = "@team." + name_text + ".log"
	if table == null:
		return {"text": text, "ops": [], "thrown_error": "NullPointerException", "thrown_stage": "table_add"}
	var ops: Array = [["add", text]]
	if chain_throws:
		return {"text": text, "ops": ops, "thrown_error": "ChainThrow", "thrown_stage": "table_chain"}
	ops.append(["pad", 6])
	ops.append(["pad_top", 20])
	ops.append(["width", 400.0])
	ops.append(["wrap"])
	ops.append(["fill_x"])
	return {"text": text, "ops": ops, "thrown_error": null, "thrown_stage": null}

# TeamEntry.getContentType() (N2493, TeamEntry.java:27-29):
#     @Override
#     public ContentType getContentType(){
#         return ContentType.team;
#     }
# The constant enum ContentType.team, modeled by its
# qualified Java name string (the N1319 precedent:
# Block.getContentType() returns the block constant
# the same way).
# ContentType.team is the enum constant with folderName
# "teams" and contentClass TeamEntry.class
# (ContentType.java:27). No UnlockableContent/TeamEntry GD
# file exists, so this lives in the content registry
# runtime state, home of the content catalog state
# functions that classify content for the database
# TeamEntry serves.
static func source_team_entry_get_content_type_state() -> Dictionary:
	return {"content_type": "ContentType.team"}

# Item.getContentType() (N2581, Item.java:119-121):
#     @Override
#     public ContentType getContentType(){
#         return ContentType.item;
#     }
# The constant enum ContentType.item, modeled by its
# qualified Java name string (the N1319/N2493 precedent:
# Block.getContentType() returns the block constant,
# TeamEntry.getContentType() returns "ContentType.team").
# ContentType.item is the enum constant with folderName
# "items" and contentClass Item.class
# (ContentType.java:11). First of the five N2581 bundled
# getContentType() overrides (ordinal 0), right after the
# N2493 team_entry function.
static func source_item_get_content_type_state() -> Dictionary:
	return {"content_type": "ContentType.item"}

# Liquid.getContentType() (N2581, Liquid.java:189-191):
#     @Override
#     public ContentType getContentType(){
#         return ContentType.liquid;
#     }
# The constant enum ContentType.liquid, modeled by its
# qualified Java name string (the N1319/N2493 precedent).
# ContentType.liquid is the enum constant with folderName
# "liquids" and contentClass Liquid.class
# (ContentType.java:15). Second of the five N2581 bundled
# getContentType() overrides (ordinal 4), after Item.
# This function ports ONLY getContentType: it does not
# touch the hidden/flammability fields or
# canExtinguish/barColor/getAnimationFrame/willBoil.
static func source_liquid_get_content_type_state() -> Dictionary:
	return {"content_type": "ContentType.liquid"}

# StatusEffect.getContentType() (N2581, StatusEffect.java:249-251):
#     @Override
#     public ContentType getContentType(){
#         return ContentType.status;
#     }
# The constant enum ContentType.status, modeled by its
# qualified Java name string (the N1319/N2493 precedent).
# ContentType.status is the enum constant with folderName
# "statuses" and contentClass StatusEffect.class
# (ContentType.java:16). Third of the five N2581 bundled
# getContentType() overrides (ordinal 5), after Liquid.
# This function ports ONLY getContentType: it does not
# touch isHidden()/toString() or the show field.
static func source_status_effect_get_content_type_state() -> Dictionary:
	return {"content_type": "ContentType.status"}

# UnitType.getContentType() (N2581, UnitType.java:1454-1456):
#     @Override
#     public ContentType getContentType(){
#         return ContentType.unit;
#     }
# The constant enum ContentType.unit, modeled by its
# qualified Java name string (the N1319/N2493 precedent).
# ContentType.unit is the enum constant with folderName
# "units" and contentClass UnitType.class
# (ContentType.java:17). Fourth of the five N2581 bundled
# getContentType() overrides (ordinal 6), after
# StatusEffect. This function ports ONLY getContentType:
# it does NOT touch UnitType.supportsEnv(int) -- a REAL
# TWIN of N1631 (Block.supportsEnv), twin-pending and
# forbidden without separate twin approval.
static func source_unit_type_get_content_type_state() -> Dictionary:
	return {"content_type": "ContentType.unit"}

# Weather.getContentType() (N2581, Weather.java:273-275):
#     @Override
#     public ContentType getContentType(){
#         return ContentType.weather;
#     }
# The constant enum ContentType.weather, modeled by its
# qualified Java name string (the N1319/N2493 precedent).
# ContentType.weather is the enum constant with folderName
# "weather" and contentClass Weather.class
# (ContentType.java:18). Fifth of the five N2581 bundled
# getContentType() overrides (ordinal 7), after UnitType.
# This function ports ONLY getContentType: it does not
# touch isHidden() (returns the constant true) or
# createWeather/create (live-path).
static func source_weather_get_content_type_state() -> Dictionary:
	return {"content_type": "ContentType.weather"}

# SectorPreset.getContentType() (N2582, SectorPreset.java:128-130):
#     @Override
#     public ContentType getContentType(){
#         return ContentType.sector;
#     }
# The constant enum ContentType.sector, modeled by its
# qualified Java name string (the N1319/N2493 precedent:
# Block.getContentType() returns the block constant,
# TeamEntry.getContentType() returns the team constant).
# ContentType.sector is the enum constant with folderName
# "sectors" and contentClass SectorPreset.class
# (ContentType.java:20). First of the three N2582 bundled
# getContentType() overrides (ordinal 9), right after the
# N2581 weather function -- N2582 closes the family 8/8.
# This function ports ONLY getContentType: it does not
# touch isHidden() (returns description == null, a spare).
static func source_sector_preset_get_content_type_state() -> Dictionary:
	return {"content_type": "ContentType.sector"}

# ErrorContent.getContentType() (N2582, ErrorContent.java:8-10):
#     @Override
#     public ContentType getContentType(){
#         return ContentType.error;
#     }
# The constant enum ContentType.error, modeled by its
# qualified Java name string (the N1319/N2493 precedent).
# ContentType.error is the enum constant with no
# folderName/contentClass (ContentType.java:23).
# Second of the three N2582 bundled getContentType()
# overrides (ordinal 12), after SectorPreset.
# This function ports ONLY getContentType: it does not
# model the parse-failure fallback logic ErrorContent
# stands for (class doc: replaces anything that failed
# to parse). ErrorContent.java has no other method.
static func source_error_content_get_content_type_state() -> Dictionary:
	return {"content_type": "ContentType.error"}

# Planet.getContentType() (N2582, Planet.java:525-527):
#     @Override
#     public ContentType getContentType(){
#         return ContentType.planet;
#     }
# The constant enum ContentType.planet, modeled by its
# qualified Java name string (the N1319/N2493 precedent).
# ContentType.planet is the enum constant with folderName
# "planets" and contentClass Planet.class
# (ContentType.java:24). Third of the three N2582 bundled
# getContentType() overrides (ordinal 13), after
# ErrorContent -- N2582 closes the family 8/8.
# This function ports ONLY getContentType: it does NOT
# touch isHidden() (returns the constant true, a spare)
# right before it or visible() (a spare) right after
# it in the file.
static func source_planet_get_content_type_state() -> Dictionary:
	return {"content_type": "ContentType.planet"}

# Publishable.extraTags() (N2817, Publishable.java:29-31):
# interface default returning a brand-new empty
# Seq with capacity 0 on every call -- not a shared
# constant, so callers may add to it safely.
static func source_publishable_extra_tags_state() -> Dictionary:
	return {"tags": [], "capacity": 0}


# Publishable.hasSteamID() (N2817, Publishable.java:33-35):
# getSteamID() != null && Vars.steam, short-circuit --
# when the id is null the steam flag is never read
# (steam_checked pins it). An empty-string id is
# non-null and counts; a present id on a non-steam
# build still returns false.
static func source_publishable_has_steam_id_state(steam_id: Variant, steam: bool) -> Dictionary:
	var steam_checked: bool = steam_id != null
	return {"has_steam_id": steam_checked and steam, "steam_checked": steam_checked}


# Publishable.prePublish() (N2817, Publishable.java:39-41):
# interface default returning constant true --
# publishing may proceed unless an override vetoes.
static func source_publishable_pre_publish_state() -> Dictionary:
	return {"pre_publish": true}


# Content.removeContent() (N2817, Content.java:33):
# empty base hook, called when content is removed
# in a data patch; overrides do the real work.
static func source_content_remove_content_state() -> Dictionary:
	return {"ops": []}


# Content.init() (N2817, Content.java:36): empty
# base hook, called after all content and modules
# are created; overrides do the real work.
static func source_content_init_state() -> Dictionary:
	return {"ops": []}


# Content.load() (N2817, Content.java:48): empty
# base hook, called after init on non-headless
# versions for regions/texture data.
static func source_content_load_state() -> Dictionary:
	return {"ops": []}


# Content.hasErrored() (N2598, Content.java:54-56):
#     /** @return whether an error occurred during mod loading. */
#     public boolean hasErrored(){
#         return minfo.error != null;
#     }
# A pure field-presence read: the frame passes only
# the precomputed bool presence of minfo.error
# (ModContentInfo.error, Content.java:83, null when
# no error occurred), never a live ModContentInfo
# object -- minfo is a field of Content
# (Content.java:16). First of the three N2598
# bundled minfo methods, right after the N2582
# planet function -- N2598 ports the Content minfo
# trio (hasErrored/isVanilla/isModded).
# This function ports ONLY hasErrored: it does not
# touch isVanilla() (N2598 C2, right after it) or
# isHidden() (N2583, a spare family for C8-21).
static func source_content_has_errored_state(error_present: bool) -> Dictionary:
	return {"has_errored": error_present}

# Content.isVanilla() (N2598, Content.java:59-61):
#     /** @return whether this is content from the base game. */
#     public boolean isVanilla(){
#         return minfo.mod == null;
#     }
# A pure field-presence read: the frame passes only
# the precomputed bool presence of minfo.mod
# (ModContentInfo.mod, Content.java:80, null when
# the content is from the base game), never a live
# ModContentInfo object. Second of the three N2598
# bundled minfo methods, right after hasErrored.
# This function ports ONLY isVanilla: it does not
# touch hasErrored() (N2598 C1, right before it)
# or isModded() (N2598 C3, right after it, which
# delegates into this function).
static func source_content_is_vanilla_state(mod_present: bool) -> Dictionary:
	return {"is_vanilla": not mod_present}

# Content.isModded() (N2598, Content.java:64-66):
#     /** @return whether this content is from a mod. */
#     public boolean isModded(){
#         return !isVanilla();
#     }
# A pure delegate into isVanilla() on the same
# object: the GD function delegates into the GD C2
# function source_content_is_vanilla_state and
# negates its is_vanilla result (the N2589 Map
# tag-chain delegate shape: the callee is read
# through its returned Dictionary, never
# re-implemented). Third of the three N2598 bundled
# minfo methods, right after isVanilla.
# This function ports ONLY isModded: it does not
# touch isVanilla() (N2598 C2, its callee) or
# isHidden() (N2583, right after it in the file).
static func source_content_is_modded_state(mod_present: bool) -> Dictionary:
	return {"is_modded": not source_content_is_vanilla_state(mod_present)["is_vanilla"]}

# Category.prev() (N2599, Category.java:27-29):
#     public Category prev(){
#         return all[(ordinal() - 1 + all.length) % all.length];
#     }
# A pure enum step-back: the frame passes only the
# precomputed int `ordinal` of the receiver (0..9
# in Category declaration order), never a live
# Category enum. The 10 names live in exact enum
# order in the function (turret, production,
# distribution, liquid, power, defense, crafting,
# units, effect, logic -- Category.java:4-22, all
# = values() at Category.java:24) and the result
# is the NAME as a String, not the ordinal int
# (the ContentType string precedent). First of
# the four N2599 bundled methods, right after
# the N2598 minfo trio.
# This function ports ONLY prev: it does not
# touch next() (N2599 D2, right after it).
static func source_category_prev_state(ordinal: int) -> Dictionary:
	var names: Array[String] = ["turret", "production", "distribution", "liquid", "power", "defense", "crafting", "units", "effect", "logic"]
	return {"prev": names[(ordinal - 1 + 10) % 10]}

# Category.next() (N2599, Category.java:31-33):
#     public Category next(){
#         return all[(ordinal() + 1) % all.length];
#     }
# A pure enum step-forward: the frame passes only
# the precomputed int `ordinal` of the receiver
# (0..9 in Category declaration order), never a
# live Category enum. The 10 names live in exact
# enum order in the function and the result is
# the NAME as a String, not the ordinal int.
# Second of the four N2599 bundled methods,
# right after prev.
# This function ports ONLY next: it does not
# touch prev() (N2599 D1, right before it) or
# showUnlock() (N2599 D3/D4, right after it).
static func source_category_next_state(ordinal: int) -> Dictionary:
	var names: Array[String] = ["turret", "production", "distribution", "liquid", "power", "defense", "crafting", "units", "effect", "logic"]
	return {"next": names[(ordinal + 1) % 10]}

# StatusEffect.showUnlock() (N2599, StatusEffect.java:140-142):
#     @Override
#     public boolean showUnlock(){
#         return false;
#     }
# A zero-param constant override of the
# UnlockableContent base default (N2599 D4,
# which returns true): status effects never
# show an unlock toast. Third of the four
# N2599 bundled methods, right after next.
# This function ports ONLY the StatusEffect
# override: it does not touch the base
# UnlockableContent.showUnlock() (N2599 D4,
# right after it).
static func source_status_effect_show_unlock_state() -> Dictionary:
	return {"show_unlock": false}

# StatusEffect.update(Unit, StatusEntry) (N2802,
# StatusEffect.java:145-168): per-tick damage/heal,
# interval damage with modulo carry, and the
# client-side effect spawn gate. Frame: entity/
# chance-value descriptor confirmed by the main
# thread at numbering 2026-12-16 (research C8-39
# SLOT-B7, precedent noise/Rand-value
# N2785-N2787): Mathf.chanceDelta(effectChance),
# Mathf.range(hitSize/2), Tmp.v1.rnd and
# unit.inFogTo(player.team()) arrive precomputed;
# GD keeps the Java gate order and pins which
# legs were consulted (chance_checked only when
# not headless and effect is not Fx.none;
# fog_checked only when the chance leg passed).
# TRAP (continuous pierce unscaled): damage > 0
# calls damageContinuousPierce(damage) with NO
# delta factor, while the heal leg scales by
# Time.delta. TRAP (modulo carry): interval
# overflow keeps damageTime % intervalDamageTime
# in float32, it does not reset to zero.
static func source_status_effect_update_state(damage: float, interval_damage_time: float, interval_damage: float, interval_damage_pierce: bool, entry_damage_time: float, delta: float, headless: bool, effect_none: bool, chance_delta: bool, in_fog: bool, hit_size: float, range_value: float, rnd_x: float, rnd_y: float, unit_x: float, unit_y: float, color: Variant, parentize_effect: bool, unit: Variant) -> Dictionary:
	var ops: Array = []
	var packed := PackedFloat32Array([damage, entry_damage_time, delta])
	if packed[0] > 0.0:
		ops.append({"op": "damage_continuous_pierce", "amount": packed[0]})
	elif packed[0] < 0.0:
		var heal := PackedFloat32Array([-1.0 * packed[0] * packed[2]])
		ops.append({"op": "heal", "amount": heal[0]})
	var damage_time: float = packed[1]
	if interval_damage_time > 0.0:
		var acc := PackedFloat32Array([damage_time + packed[2]])
		damage_time = acc[0]
		if damage_time >= interval_damage_time:
			var rem := PackedFloat32Array([fmod(damage_time, interval_damage_time)])
			damage_time = rem[0]
			ops.append({"op": "damage_pierce" if interval_damage_pierce else "damage", "amount": interval_damage})
	var chance_checked: bool = false
	var fog_checked: bool = false
	if not headless and not effect_none:
		chance_checked = true
		if chance_delta:
			fog_checked = true
			if not in_fog:
				ops.append({"op": "rnd", "range": range_value, "x": rnd_x, "y": rnd_y})
				var pos := PackedFloat32Array([unit_x + rnd_x, unit_y + rnd_y])
				ops.append({"op": "effect_at", "x": pos[0], "y": pos[1], "rotation": 0, "color": color, "parent": unit if parentize_effect else null})
	return {"ops": ops, "damage_time": damage_time, "chance_checked": chance_checked, "fog_checked": fog_checked}

# StatusEffect.onRemoved(Unit) (N2817,
# StatusEffect.java:171-173): empty base hook,
# called when the status effect is removed; the
# unit is never touched and null does not throw.
static func source_status_effect_on_removed_state(unit: Variant) -> Dictionary:
	return {"ops": [], "unit": unit}


# StatusEffect.trans(StatusEffect,TransitionHandler)
# (N2864, StatusEffect.java:175-177): descriptor put into
# transitions, overwriting any existing handler for the
# effect; null effect/handler are stored as-is.
static func source_status_effect_trans_state(transitions: Dictionary, effect: Variant, handler: Variant) -> Dictionary:
	var new_transitions: Dictionary = transitions.duplicate()
	var overwritten: bool = transitions.has(effect)
	new_transitions[effect] = handler
	return {"transitions": new_transitions, "ops": [["put", effect, handler]], "overwritten": overwritten}


# StatusEffect.affinity(StatusEffect,TransitionHandler)
# (N2871, StatusEffect.java:179-183): descriptor;
# affinities are ObjectSets, so a duplicate add is a
# no-op and a null add returns false, then
# effect.affinities throws NullPointerException and
# trans never runs. On success both directions
# register before trans overwrites transitions[effect].
static func source_status_effect_affinity_state(self_effect: Variant, effect: Variant, handler: Variant, affinities: Array, effect_affinities: Variant, transitions: Dictionary) -> Dictionary:
	var new_affinities: Array = affinities.duplicate()
	var new_transitions: Dictionary = transitions.duplicate()
	var ops: Array = [["affinities_add", effect]]
	if effect != null and not new_affinities.has(effect):
		new_affinities.append(effect)
	if effect == null:
		return {"affinities": new_affinities, "effect_affinities": effect_affinities, "transitions": new_transitions, "ops": ops, "error": "NullPointerException: Cannot read field affinities because effect is null"}
	var new_effect_affinities: Array = []
	if effect_affinities is Array:
		new_effect_affinities = effect_affinities.duplicate()
	ops.append(["effect_affinities_add", self_effect])
	if not new_effect_affinities.has(self_effect):
		new_effect_affinities.append(self_effect)
	ops.append(["trans", effect, handler])
	new_transitions[effect] = handler
	return {"affinities": new_affinities, "effect_affinities": new_effect_affinities, "transitions": new_transitions, "ops": ops, "error": null}

# StatusEffect.opposite(StatusEffect...) (N2816,
# StatusEffect.java:185-190): registers both directions
# per vararg in Java order -- handleOpposite(other) then
# other.handleOpposite(this). Descriptor ops only; the
# callee body is source_status_effect_handle_opposite_state
# below. TRAP (null element): handleOpposite(null) runs
# first, then null.handleOpposite(this) throws
# NullPointerException and later varargs are never
# reached -- ops pin the executed prefix and error
# carries the envelope. Empty varargs is a no-op.
static func source_status_effect_opposite_state(self_effect: Variant, effects: Array) -> Dictionary:
	var ops: Array = []
	for other in effects:
		ops.append(["handle_opposite", self_effect, other])
		if other == null:
			return {"ops": ops, "error": "NullPointerException: Cannot invoke handleOpposite because other is null"}
		ops.append(["handle_opposite", other, self_effect])
	return {"ops": ops, "error": null}

# StatusEffect.handleOpposite(StatusEffect) (N2816,
# StatusEffect.java:192-201): opposites.add(other) on
# the ObjectSet (duplicate add is a no-op), then
# trans(other, handler) overwrites transitions[other].
# The handler lambda runs here in descriptor form:
# result.time -= time * 0.5f in float32; if the reduced
# time is <= 0f (boundary inclusive -- exactly 0 and
# zero incoming time both reset) result.time = time
# and result.effect = other, else the effect is
# unchanged. TRAP (half): only half the incoming time
# is subtracted, not the full time.
static func source_status_effect_handle_opposite_state(self_effect: Variant, other: Variant, opposites: Array, transitions: Dictionary, result_time: float, time: float) -> Dictionary:
	if not opposites.has(other):
		opposites.append(other)
	transitions[other] = {"kind": "opposite_transition", "other": other}
	var packed := PackedFloat32Array([result_time, time])
	var reduced := PackedFloat32Array([packed[0] - packed[1] * 0.5])
	var reset: bool = reduced[0] <= 0.0
	return {"opposites": opposites, "transitions": transitions, "ops": [["opposites_add", other], ["trans", other]], "transition_time": packed[1] if reset else reduced[0], "transition_effect": other if reset else self_effect, "transition_reset": reset}

# UnlockableContent.onUnlock() (N2817,
# UnlockableContent.java:225-226): empty base hook,
# called when the content is unlocked so related
# content can unlock too; subclasses override.
static func source_unlockable_content_on_unlock_state() -> Dictionary:
	return {"ops": []}


# UnlockableContent.showUnlock() (N2599, UnlockableContent.java:234-236):
#     public boolean showUnlock(){
#         return true;
#     }
# A zero-param constant base default: an unlock
# notification toast is shown for unlockable
# content unless an override says otherwise
# (StatusEffect.showUnlock, N2599 D3, returns
# false). Fourth and last of the four N2599
# bundled methods, right after the StatusEffect
# override. Do not confuse it with
# UnlockableContent.isHidden() (a spare, C8-24
# section 7 S3 -- a different method).
# This function ports ONLY showUnlock: it does
# not touch isHidden() or logicVisible()
# (UnlockableContent.java:238-240).
static func source_unlockable_content_show_unlock_state() -> Dictionary:
	return {"show_unlock": true}

# Item.isOnPlanet(Planet) (N2651, Item.java:61-64):
#     @Override
#     public boolean isOnPlanet(Planet planet){
#         //hidden items should not appear on any planet's resource selection screen
#         return super.isOnPlanet(planet) && !hidden;
#     }
# Frame: the super call (UnlockableContent.isOnPlanet,
# ported N2605) and the `hidden` field are both
# precomputed bools; GD only ANDs them. First of the
# thirteen N2651 bundled methods (Item.java:61), right
# before isHidden (Item.java:67) in Java order. This
# function ports ONLY isOnPlanet: it does not touch
# the super method itself (N2605) or isHidden (N2583).
static func source_item_is_on_planet_state(super_is_on_planet: bool, hidden: bool) -> Dictionary:
	return {"is_on_planet": super_is_on_planet and not hidden}

# Item.isHidden() (N2583, Item.java:67-69):
#     @Override
#     public boolean isHidden(){
#         return hidden;
#     }
# The `hidden` field (Item.java:49, default false),
# passed in as a precomputed bool input and returned
# unchanged. First of the seven N2583 bundled
# isHidden() overrides (ordinal 0), right after the
# N2582 planet function -- N2583 ports the 7
# overrides of UnlockableContent.isHidden().
# This function ports ONLY isHidden: it does not
# touch getContentType() (N2581, same file) or
# toString() (a spare for C8-21 SLOT-B).
static func source_item_is_hidden_state(hidden: bool) -> Dictionary:
	return {"is_hidden": hidden}

# Item.loadIcon() (N2801, Item.java:72-103): super
# leg first, then the animated-icon leg only when
# frames > 0. Frame: Pixmap/atlas descriptor -- atlas
# finds are ops carrying the region name, the update
# callback frame pick is computed from the given
# global time. First of the six N2801 bundled
# methods, after isHidden (Java 67) in Java order.
# TRAP (transition names): transition slots are
# name-tIndex with the flat array index, so the
# second frame starts at t4 when transitionFrames
# is 2, never t3. TRAP (negative length): frames > 0
# with transitionFrames < -1 throws
# NegativeArraySizeException before any find.
# TRAP (zero frameTime): the Java cast saturates to
# Integer.MAX_VALUE before the modulo.
static func source_item_load_icon_state(name: String, frames: int, transition_frames: int, frame_time: float, global_time: float) -> Dictionary:
	var ops: Array = [{"op": "super_load_icon"}]
	var regions: Array = []
	var regions_length: int = 0
	var frame: Variant = null
	var throws: Variant = null
	if frames > 0:
		regions_length = frames * (transition_frames + 1)
		if regions_length < 0:
			throws = "NegativeArraySizeException"
			return {"ops": ops, "regions": regions, "regions_length": regions_length, "frame": frame, "throws": throws}
		regions.resize(regions_length)
		if transition_frames <= 0:
			for i in range(1, frames + 1):
				regions[i - 1] = name + str(i)
				ops.append({"op": "atlas_find", "name": name + str(i)})
		else:
			for i in range(frames):
				regions[i * (transition_frames + 1)] = name + str(i + 1)
				ops.append({"op": "atlas_find", "name": name + str(i + 1)})
				for j in range(1, transition_frames + 1):
					var index: int = i * (transition_frames + 1) + j
					regions[index] = name + "-t" + str(index)
					ops.append({"op": "atlas_find", "name": name + "-t" + str(index)})
		ops.append({"op": "copy_full_icon"})
		ops.append({"op": "copy_ui_icon"})
		ops.append({"op": "events_run_update", "frame_time": frame_time})
		if regions_length > 0:
			var picked: int
			if frame_time == 0.0:
				picked = 2147483647 if global_time > 0.0 else (-2147483648 if global_time < 0.0 else 0)
			else:
				picked = int(global_time / frame_time)
			frame = picked % regions_length
	return {"ops": ops, "regions": regions, "regions_length": regions_length, "frame": frame, "throws": throws}

# Item.createIcons(MultiPacker) (N2801,
# Item.java:124-146): super leg first, transition
# pixmaps only when both frame counts are positive.
# Frame: Pixmap/atlas descriptor -- all packer gets
# happen in the first loop before any blend; each
# transition blends frame i toward frame i+1
# (wrapping to frame 0) at fraction j/(t+1), adds
# name-tIndex on the main page, then disposes the
# result. Second of the six N2801 bundled methods,
# after loadIcon (Java 72) in Java order.
# TRAP (guard): frames > 0 alone is not enough --
# transitionFrames must also be positive, else only
# the super leg runs.
static func source_item_create_icons_state(name: String, frames: int, transition_frames: int, pixmaps: Array) -> Dictionary:
	var ops: Array = [{"op": "super_create_icons"}]
	var transitions: Array = []
	if frames > 0 and transition_frames > 0:
		for i in range(frames):
			ops.append({"op": "packer_get", "name": name + str(i + 1)})
		for i in range(frames):
			for j in range(1, transition_frames + 1):
				var f: float = float(j) / float(transition_frames + 1)
				var index: int = i * (transition_frames + 1) + j
				var from_pixmap: Variant = pixmaps[i] if i < pixmaps.size() else null
				var next_i: int = (i + 1) % frames
				var to_pixmap: Variant = pixmaps[next_i] if next_i < pixmaps.size() else null
				var region_name: String = name + "-t" + str(index)
				ops.append({"op": "blend", "from": from_pixmap, "to": to_pixmap, "f": f})
				ops.append({"op": "packer_add", "page": "main", "name": region_name})
				ops.append({"op": "dispose"})
				transitions.append({"index": index, "f": f, "from": from_pixmap, "to": to_pixmap, "name": region_name})
	return {"ops": ops, "transitions": transitions}

# Liquid.isHidden() (N2583, Liquid.java:102-104):
#     @Override
#     public boolean isHidden(){
#         return hidden;
#     }
# The `hidden` field (Liquid.java:68), passed in as
# a precomputed bool input and returned unchanged.
# Second of the seven N2583 bundled isHidden()
# overrides (ordinal 4), after Item.
# This function ports ONLY isHidden: it does not
# touch getContentType() (N2581, same file) or
# toString() (a spare for C8-21 SLOT-B) or
# canExtinguish()/barColor() (spares for C8-21
# BACKUP-E).
static func source_liquid_is_hidden_state(hidden: bool) -> Dictionary:
	return {"is_hidden": hidden}

# Liquid.getAnimationFrame() (N2645, Liquid.java:106-107):
#     public int getAnimationFrame(){
#         return (int)(Time.time / (gas ? animationScaleGas : animationScaleLiquid) * animationFrames + id*5) % animationFrames;
#     }
# Frame: Time.time arrives precomputed (pure arithmetic on the given time --
# GD never reads a live clock); (int) truncates toward zero BEFORE the %
# (Java and GD int() agree, and int % int keeps the dividend sign on both
# sides); no clamping, so a negative time can yield a negative frame.
# Sixth of the six N2645 bundled methods, after isHidden (Java 102) and
# before toString (Java 184) in the Liquid family.
static func source_liquid_get_animation_frame_state(time: float, gas: bool, scale_gas: float, scale_liquid: float, frames: int, id: int) -> Dictionary:
	return {"frame": int(time / (scale_gas if gas else scale_liquid) * frames + id * 5) % frames}

# StatusEffect.isHidden() (N2583, StatusEffect.java:93-95):
#     @Override
#     public boolean isHidden(){
#         return localizedName.equals(name) || !show;
#     }
# The equality of localizedName and name is a
# precomputed bool input (String.equals compares
# by value; the frame does not carry the two
# strings) and `show` (StatusEffect.java:53,
# default true) is a precomputed bool input.
# Third of the seven N2583 bundled isHidden()
# overrides (ordinal 5), after Liquid.
# This function ports ONLY isHidden: it does not
# touch getContentType() (N2581, same file) or
# toString() (a spare for C8-21 SLOT-B), and it
# does NOT model bundle localization.
static func source_status_effect_is_hidden_state(localized_name_equals_name: bool, show: bool) -> Dictionary:
	return {"is_hidden": localized_name_equals_name or not show}

# UnitType.isHidden() (N2583, UnitType.java:783-785):
#     @Override
#     public boolean isHidden(){
#         return hidden;
#     }
# The `hidden` field (UnitType.java:237, default
# false in the boolean field list), passed in as
# a precomputed bool input and returned unchanged.
# Fourth of the seven N2583 bundled isHidden()
# overrides (ordinal 6), after StatusEffect.
# This function ports ONLY isHidden: it does not
# touch getContentType() (N2581, same file) or
# supportsEnv(int) (a REAL twin of N1631, twin-
# pending) or needsBodyOutline() (a spare).
static func source_unit_type_is_hidden_state(hidden: bool) -> Dictionary:
	return {"is_hidden": hidden}

# Weather.create() (N2760, Weather.java:51-53):
# Frame: entity-frame confirmed at numbering;
# delegate sibling create_intensity with 1.0.
static func source_weather_create_state(weather: Dictionary, duration: float, entity: Dictionary) -> Dictionary:
	return source_weather_create_intensity_state(weather, 1.0, duration, entity)

# Weather.create(float) (N2760, Weather.java:55-57):
# Frame: delegate sibling create_duration with
# the field duration precomputed.
static func source_weather_create_intensity_state(weather: Dictionary, intensity: float, duration: float, entity: Dictionary) -> Dictionary:
	return source_weather_create_duration_state(weather, intensity, duration, entity)

# Weather.create(float, float) (N2760,
# Weather.java:59-66): Frame: entity descriptor
# {intensity, life, wind} precomputed; clamp
# intensity in GD (arc clamp [0,1], NaN
# propagates); entity mutated in place and
# returned by identity; init/add ops Java order.
static func source_weather_create_duration_state(weather: Dictionary, intensity: float, duration: float, entity: Dictionary) -> Dictionary:
	entity["intensity"] = intensity if is_nan(intensity) else maxf(minf(intensity, 1.0), 0.0)
	entity["weather"] = weather
	entity["life"] = duration
	return {"entity": entity, "entity_ops": [{"op": "init", "weather": weather}, {"op": "add"}]}

# Weather.instance() (N2760, Weather.java:69-71):
# Frame: find-first over entity descriptors by
# weather identity; visited pins short-circuit.
static func source_weather_instance_state(weather: Dictionary, entities: Array) -> Dictionary:
	var visited: int = 0
	for entry in entities:
		visited += 1
		if entry is Dictionary and is_same(entry.get("weather"), weather):
			return {"entity": entry, "visited": visited}
	return {"entity": null, "visited": visited}

# Weather.isActive() (N2760, Weather.java:73-75):
# Frame: delegate sibling instance.
static func source_weather_is_active_state(weather: Dictionary, entities: Array) -> Dictionary:
	var found: Dictionary = source_weather_instance_state(weather, entities)
	return {"is_active": found.get("entity") != null, "visited": found.get("visited")}

# Weather.remove() (N2760, Weather.java:77-80):
# Frame: delegate sibling instance; remove op
# only when the instance is non-null.
static func source_weather_remove_state(weather: Dictionary, entities: Array) -> Dictionary:
	var found: Dictionary = source_weather_instance_state(weather, entities)
	var entity: Variant = found.get("entity")
	return {"entity": entity, "entity_ops": [{"op": "remove", "entity": entity}] if entity != null else [], "visited": found.get("visited")}

# Weather.update(WeatherState) (N2775,
# Weather.java:82-84): the Java body is empty,
# ported faithfully -- state descriptor returned
# by identity, ops always empty, nothing mutated.
# Subclass overrides are other methods. After
# remove (77) in Java order.
static func source_weather_update_state_state(state: Dictionary) -> Dictionary:
	return {"state": state, "ops": []}

# Weather.updateEffect(WeatherState) (N2782,
# Weather.java:86-105): entity-frame confirmed at
# numbering 2026-12-15. Status timer arithmetic and
# the checkTarget gate computed in GD; apply and
# loop-sound are descriptor ops. Null status/sound
# model the none singletons; raw noise precomputed,
# evaluated only when the osc mag is positive.
static func source_weather_update_effect_state(weather: Dictionary, state: Dictionary, units: Array, time_delta: float, headless: bool, raw_noise: float) -> Dictionary:
	var ops: Array = []
	var visited: int = 0
	if weather.get("status") != null:
		if state.get("effect_timer") <= 0.0:
			state["effect_timer"] = weather.get("status_duration") - 5.0
			for unit in units:
				visited += 1
				if (unit.get("grounded") and weather.get("status_ground")) or (unit.get("flying") and weather.get("status_air")):
					ops.append({"op": "apply", "unit": unit, "status": weather.get("status"), "duration": weather.get("status_duration")})
		else:
			state["effect_timer"] = state.get("effect_timer") - time_delta
	var noise: float = 0.0
	var noise_evaluated: bool = false
	if not headless and weather.get("sound") != null:
		if weather.get("sound_vol_osc_mag") > 0.0:
			noise = absf(raw_noise) * weather.get("sound_vol_osc_mag")
			noise_evaluated = true
		var scaled: float = (weather.get("sound_vol") + noise) * state.get("opacity")
		var volume: float = NAN if is_nan(scaled) or is_nan(weather.get("sound_vol_min")) else maxf(scaled, weather.get("sound_vol_min"))
		ops.append({"op": "loop_sound", "sound": weather.get("sound"), "volume": volume})
	return {"state": state, "ops": ops, "visited": visited, "noise": noise, "noise_evaluated": noise_evaluated}

# Weather.drawOver/drawUnder (N2962,
# Weather.java:107-113): empty base bodies,
# absolute no-ops for any state including null;
# asymmetric with the RainWeather and
# ParticleWeather overrides. Before drawParticles
# (115) in Java order.
static func source_weather_draw_over_state(_state: Variant) -> Dictionary:
	return {"ops": [], "thrown_error": null, "thrown_stage": null}


static func source_weather_draw_under_state(_state: Variant) -> Dictionary:
	return {"ops": [], "thrown_error": null, "thrown_stage": null}


# Weather.drawParticles (N2959, Weather.java:115-154):
# ops-descriptor pure-draw frame; arc Rand seed-0
# sequence, Rect setCentered/grow/bounds/overlaps,
# Mathf.mod/sin table and Draw color/alpha byte
# packing computed in GD. Descriptor particle list
# capped at 10000 entries: a larger total (density 0
# saturates the Java int cast) sets loop_truncated
# and skips the final reset op instead of looping
# billions of times.
static func source_weather_draw_particles_state(region_null: bool, color_null: bool, color: Color, size_min: float, size_max: float, density: float, intensity: float, opacity: float, windx: float, windy: float, min_alpha: float, max_alpha: float, sin_scl_min: float, sin_scl_max: float, sin_mag_min: float, sin_mag_max: float, random_particle_rotation: bool, time: float, camera_null: bool, camera_x: float, camera_y: float, camera_width: float, camera_height: float, graphics_width: int, graphics_height: int, min_scale: float, rect_throws: bool, prior_r1: Array, prior_r2: Array) -> Dictionary:
	var ops: Array = []
	var particles: Array = []
	var result: Dictionary = {"ops": ops, "particles": particles, "total": null, "r1": prior_r1, "r2": prior_r2, "drawn_count": 0, "rand_draws": 0, "loop_truncated": false, "seed_applied": true, "thrown_error": null, "thrown_stage": null}
	var rand_state: Dictionary = _liquid_puddle_rand_seed(0)
	if camera_null:
		result["thrown_error"] = "NullPointerException"
		result["thrown_stage"] = "camera_position"
		return result
	var view_width: float = _liquid_puddle_f32(float(graphics_width) / min_scale)
	var view_height: float = _liquid_puddle_f32(float(graphics_height) / min_scale)
	var r1_x: float = _liquid_puddle_f32(camera_x - _liquid_puddle_f32(view_width / 2.0))
	var r1_y: float = _liquid_puddle_f32(camera_y - _liquid_puddle_f32(view_height / 2.0))
	var grow: float = _liquid_puddle_f32(size_max * 1.5)
	r1_x = _liquid_puddle_f32(r1_x - _liquid_puddle_f32(grow / 2.0))
	r1_y = _liquid_puddle_f32(r1_y - _liquid_puddle_f32(grow / 2.0))
	var r1_width: float = _liquid_puddle_f32(view_width + grow)
	var r1_height: float = _liquid_puddle_f32(view_height + grow)
	result["r1"] = [r1_x, r1_y, r1_width, r1_height]
	var r2_x: float = _liquid_puddle_f32(camera_x - _liquid_puddle_f32(camera_width / 2.0))
	var r2_y: float = _liquid_puddle_f32(camera_y - _liquid_puddle_f32(camera_height / 2.0))
	result["r2"] = [r2_x, r2_y, camera_width, camera_height]
	var area: float = _liquid_puddle_f32(r1_width * r1_height)
	var total_float: float = _liquid_puddle_f32(_liquid_puddle_f32(area / density) * intensity)
	var total: int = 0
	if is_nan(total_float):
		total = 0
	elif total_float >= 2147483647.0:
		total = 2147483647
	elif total_float <= -2147483648.0:
		total = -2147483648
	else:
		total = int(total_float)
	result["total"] = total
	if color_null:
		result["thrown_error"] = "NullPointerException"
		result["thrown_stage"] = "draw_color"
		return result
	ops.append(["color", _weather_particles_packed_color(color, opacity)])
	var limit: int = total
	if limit > 10000:
		limit = 10000
		result["loop_truncated"] = true
	var drawn_count: int = 0
	var rand_draws: int = 0
	for i in range(maxi(limit, 0)):
		var scl: float = _liquid_puddle_rand_random_range(rand_state, 0.5, 1.0)
		var scl2: float = _liquid_puddle_rand_random_range(rand_state, 0.5, 1.0)
		var size: float = _liquid_puddle_rand_random_range(rand_state, size_min, size_max)
		var x: float = _liquid_puddle_f32(_liquid_puddle_rand_random_range(rand_state, 0.0, 80000.0) + _liquid_puddle_f32(_liquid_puddle_f32(time * windx) * scl2))
		var y: float = _liquid_puddle_f32(_liquid_puddle_rand_random_range(rand_state, 0.0, 80000.0) + _liquid_puddle_f32(_liquid_puddle_f32(time * windy) * scl))
		var alpha: float = _liquid_puddle_rand_random_range(rand_state, min_alpha, max_alpha)
		var rotation: float = 0.0
		rand_draws += 6
		if random_particle_rotation:
			rotation = _liquid_puddle_rand_random_range(rand_state, 0.0, 360.0)
			rand_draws += 1
		var sin_scl: float = _liquid_puddle_rand_random_range(rand_state, sin_scl_min, sin_scl_max)
		var sin_mag: float = _liquid_puddle_rand_random_range(rand_state, sin_mag_min, sin_mag_max)
		rand_draws += 2
		x = _liquid_puddle_f32(x + _liquid_puddle_sin_scaled(y, sin_scl, sin_mag))
		x = _liquid_puddle_f32(_weather_particles_mod(_liquid_puddle_f32(x - r1_x), r1_width) + r1_x)
		y = _liquid_puddle_f32(_weather_particles_mod(_liquid_puddle_f32(y - r1_y), r1_height) + r1_y)
		var r3_x: float = _liquid_puddle_f32(x - _liquid_puddle_f32(size / 2.0))
		var r3_y: float = _liquid_puddle_f32(y - _liquid_puddle_f32(size / 2.0))
		var overlaps: bool = r3_x < _liquid_puddle_f32(r2_x + camera_width) and _liquid_puddle_f32(r3_x + size) > r2_x and r3_y < _liquid_puddle_f32(r2_y + camera_height) and _liquid_puddle_f32(r3_y + size) > r2_y
		particles.append([scl, scl2, size, x, y, alpha, rotation, overlaps])
		if overlaps:
			var alpha_value: float = _liquid_puddle_f32(alpha * opacity)
			ops.append(["alpha", alpha_value, _weather_particles_alpha_byte(alpha_value)])
			if region_null or rect_throws:
				result["drawn_count"] = drawn_count
				result["rand_draws"] = rand_draws
				result["thrown_error"] = "NullPointerException" if region_null else "RuntimeException"
				result["thrown_stage"] = "rect"
				return result
			ops.append(["rect", x, y, size, size, rotation])
			drawn_count += 1
	result["drawn_count"] = drawn_count
	result["rand_draws"] = rand_draws
	if not result["loop_truncated"]:
		ops.append(["reset"])
	return result


static func _weather_particles_mod(f: float, n: float) -> float:
	return _liquid_puddle_f32(fmod(_liquid_puddle_f32(fmod(f, n) + n), n))


static func _weather_particles_alpha_byte(alpha: float) -> int:
	var clamped: float = alpha
	if is_nan(clamped):
		return 0
	if clamped < 0.0:
		clamped = 0.0
	elif clamped > 1.0:
		clamped = 1.0
	return int(_liquid_puddle_f32(clamped * 255.0))


static func _weather_particles_packed_color(c: Color, alpha: float) -> Color:
	return Color(float(int(_liquid_puddle_f32(255.0 * c.r))) / 255.0, float(int(_liquid_puddle_f32(255.0 * c.g))) / 255.0, float(int(_liquid_puddle_f32(255.0 * c.b))) / 255.0, float(_weather_particles_alpha_byte(alpha)) / 255.0)


# Weather.drawRain (N2960, Weather.java:156-188):
# ops-descriptor pure-draw frame; arc Rand seed-0
# sequence, Rect setCentered/grow/bounds/overlaps,
# Mathf.mod and Draw/Lines byte packing computed
# in GD. No final reset or color restore, unlike
# drawParticles. Descriptor particle list capped
# at 10000 entries with loop_truncated.
static func source_weather_draw_rain_state(size_min: float, size_max: float, xspeed: float, yspeed: float, density: float, intensity: float, stroke: float, color_null: bool, color: Color, prior_alpha_byte: int, time: float, camera_null: bool, camera_x: float, camera_y: float, camera_width: float, camera_height: float, graphics_width: int, graphics_height: int, min_scale: float, line_throws: bool, prior_r1: Array, prior_r2: Array) -> Dictionary:
	var ops: Array = []
	var particles: Array = []
	var result: Dictionary = {"ops": ops, "particles": particles, "total": null, "r1": prior_r1, "r2": prior_r2, "drawn_count": 0, "rand_draws": 0, "loop_truncated": false, "seed_applied": true, "alpha": null, "thrown_error": null, "thrown_stage": null}
	var rand_state: Dictionary = _liquid_puddle_rand_seed(0)
	var padding: float = _liquid_puddle_f32(size_max * 0.9)
	if camera_null:
		result["thrown_error"] = "NullPointerException"
		result["thrown_stage"] = "camera_position"
		return result
	var view_width: float = _liquid_puddle_f32(float(graphics_width) / min_scale)
	var view_height: float = _liquid_puddle_f32(float(graphics_height) / min_scale)
	var r1_x: float = _liquid_puddle_f32(camera_x - _liquid_puddle_f32(view_width / 2.0))
	var r1_y: float = _liquid_puddle_f32(camera_y - _liquid_puddle_f32(view_height / 2.0))
	r1_x = _liquid_puddle_f32(r1_x - _liquid_puddle_f32(padding / 2.0))
	r1_y = _liquid_puddle_f32(r1_y - _liquid_puddle_f32(padding / 2.0))
	var r1_width: float = _liquid_puddle_f32(view_width + padding)
	var r1_height: float = _liquid_puddle_f32(view_height + padding)
	result["r1"] = [r1_x, r1_y, r1_width, r1_height]
	var r2_x: float = _liquid_puddle_f32(camera_x - _liquid_puddle_f32(camera_width / 2.0))
	var r2_y: float = _liquid_puddle_f32(camera_y - _liquid_puddle_f32(camera_height / 2.0))
	result["r2"] = [r2_x, r2_y, camera_width, camera_height]
	var area: float = _liquid_puddle_f32(r1_width * r1_height)
	var total_float: float = _liquid_puddle_f32(_liquid_puddle_f32(area / density) * intensity)
	var total: int = 0
	if is_nan(total_float):
		total = 0
	elif total_float >= 2147483647.0:
		total = 2147483647
	elif total_float <= -2147483648.0:
		total = -2147483648
	else:
		total = int(total_float)
	result["total"] = total
	ops.append(["stroke", stroke])
	var alpha: float = _liquid_puddle_f32(float(prior_alpha_byte) / 255.0)
	result["alpha"] = alpha
	if color_null:
		result["thrown_error"] = "NullPointerException"
		result["thrown_stage"] = "draw_color"
		return result
	ops.append(["color", _weather_particles_packed_color(color, color.a)])
	var limit: int = total
	if limit > 10000:
		limit = 10000
		result["loop_truncated"] = true
	var drawn_count: int = 0
	var rand_draws: int = 0
	for i in range(maxi(limit, 0)):
		var scl: float = _liquid_puddle_rand_random_range(rand_state, 0.5, 1.0)
		var scl2: float = _liquid_puddle_rand_random_range(rand_state, 0.5, 1.0)
		var size: float = _liquid_puddle_rand_random_range(rand_state, size_min, size_max)
		var x: float = _liquid_puddle_f32(_liquid_puddle_rand_random_range(rand_state, 0.0, 80000.0) + _liquid_puddle_f32(_liquid_puddle_f32(time * xspeed) * scl2))
		var y: float = _liquid_puddle_f32(_liquid_puddle_rand_random_range(rand_state, 0.0, 80000.0) - _liquid_puddle_f32(_liquid_puddle_f32(time * yspeed) * scl))
		var tint: float = _liquid_puddle_f32(_liquid_puddle_rand_random_range(rand_state, 0.0, 1.0) * alpha)
		rand_draws += 6
		x = _liquid_puddle_f32(_weather_particles_mod(_liquid_puddle_f32(x - r1_x), r1_width) + r1_x)
		y = _liquid_puddle_f32(_weather_particles_mod(_liquid_puddle_f32(y - r1_y), r1_height) + r1_y)
		var r3_x: float = _liquid_puddle_f32(x - _liquid_puddle_f32(size / 2.0))
		var r3_y: float = _liquid_puddle_f32(y - _liquid_puddle_f32(size / 2.0))
		var overlaps: bool = r3_x < _liquid_puddle_f32(r2_x + camera_width) and _liquid_puddle_f32(r3_x + size) > r2_x and r3_y < _liquid_puddle_f32(r2_y + camera_height) and _liquid_puddle_f32(r3_y + size) > r2_y
		var angle: float = _liquid_puddle_f32(rad_to_deg(atan2(_liquid_puddle_f32(-yspeed * scl), _liquid_puddle_f32(xspeed * scl2))))
		if angle < 0.0:
			angle = _liquid_puddle_f32(angle + 360.0)
		particles.append([scl, scl2, size, x, y, tint, angle, overlaps])
		if overlaps:
			ops.append(["alpha", tint, _weather_particles_alpha_byte(tint)])
			if line_throws:
				result["drawn_count"] = drawn_count
				result["rand_draws"] = rand_draws
				result["thrown_error"] = "RuntimeException"
				result["thrown_stage"] = "line_angle"
				return result
			ops.append(["line_angle", x, y, angle, _liquid_puddle_f32(size / 2.0)])
			drawn_count += 1
	result["drawn_count"] = drawn_count
	result["rand_draws"] = rand_draws
	return result


# Weather.drawSplashes (N2961, Weather.java:190-235):
# ops-descriptor pure-draw frame; arc Rand seed-0
# sequence, Rect setCentered/grow/bounds/overlaps,
# Mathf.mod/slope and Draw byte packing computed
# in GD. Order differs from drawParticles/drawRain:
# total halved by int division after the cast,
# Lines.stroke before rand.setSeed(0), no final
# reset. Descriptor particle list capped at 10000
# entries with loop_truncated.
static func source_weather_draw_splashes_state(splashes: Array, splashes_null: bool, padding: float, density: float, intensity: float, opacity: float, time_scale: float, stroke: float, color_null: bool, color: Color, splasher_null: bool, splasher: String, time: float, camera_null: bool, camera_x: float, camera_y: float, camera_width: float, camera_height: float, graphics_width: int, graphics_height: int, min_scale: float, tile_null: bool, floor_null: bool, liquid_drop_null: bool, liquid_drop: String, floor_solid: bool, map_color_null: bool, map_color: Color, rect_throws: bool, line_throws: bool, prior_r1: Array, prior_r2: Array, prior_c1: Color) -> Dictionary:
	var ops: Array = []
	var particles: Array = []
	var result: Dictionary = {"ops": ops, "particles": particles, "total": null, "r1": prior_r1, "r2": prior_r2, "rect_count": 0, "line_count": 0, "rand_draws": 0, "loop_truncated": false, "seed_applied": false, "t": null, "c1": prior_c1, "thrown_error": null, "thrown_stage": null}
	if camera_null:
		result["thrown_error"] = "NullPointerException"
		result["thrown_stage"] = "camera_position"
		return result
	var view_width: float = _liquid_puddle_f32(float(graphics_width) / min_scale)
	var view_height: float = _liquid_puddle_f32(float(graphics_height) / min_scale)
	var r1_x: float = _liquid_puddle_f32(camera_x - _liquid_puddle_f32(view_width / 2.0))
	var r1_y: float = _liquid_puddle_f32(camera_y - _liquid_puddle_f32(view_height / 2.0))
	r1_x = _liquid_puddle_f32(r1_x - _liquid_puddle_f32(padding / 2.0))
	r1_y = _liquid_puddle_f32(r1_y - _liquid_puddle_f32(padding / 2.0))
	var r1_width: float = _liquid_puddle_f32(view_width + padding)
	var r1_height: float = _liquid_puddle_f32(view_height + padding)
	result["r1"] = [r1_x, r1_y, r1_width, r1_height]
	var r2_x: float = _liquid_puddle_f32(camera_x - _liquid_puddle_f32(camera_width / 2.0))
	var r2_y: float = _liquid_puddle_f32(camera_y - _liquid_puddle_f32(camera_height / 2.0))
	result["r2"] = [r2_x, r2_y, camera_width, camera_height]
	var area: float = _liquid_puddle_f32(r1_width * r1_height)
	var total_float: float = _liquid_puddle_f32(_liquid_puddle_f32(area / density) * intensity)
	var cast_total: int = 0
	if is_nan(total_float):
		cast_total = 0
	elif total_float >= 2147483647.0:
		cast_total = 2147483647
	elif total_float <= -2147483648.0:
		cast_total = -2147483648
	else:
		cast_total = int(total_float)
	var total: int = cast_total / 2
	result["total"] = total
	ops.append(["stroke", stroke])
	var rand_state: Dictionary = _liquid_puddle_rand_seed(0)
	result["seed_applied"] = true
	var t: float = _liquid_puddle_f32(time / time_scale)
	result["t"] = t
	var limit: int = total
	if limit > 10000:
		limit = 10000
		result["loop_truncated"] = true
	var rect_count: int = 0
	var line_count: int = 0
	var rand_draws: int = 0
	for i in range(maxi(limit, 0)):
		var offset: float = _liquid_puddle_rand_random_range(rand_state, 0.0, 1.0)
		var splash_time: float = _liquid_puddle_f32(t + offset)
		var pos: int = 0
		if is_nan(splash_time):
			pos = 0
		elif splash_time >= 2147483647.0:
			pos = 2147483647
		elif splash_time <= -2147483648.0:
			pos = -2147483648
		else:
			pos = int(splash_time)
		var life: float = _liquid_puddle_f32(fmod(splash_time, 1.0))
		var x: float = _liquid_puddle_f32(_liquid_puddle_rand_random_range(rand_state, 0.0, 80000.0) + float(wrapi(pos * 953, -2147483648, 2147483648)))
		var y: float = _liquid_puddle_f32(_liquid_puddle_rand_random_range(rand_state, 0.0, 80000.0) - float(wrapi(pos * 453, -2147483648, 2147483648)))
		rand_draws += 3
		x = _liquid_puddle_f32(_weather_particles_mod(_liquid_puddle_f32(x - r1_x), r1_width) + r1_x)
		y = _liquid_puddle_f32(_weather_particles_mod(_liquid_puddle_f32(y - r1_y), r1_height) + r1_y)
		var size: float = _liquid_puddle_f32(life * 4.0)
		var r3_x: float = _liquid_puddle_f32(x - _liquid_puddle_f32(size / 2.0))
		var r3_y: float = _liquid_puddle_f32(y - _liquid_puddle_f32(size / 2.0))
		var overlaps: bool = r3_x < _liquid_puddle_f32(r2_x + camera_width) and _liquid_puddle_f32(r3_x + size) > r2_x and r3_y < _liquid_puddle_f32(r2_y + camera_height) and _liquid_puddle_f32(r3_y + size) > r2_y
		var branch: String = "none"
		var index: Variant = null
		if overlaps and not tile_null:
			if floor_null:
				particles.append([offset, splash_time, pos, life, x, y, size, overlaps, branch, index])
				result["rect_count"] = rect_count
				result["line_count"] = line_count
				result["rand_draws"] = rand_draws
				result["thrown_error"] = "NullPointerException"
				result["thrown_stage"] = "tile_floor"
				return result
			var drop_matches: bool = (liquid_drop_null and splasher_null) or (not liquid_drop_null and not splasher_null and liquid_drop == splasher)
			if drop_matches:
				branch = "liquid"
				if map_color_null:
					particles.append([offset, splash_time, pos, life, x, y, size, overlaps, branch, index])
					result["rect_count"] = rect_count
					result["line_count"] = line_count
					result["rand_draws"] = rand_draws
					result["thrown_error"] = "NullPointerException"
					result["thrown_stage"] = "map_color"
					return result
				var mulled: Color = _liquid_puddle_clamp_color(Color(_liquid_puddle_f32(map_color.r * 1.5), _liquid_puddle_f32(map_color.g * 1.5), _liquid_puddle_f32(map_color.b * 1.5), map_color.a))
				result["c1"] = Color(mulled.r, mulled.g, mulled.b, opacity)
				ops.append(["color", _weather_particles_packed_color(mulled, opacity)])
				if splashes_null:
					particles.append([offset, splash_time, pos, life, x, y, size, overlaps, branch, index])
					result["rect_count"] = rect_count
					result["line_count"] = line_count
					result["rand_draws"] = rand_draws
					result["thrown_error"] = "NullPointerException"
					result["thrown_stage"] = "splashes_length"
					return result
				var index_float: float = _liquid_puddle_f32(life * float(splashes.size() - 1))
				if is_nan(index_float):
					index = 0
				elif index_float >= 2147483647.0:
					index = 2147483647
				elif index_float <= -2147483648.0:
					index = -2147483648
				else:
					index = int(index_float)
				if index < 0 or index >= splashes.size():
					particles.append([offset, splash_time, pos, life, x, y, size, overlaps, branch, index])
					result["rect_count"] = rect_count
					result["line_count"] = line_count
					result["rand_draws"] = rand_draws
					result["thrown_error"] = "ArrayIndexOutOfBoundsException"
					result["thrown_stage"] = "splashes_index"
					return result
				if rect_throws:
					particles.append([offset, splash_time, pos, life, x, y, size, overlaps, branch, index])
					result["rect_count"] = rect_count
					result["line_count"] = line_count
					result["rand_draws"] = rand_draws
					result["thrown_error"] = "RuntimeException"
					result["thrown_stage"] = "rect"
					return result
				ops.append(["rect", splashes[index], x, y])
				rect_count += 1
			elif liquid_drop_null and not floor_solid:
				branch = "dry"
				if color_null:
					particles.append([offset, splash_time, pos, life, x, y, size, overlaps, branch, index])
					result["rect_count"] = rect_count
					result["line_count"] = line_count
					result["rand_draws"] = rand_draws
					result["thrown_error"] = "NullPointerException"
					result["thrown_stage"] = "draw_color"
					return result
				ops.append(["color", _weather_particles_packed_color(color, color.a)])
				var slope: float = _liquid_puddle_f32(1.0 - _liquid_puddle_f32(absf(_liquid_puddle_f32(life - 0.5)) * 2.0))
				var alpha: float = _liquid_puddle_f32(slope * opacity)
				ops.append(["alpha", alpha, _weather_particles_alpha_byte(alpha)])
				for j in [-1, 1]:
					var angle: float = _liquid_puddle_f32(90.0 + float(j) * 45.0)
					var trns: Array = _liquid_puddle_trns(angle, _liquid_puddle_f32(1.0 + _liquid_puddle_f32(5.0 * life)))
					if line_throws:
						particles.append([offset, splash_time, pos, life, x, y, size, overlaps, branch, index])
						result["rect_count"] = rect_count
						result["line_count"] = line_count
						result["rand_draws"] = rand_draws
						result["thrown_error"] = "RuntimeException"
						result["thrown_stage"] = "line_angle"
						return result
					ops.append(["line_angle", _liquid_puddle_f32(x + trns[0]), _liquid_puddle_f32(y + trns[1]), angle, _liquid_puddle_f32(3.0 * _liquid_puddle_f32(1.0 - life))])
					line_count += 1
		particles.append([offset, splash_time, pos, life, x, y, size, overlaps, branch, index])
	result["rect_count"] = rect_count
	result["line_count"] = line_count
	result["rand_draws"] = rand_draws
	return result


# Weather.isHidden() (N2583, Weather.java:268-270):
#     @Override
#     public boolean isHidden(){
#         return true;
#     }
# The constant true (a trivial-default: weather is
# always hidden). The function takes no params.
# Fifth of the seven N2583 bundled isHidden()
# overrides (ordinal 7), after UnitType.
# This function ports ONLY isHidden: it does not
# touch getContentType() (N2581, same file) or
# createWeather/create (live-path).
static func source_weather_is_hidden_state() -> Dictionary:
	return {"is_hidden": true}

# Weather.createWeather(Weather, float, float,
# float, float) (N2760, Weather.java:278-280):
# Frame: delegate sibling create_duration, then
# wind set on the entity after create.
static func source_weather_create_weather_state(weather: Dictionary, intensity: float, duration: float, wind_x: float, wind_y: float, entity: Dictionary) -> Dictionary:
	var result: Dictionary = source_weather_create_duration_state(weather, intensity, duration, entity)
	entity["wind"] = Vector2(wind_x, wind_y)
	return result

# Weather.WeatherStateComp.init(Weather) (N2782,
# Weather.java:324-326): entity-frame confirmed at
# numbering 2026-12-15; weather stored by identity
# on the entity descriptor, returned by identity.
static func source_weather_weather_state_comp_init_state(entity: Dictionary, weather: Variant) -> Dictionary:
	entity["weather"] = weather
	return {"entity": entity}

# Weather.WeatherStateComp.update() (N2782,
# Weather.java:329-344): fadeTime 240 pinned;
# opacity/life arithmetic in GD (arc clamp and
# Math.min NaN propagation kept), delegate ops in
# Java order, remove last. Null weather throws
# after the mutation, before any op.
static func source_weather_weather_state_comp_update_state(entity: Dictionary, time_delta: float) -> Dictionary:
	var life: float = entity.get("life")
	var opacity: float = entity.get("opacity")
	if life < 240.0:
		var faded: float = life / 240.0
		opacity = NAN if is_nan(faded) or is_nan(opacity) else minf(faded, opacity)
	else:
		var progress: float = 0.004 * time_delta
		var clamped: float = progress if is_nan(progress) else maxf(minf(progress, 1.0), 0.0)
		opacity = opacity + (1.0 - opacity) * clamped
	life -= time_delta
	entity["opacity"] = opacity
	entity["life"] = life
	var weather: Variant = entity.get("weather")
	if weather == null:
		return {"entity": entity, "ops": [], "removed": false, "throws": "NullPointerException"}
	var ops: Array = [{"op": "update", "weather": weather}, {"op": "update_effect", "weather": weather}]
	var removed: bool = life < 0.0
	if removed:
		ops.append({"op": "remove"})
	return {"entity": entity, "ops": ops, "removed": removed, "throws": null}

# Weather.WeatherStateComp.draw (N2962,
# Weather.java:346-361): ops-descriptor; guard
# weatherAlpha > 0.0001f strict, then drawWeather,
# then settings, short-circuit in Java order.
# Registers the weather-layer lambda before the
# debris-layer lambda; execution follows layer
# order. A null weather only explodes inside an
# executed lambda. After the comp update (331),
# before ParticleWeather.load in Java order.
static func source_weather_state_comp_draw_state(weather_alpha: float, draw_weather: bool, settings_show_weather: bool, opacity: float, weather_null: bool, weather_opacity_multiplier: float, execute_layers: bool, draw_over_throws: bool, draw_under_throws: bool) -> Dictionary:
	var registered: Array = []
	var lambda_ops: Array = []
	var alpha: Variant = null
	var draw_weather_read := false
	var settings_read := false
	var guard := false
	if PackedFloat32Array([weather_alpha])[0] > PackedFloat32Array([0.0001])[0]:
		draw_weather_read = true
		if draw_weather:
			settings_read = true
			guard = settings_show_weather
	if not guard:
		return {"registered": registered, "lambda_ops": lambda_ops, "alpha": alpha, "draw_weather_read": draw_weather_read, "settings_read": settings_read, "thrown_error": null, "thrown_stage": null}
	registered = [[130.0, "weather"], [20.0, "debris"]]
	if not execute_layers:
		return {"registered": registered, "lambda_ops": lambda_ops, "alpha": alpha, "draw_weather_read": draw_weather_read, "settings_read": settings_read, "thrown_error": null, "thrown_stage": null}
	for kind in ["draw_under", "draw_over"]:
		if weather_null:
			return {"registered": registered, "lambda_ops": lambda_ops, "alpha": alpha, "draw_weather_read": draw_weather_read, "settings_read": settings_read, "thrown_error": "NullPointerException", "thrown_stage": "weather_opacity_multiplier"}
		alpha = PackedFloat32Array([PackedFloat32Array([weather_alpha * opacity])[0] * weather_opacity_multiplier])[0]
		lambda_ops.append(["alpha", alpha])
		lambda_ops.append([kind, "self"])
		if (kind == "draw_under" and draw_under_throws) or (kind == "draw_over" and draw_over_throws):
			return {"registered": registered, "lambda_ops": lambda_ops, "alpha": alpha, "draw_weather_read": draw_weather_read, "settings_read": settings_read, "thrown_error": "RuntimeException", "thrown_stage": kind}
		lambda_ops.append(["reset"])
	return {"registered": registered, "lambda_ops": lambda_ops, "alpha": alpha, "draw_weather_read": draw_weather_read, "settings_read": settings_read, "thrown_error": null, "thrown_stage": null}


# ParticleWeather.load/update + RainWeather.load
# (N2848, ParticleWeather.java:30-51,
# RainWeather.java:21-27): entity/atlas descriptor
# frame confirmed at numbering; atlas/assets and
# impulse side effects are ops in exact Java
# order, short-circuit flags pin assets check,
# impulse threshold is strict > 0.001.
static func source_particle_weather_load_state(weather_desc: Dictionary) -> Dictionary:
	var ops: Array = [["super_load"], ["atlas_find", weather_desc.get("particle_region")]]
	var assets_checked := false
	if weather_desc.get("draw_noise"):
		assets_checked = true
		if weather_desc.get("assets_present"):
			ops.append(["assets_load", "sprites/" + weather_desc.get("noise_path") + ".png", "Texture"])
	return {"ops": ops, "region": weather_desc.get("particle_region"), "assets_checked": assets_checked}


static func source_particle_weather_update_state(force: float, intensity: float, time_delta: float, wind_x: float, wind_y: float, units: Array) -> Dictionary:
	var speed: float = force * intensity * time_delta
	var ops: Array = []
	var windx: Variant = null
	var windy: Variant = null
	if speed > 0.001:
		windx = wind_x * speed
		windy = wind_y * speed
		for unit in units:
			ops.append(["impulse", unit, windx, windy])
	return {"speed": speed, "windx": windx, "windy": windy, "ops": ops}


# ParticleWeather.drawOver (N2962,
# ParticleWeather.java:54-88): ops-descriptor;
# wind-vector or field wind, lazy noise texture
# assigned before wrap/filter, per-layer drawNoise
# with the original noise color while the tmp
# color accumulates dead, then the 16-arg
# drawParticles forward. After update (42),
# before RainWeather.load in Java order.
static func source_particle_weather_draw_over_state(use_wind_vector: bool, base_speed: float, state_null: bool, state_intensity: float, wind_vector_x: float, wind_vector_y: float, xspeed: float, yspeed: float, draw_noise: bool, noise_null: bool, assets_null: bool, noise_path: String, noise_token: String, assets_get_throws: bool, set_wrap_throws: bool, set_filter_throws: bool, noise_color_null: bool, noise_color: Color, prior_c1: Color, noise_layers: int, noise_scale: float, state_opacity: float, opacity_multiplier: float, noise_layer_speed_m: float, noise_layer_alpha_m: float, noise_layer_scl_m: float, noise_layer_color_m: float, draw_noise_throws: bool, draw_particles: bool, region: Variant, color: Variant, size_min: float, size_max: float, density: float, min_alpha: float, max_alpha: float, sin_scl_min: float, sin_scl_max: float, sin_mag_min: float, sin_mag_max: float, random_particle_rotation: bool, draw_particles_throws: bool) -> Dictionary:
	var ops: Array = []
	var layers: Array = []
	var windx: Variant = null
	var windy: Variant = null
	var noise: Variant = null if noise_null else noise_token
	var noise_assigned := false
	var c1: Color = prior_c1
	var draw_particles_args: Variant = null
	var loop_truncated := false
	var f32 := func(v: float) -> float: return PackedFloat32Array([v])[0]
	var fail := func(err: String, stage: String) -> Dictionary:
		return {"ops": ops, "windx": windx, "windy": windy, "noise": noise, "noise_assigned": noise_assigned, "layers": layers, "c1": c1, "draw_particles_args": draw_particles_args, "loop_truncated": loop_truncated, "thrown_error": err, "thrown_stage": stage}
	if use_wind_vector:
		if state_null:
			return {"ops": ops, "windx": windx, "windy": windy, "noise": noise, "noise_assigned": noise_assigned, "layers": layers, "c1": c1, "draw_particles_args": draw_particles_args, "loop_truncated": loop_truncated, "thrown_error": "NullPointerException", "thrown_stage": "state_intensity_wind"}
		var speed: float = f32.call(base_speed * state_intensity)
		windx = f32.call(wind_vector_x * speed)
		windy = f32.call(wind_vector_y * speed)
	else:
		windx = xspeed
		windy = yspeed
	if draw_noise:
		if noise_null:
			if assets_null:
				return {"ops": ops, "windx": windx, "windy": windy, "noise": noise, "noise_assigned": noise_assigned, "layers": layers, "c1": c1, "draw_particles_args": draw_particles_args, "loop_truncated": loop_truncated, "thrown_error": "NullPointerException", "thrown_stage": "assets_get"}
			ops.append(["assets_get", "sprites/" + noise_path + ".png", "Texture"])
			if assets_get_throws:
				return {"ops": ops, "windx": windx, "windy": windy, "noise": noise, "noise_assigned": noise_assigned, "layers": layers, "c1": c1, "draw_particles_args": draw_particles_args, "loop_truncated": loop_truncated, "thrown_error": "RuntimeException", "thrown_stage": "assets_get"}
			noise = noise_token
			noise_assigned = true
			ops.append(["set_wrap", "repeat"])
			if set_wrap_throws:
				return {"ops": ops, "windx": windx, "windy": windy, "noise": noise, "noise_assigned": noise_assigned, "layers": layers, "c1": c1, "draw_particles_args": draw_particles_args, "loop_truncated": loop_truncated, "thrown_error": "RuntimeException", "thrown_stage": "set_wrap"}
			ops.append(["set_filter", "linear"])
			if set_filter_throws:
				return {"ops": ops, "windx": windx, "windy": windy, "noise": noise, "noise_assigned": noise_assigned, "layers": layers, "c1": c1, "draw_particles_args": draw_particles_args, "loop_truncated": loop_truncated, "thrown_error": "RuntimeException", "thrown_stage": "set_filter"}
		if noise_color_null:
			return {"ops": ops, "windx": windx, "windy": windy, "noise": noise, "noise_assigned": noise_assigned, "layers": layers, "c1": c1, "draw_particles_args": draw_particles_args, "loop_truncated": loop_truncated, "thrown_error": "NullPointerException", "thrown_stage": "noise_color_set"}
		c1 = noise_color
		var sspeed := 1.0
		var sscl := 1.0
		var salpha := 1.0
		var offset := 0.0
		var count: int = noise_layers
		if count > 10000:
			count = 10000
			loop_truncated = true
		for i in range(count):
			if state_null:
				return {"ops": ops, "windx": windx, "windy": windy, "noise": noise, "noise_assigned": noise_assigned, "layers": layers, "c1": c1, "draw_particles_args": draw_particles_args, "loop_truncated": loop_truncated, "thrown_error": "NullPointerException", "thrown_stage": "state_opacity"}
			var layer_alpha: float = f32.call(f32.call(state_opacity * salpha) * opacity_multiplier)
			var layer_speed: float = f32.call(sspeed * (1.0 if use_wind_vector else base_speed))
			var entry: Array = ["draw_noise", noise, noise_color, f32.call(noise_scale * sscl), layer_alpha, layer_speed, state_intensity, windx, windy, offset]
			ops.append(entry)
			layers.append(entry)
			if draw_noise_throws:
				return {"ops": ops, "windx": windx, "windy": windy, "noise": noise, "noise_assigned": noise_assigned, "layers": layers, "c1": c1, "draw_particles_args": draw_particles_args, "loop_truncated": loop_truncated, "thrown_error": "RuntimeException", "thrown_stage": "draw_noise"}
			sspeed = f32.call(sspeed * noise_layer_speed_m)
			salpha = f32.call(salpha * noise_layer_alpha_m)
			sscl = f32.call(sscl * noise_layer_scl_m)
			offset = f32.call(offset + 0.29)
			c1 = Color(clampf(c1.r * noise_layer_color_m, 0.0, 1.0), clampf(c1.g * noise_layer_color_m, 0.0, 1.0), clampf(c1.b * noise_layer_color_m, 0.0, 1.0), c1.a)
	if draw_particles:
		if state_null:
			return {"ops": ops, "windx": windx, "windy": windy, "noise": noise, "noise_assigned": noise_assigned, "layers": layers, "c1": c1, "draw_particles_args": draw_particles_args, "loop_truncated": loop_truncated, "thrown_error": "NullPointerException", "thrown_stage": "state_intensity_particles"}
		draw_particles_args = [region, color, size_min, size_max, density, state_intensity, state_opacity, windx, windy, min_alpha, max_alpha, sin_scl_min, sin_scl_max, sin_mag_min, sin_mag_max, random_particle_rotation]
		ops.append(["draw_particles"] + draw_particles_args)
		if draw_particles_throws:
			return {"ops": ops, "windx": windx, "windy": windy, "noise": noise, "noise_assigned": noise_assigned, "layers": layers, "c1": c1, "draw_particles_args": draw_particles_args, "loop_truncated": loop_truncated, "thrown_error": "RuntimeException", "thrown_stage": "draw_particles"}
	return {"ops": ops, "windx": windx, "windy": windy, "noise": noise, "noise_assigned": noise_assigned, "layers": layers, "c1": c1, "draw_particles_args": draw_particles_args, "loop_truncated": loop_truncated, "thrown_error": null, "thrown_stage": null}


static func source_rain_weather_load_state(splashes_length: int) -> Dictionary:
	var ops: Array = [["super_load"]]
	var splashes: Array = []
	for i in range(splashes_length):
		splashes.append("splash-" + str(i))
		ops.append(["atlas_find", "splash-" + str(i)])
	return {"ops": ops, "splashes": splashes}

# RainWeather.drawOver(WeatherState) (N2924,
# RainWeather.java:29-32): delegate descriptor;
# the Weather rain callee is not ported, so the
# forward is an op with arguments in exact Java
# order -- xspeed before yspeed even though the
# field declaration lists yspeed first. Field
# reads before the state intensity read are
# pinned: a null state throws at intensity with
# stroke and color still unread. After load
# (20) in Java order.
static func source_rain_weather_draw_over_state(size_min: float, size_max: float, xspeed: float, yspeed: float, density: float, state_null: bool, intensity: float, stroke: float, color: Variant, draw_rain_throws: bool) -> Dictionary:
	var fields_read: Array = ["size_min", "size_max", "xspeed", "yspeed", "density"]
	if state_null:
		return {"ops": [], "fields_read": fields_read, "draw_rain_called": false, "thrown_error": "NullPointerException", "thrown_stage": "state_intensity"}
	fields_read.append("state_intensity")
	fields_read.append("stroke")
	fields_read.append("color")
	var ops: Array = [["draw_rain", size_min, size_max, xspeed, yspeed, density, intensity, stroke, color]]
	if draw_rain_throws:
		return {"ops": ops, "fields_read": fields_read, "draw_rain_called": true, "thrown_error": "DrawRainThrow", "thrown_stage": "draw_rain"}
	return {"ops": ops, "fields_read": fields_read, "draw_rain_called": true, "thrown_error": null, "thrown_stage": null}


# RainWeather.drawUnder(WeatherState) (N2924,
# RainWeather.java:34-37): delegate descriptor;
# the Weather splashes callee is not ported, so
# the forward is an op with arguments in exact
# Java order. The splashes array is forwarded
# by identity, null elements included. A null
# state throws at intensity before opacity is
# read. After drawOver (29) in Java order.
static func source_rain_weather_draw_under_state(splashes: Array, size_max: float, density: float, state_null: bool, intensity: float, opacity: float, splash_time_scale: float, stroke: float, color: Variant, liquid: Variant, draw_splashes_throws: bool) -> Dictionary:
	var fields_read: Array = ["splashes", "size_max", "density"]
	if state_null:
		return {"ops": [], "fields_read": fields_read, "draw_splashes_called": false, "thrown_error": "NullPointerException", "thrown_stage": "state_intensity"}
	fields_read.append("state_intensity")
	fields_read.append("state_opacity")
	fields_read.append("splash_time_scale")
	fields_read.append("stroke")
	fields_read.append("color")
	fields_read.append("liquid")
	var ops: Array = [["draw_splashes", splashes, size_max, density, intensity, opacity, splash_time_scale, stroke, color, liquid]]
	if draw_splashes_throws:
		return {"ops": ops, "fields_read": fields_read, "draw_splashes_called": true, "thrown_error": "DrawSplashesThrow", "thrown_stage": "draw_splashes"}
	return {"ops": ops, "fields_read": fields_read, "draw_splashes_called": true, "thrown_error": null, "thrown_stage": null}


# Weather.drawNoiseLayers(Texture,Color,float,
# float,float,float,float,float,int,float,float,
# float,float) (N2956, Weather.java:237-249):
# ops-descriptor pure-draw frame, precedent
# N2923/N2924. Tmp.c1 takes the color copy, then
# each layer forwards the SAME col object to
# drawNoise with scaled scl/opacity/speed and a
# growing offset; after each layer the multipliers
# grow and col.mul(layerColorM) darkens rgb only
# (alpha kept, components clamped), so the tint
# accumulates across layers. Zero or negative
# layers still set col and emit nothing; a null
# color explodes at the set before the loop and
# keeps the prior Tmp color; a drawNoise explosion
# stops the loop before that layer's multipliers
# and color mul. After RainWeather.drawUnder in
# this home, before drawNoise (251) in Java order.
static func source_weather_draw_noise_layers_state(noise_null: bool, noise_width: int, noise_height: int, color_null: bool, color: Color, noisescl: float, opacity: float, base_speed: float, intensity: float, vwindx: float, vwindy: float, layers: int, layer_speed_m: float, layer_alpha_m: float, layer_scl_m: float, layer_color_m: float, time: float, camera_null: bool, camera_x: float, camera_y: float, camera_width: float, camera_height: float, prior_color: Color, prior_u: float, prior_v: float, prior_u2: float, prior_v2: float, prior_width: int, prior_height: int, prior_texture_null: bool) -> Dictionary:
	var ops: Array = []
	var sspeed: float = 1.0
	var sscl: float = 1.0
	var salpha: float = 1.0
	var offset: float = 0.0
	var region_u: float = prior_u
	var region_v: float = prior_v
	var region_u2: float = prior_u2
	var region_v2: float = prior_v2
	var region_width: int = prior_width
	var region_height: int = prior_height
	var texture_null: bool = prior_texture_null
	var alpha_byte: Variant = null
	if color_null:
		return {"ops": ops, "col": prior_color, "sspeed": sspeed, "sscl": sscl, "salpha": salpha, "offset": offset, "layers_done": 0, "region_u": region_u, "region_v": region_v, "region_u2": region_u2, "region_v2": region_v2, "region_width": region_width, "region_height": region_height, "texture_null": texture_null, "alpha_byte": alpha_byte, "thrown_error": "NullPointerException", "thrown_stage": "color_set"}
	var col: Color = color
	var layers_done: int = 0
	for i in range(maxi(layers, 0)):
		var layer_scl: float = _weather_noise_f32(noisescl * sscl)
		var layer_opacity: float = _weather_noise_f32(salpha * opacity)
		var layer_speed: float = _weather_noise_f32(sspeed * base_speed)
		ops.append(["draw_noise", i, layer_scl, layer_opacity, layer_speed, offset])
		var sub: Dictionary = source_weather_draw_noise_state(noise_null, noise_width, noise_height, false, col, layer_scl, layer_opacity, layer_speed, intensity, vwindx, vwindy, offset, time, camera_null, camera_x, camera_y, camera_width, camera_height, region_u, region_v, region_u2, region_v2, region_width, region_height, texture_null)
		ops.append_array(sub["ops"])
		alpha_byte = sub["alpha_byte"]
		region_u = sub["region_u"]
		region_v = sub["region_v"]
		region_u2 = sub["region_u2"]
		region_v2 = sub["region_v2"]
		region_width = sub["region_width"]
		region_height = sub["region_height"]
		texture_null = sub["texture_null"]
		if sub["thrown_error"] != null:
			return {"ops": ops, "col": col, "sspeed": sspeed, "sscl": sscl, "salpha": salpha, "offset": offset, "layers_done": layers_done, "region_u": region_u, "region_v": region_v, "region_u2": region_u2, "region_v2": region_v2, "region_width": region_width, "region_height": region_height, "texture_null": texture_null, "alpha_byte": alpha_byte, "thrown_error": sub["thrown_error"], "thrown_stage": sub["thrown_stage"]}
		layers_done += 1
		sspeed = _weather_noise_f32(sspeed * layer_speed_m)
		salpha = _weather_noise_f32(salpha * layer_alpha_m)
		sscl = _weather_noise_f32(sscl * layer_scl_m)
		offset = _weather_noise_f32(offset + 0.29)
		col = _weather_noise_mul_color(col, layer_color_m)
	return {"ops": ops, "col": col, "sspeed": sspeed, "sscl": sscl, "salpha": salpha, "offset": offset, "layers_done": layers_done, "region_u": region_u, "region_v": region_v, "region_u2": region_u2, "region_v2": region_v2, "region_width": region_width, "region_height": region_height, "texture_null": texture_null, "alpha_byte": alpha_byte, "thrown_error": null, "thrown_stage": null}


# Weather.drawNoise(Texture,Color,float,float,
# float,float,float,float,float) (N2956,
# Weather.java:251-265): ops-descriptor pure-draw
# frame, precedent N2923/N2924. Alpha is set first
# as a clamped byte (int)(clamp(opacity) * 255),
# then tint takes the color rgb with that byte as
# alpha; neither is reset at the end. A null color
# explodes at tint after the alpha op. The region
# texture is assigned before the camera bounds, so
# a null camera explodes with the texture already
# swapped; a null noise texture explodes inside
# the region set reading texture.width, leaving
# the prior uv and size. Scroll wraps uv by the
# Java remainder and the rect height is negative.
# After drawNoiseLayers (237) in Java order.
static func source_weather_draw_noise_state(noise_null: bool, noise_width: int, noise_height: int, color_null: bool, color: Color, noisescl: float, opacity: float, base_speed: float, intensity: float, vwindx: float, vwindy: float, offset: float, time: float, camera_null: bool, camera_x: float, camera_y: float, camera_width: float, camera_height: float, prior_u: float, prior_v: float, prior_u2: float, prior_v2: float, prior_width: int, prior_height: int, prior_texture_null: bool) -> Dictionary:
	var ops: Array = []
	var clamped: float = opacity
	if clamped < 0.0:
		clamped = 0.0
	elif clamped > 1.0:
		clamped = 1.0
	var alpha_byte: int = 0
	if not is_nan(clamped):
		alpha_byte = int(clamped * 255.0)
	ops.append(["alpha", opacity, alpha_byte])
	if color_null:
		return {"ops": ops, "alpha_byte": alpha_byte, "tint_color": null, "speed": null, "windx": null, "windy": null, "scale": null, "scroll": null, "bounds": null, "region_u": prior_u, "region_v": prior_v, "region_u2": prior_u2, "region_v2": prior_v2, "region_width": prior_width, "region_height": prior_height, "texture_null": prior_texture_null, "thrown_error": "NullPointerException", "thrown_stage": "tint"}
	var tint_color: Color = Color(color.r, color.g, color.b, _weather_noise_f32(float(alpha_byte) / 255.0))
	ops.append(["tint", tint_color])
	var speed: float = _weather_noise_f32(base_speed * intensity)
	var windx: float = _weather_noise_f32(vwindx * speed)
	var windy: float = _weather_noise_f32(vwindy * speed)
	var scale: float = _weather_noise_f32(1.0 / noisescl)
	var scroll: float = _weather_noise_f32(_weather_noise_f32(time * scale) + offset)
	var texture_null: bool = noise_null
	if camera_null:
		return {"ops": ops, "alpha_byte": alpha_byte, "tint_color": tint_color, "speed": speed, "windx": windx, "windy": windy, "scale": scale, "scroll": scroll, "bounds": null, "region_u": prior_u, "region_v": prior_v, "region_u2": prior_u2, "region_v2": prior_v2, "region_width": prior_width, "region_height": prior_height, "texture_null": texture_null, "thrown_error": "NullPointerException", "thrown_stage": "camera_bounds"}
	var bounds_x: float = _weather_noise_f32(camera_x - _weather_noise_f32(camera_width / 2.0))
	var bounds_y: float = _weather_noise_f32(camera_y - _weather_noise_f32(camera_height / 2.0))
	var bounds: Array = [bounds_x, bounds_y, camera_width, camera_height]
	if noise_null:
		return {"ops": ops, "alpha_byte": alpha_byte, "tint_color": tint_color, "speed": speed, "windx": windx, "windy": windy, "scale": scale, "scroll": scroll, "bounds": bounds, "region_u": prior_u, "region_v": prior_v, "region_u2": prior_u2, "region_v2": prior_v2, "region_width": prior_width, "region_height": prior_height, "texture_null": texture_null, "thrown_error": "NullPointerException", "thrown_stage": "region_set"}
	var region_u: float = _weather_noise_f32(bounds_x * scale)
	var region_v: float = _weather_noise_f32(bounds_y * scale)
	var region_u2: float = _weather_noise_f32(_weather_noise_f32(bounds_x + camera_width) * scale)
	var region_v2: float = _weather_noise_f32(_weather_noise_f32(bounds_y + camera_height) * scale)
	var region_width: int = _weather_noise_round(_weather_noise_f32(absf(_weather_noise_f32(region_u2 - region_u)) * float(noise_width)))
	var region_height: int = _weather_noise_round(_weather_noise_f32(absf(_weather_noise_f32(region_v2 - region_v)) * float(noise_height)))
	if region_width == 1 and region_height == 1:
		var adjust_x: float = _weather_noise_f32(0.25 / float(noise_width))
		region_u = _weather_noise_f32(region_u + adjust_x)
		region_u2 = _weather_noise_f32(region_u2 - adjust_x)
		var adjust_y: float = _weather_noise_f32(0.25 / float(noise_height))
		region_v = _weather_noise_f32(region_v + adjust_y)
		region_v2 = _weather_noise_f32(region_v2 - adjust_y)
	var scroll_x: float = _weather_noise_f32(-windx * scroll)
	var scroll_y: float = _weather_noise_f32(-windy * scroll)
	if scroll_x != 0.0:
		var width_uv: float = _weather_noise_f32(_weather_noise_f32(region_u2 - region_u) * float(noise_width))
		region_u = _weather_noise_f32(fmod(_weather_noise_f32(region_u + scroll_x), 1.0))
		region_u2 = _weather_noise_f32(region_u + _weather_noise_f32(width_uv / float(noise_width)))
	if scroll_y != 0.0:
		var height_uv: float = _weather_noise_f32(_weather_noise_f32(region_v2 - region_v) * float(noise_height))
		region_v = _weather_noise_f32(fmod(_weather_noise_f32(region_v + scroll_y), 1.0))
		region_v2 = _weather_noise_f32(region_v + _weather_noise_f32(height_uv / float(noise_height)))
	ops.append(["rect", [region_u, region_v, region_u2, region_v2, region_width, region_height], camera_x, camera_y, camera_width, -camera_height])
	return {"ops": ops, "alpha_byte": alpha_byte, "tint_color": tint_color, "speed": speed, "windx": windx, "windy": windy, "scale": scale, "scroll": scroll, "bounds": bounds, "region_u": region_u, "region_v": region_v, "region_u2": region_u2, "region_v2": region_v2, "region_width": region_width, "region_height": region_height, "texture_null": texture_null, "thrown_error": null, "thrown_stage": null}


static func _weather_noise_f32(value: float) -> float:
	return PackedFloat32Array([value])[0]


static func _weather_noise_round(value: float) -> int:
	if is_nan(value):
		return 0
	var rounded: float = floor(value + 0.5)
	if rounded > 2147483647.0:
		return 2147483647
	if rounded < -2147483648.0:
		return -2147483648
	return int(rounded)


static func _weather_noise_mul_color(c: Color, value: float) -> Color:
	var r: float = _weather_noise_f32(c.r * value)
	var g: float = _weather_noise_f32(c.g * value)
	var b: float = _weather_noise_f32(c.b * value)
	if r < 0.0:
		r = 0.0
	elif r > 1.0:
		r = 1.0
	if g < 0.0:
		g = 0.0
	elif g > 1.0:
		g = 1.0
	if b < 0.0:
		b = 0.0
	elif b > 1.0:
		b = 1.0
	return Color(r, g, b, c.a)


# SectorPreset.isHidden() (N2583, SectorPreset.java:123-125):
#     @Override
#     public boolean isHidden(){
#         return description == null;
#     }
# The `description` field is @Nullable, inherited
# from UnlockableContent (UnlockableContent.java:32);
# its presence is a precomputed bool input -- the
# frame models the PRESENCE of the description,
# not its string content.
# Sixth of the seven N2583 bundled isHidden()
# overrides (ordinal 9), after Weather.
# This function ports ONLY isHidden: it does not
# touch getContentType() (N2582, same file) or the
# sector-preset loading path.
static func source_sector_preset_is_hidden_state(description_present: bool) -> Dictionary:
	return {"is_hidden": not description_present}

# Planet.isHidden() (N2583, Planet.java:520-522):
#     @Override
#     public boolean isHidden(){
#         return true;
#     }
# The constant true (a trivial-default: a planet is
# always hidden). The function takes no params.
# Seventh of the seven N2583 bundled isHidden()
# overrides (ordinal 13), after SectorPreset --
# N2583 closes the isHidden family (7 overrides;
# the base default UnlockableContent.isHidden()
# stays a spare for a later ctype-cluster slice).
# This function ports ONLY isHidden: it does not
# touch getContentType() (N2582, same file) or
# visible() (a spare for C8-21 BACKUP-D) or
# hasGrid()/isLandable() (spares for C8-21
# BACKUP-D).
static func source_planet_is_hidden_state() -> Dictionary:
	return {"is_hidden": true}

# UnlockableContent.loadIcon() (N2801,
# UnlockableContent.java:108-118): the nested atlas
# fallback chain. Frame: Pixmap/atlas descriptor --
# the atlas is a presence map, find ops are emitted
# in Java evaluation order (innermost candidate
# name+1 first, ui find last) while the winner is
# the first present candidate from the outermost
# (fullOverride, empty string when null) inward.
# Third of the six N2801 bundled methods, before
# isBanned (Java 125) in Java order.
# TRAP (ui fallback): a missing -ui region yields
# the full icon itself, never null when full found.
static func source_unlockable_content_load_icon_state(name: String, content_type_name: String, full_override: Variant, atlas: Dictionary) -> Dictionary:
	var chain: Array = [name + "1", content_type_name + "-" + name, name, name + "-full", content_type_name + "-" + name + "-full", full_override if full_override != null else ""]
	var ops: Array = []
	for candidate in chain:
		ops.append({"op": "atlas_find", "name": candidate, "found": atlas.has(candidate)})
	var full_icon: Variant = null
	for i in range(chain.size() - 1, -1, -1):
		if atlas.has(chain[i]):
			full_icon = atlas[chain[i]]
			break
	var ui_name: String = content_type_name + "-" + name + "-ui"
	ops.append({"op": "atlas_find", "name": ui_name, "found": atlas.has(ui_name)})
	var ui_icon: Variant = atlas[ui_name] if atlas.has(ui_name) else full_icon
	return {"ops": ops, "full_icon": full_icon, "ui_icon": ui_icon}

# UnlockableContent.isBanned() (N2605, UnlockableContent.java:128-130):
#     public boolean isBanned(){
#         return false;
#     }
# A zero-param constant base default: unlockable
# content is not banned unless a subclass
# override says otherwise (the UnitType override
# is live and is NOT ported here). First of the
# four N2605 bundled UnlockableContent methods
# (Java 128), right after the N2583 isHidden
# family. This function ports ONLY isBanned: it
# does not touch getLogicId() (live, same class)
# or showUnlock() (N2599, same class).
static func source_unlockable_content_is_banned_state() -> Dictionary:
	return {"is_banned": false}

# UnlockableContent.isOnPlanet(Planet) (N2605, UnlockableContent.java:132-134):
#     public boolean isOnPlanet(@Nullable Planet planet){
#         return planet == null || planet == Planets.sun || shownPlanets.isEmpty() || shownPlanets.contains(planet);
#     }
# A pure four-way OR over precomputed bools: the
# planet presence (the @Nullable parameter), the
# sun identity test (Planets.sun, the static
# singleton at Planets.java:29), the emptiness
# of the shownPlanets set
# (UnlockableContent.java:57) and the set
# containing the planet. The frame carries the
# four tests, never the live Planet or
# ObjectSet. Second of the four N2605 bundled
# methods (Java 132), after isBanned.
# This function ports ONLY isOnPlanet.
static func source_unlockable_content_is_on_planet_state(planet_present: bool, planet_is_sun: bool, shown_planets_empty: bool, shown_planets_contains_planet: bool) -> Dictionary:
	return {"is_on_planet": not planet_present or planet_is_sun or shown_planets_empty or shown_planets_contains_planet}

# UnlockableContent.getLogicId() (N2613, UnlockableContent.java:136-137):
#     public int getLogicId(){
#         return logicVars.lookupLogicId(this);
#     }
# The logicVars lookup is precomputed: the
# frame carries the resolved logic id and the
# GD function is the identity on it. Between
# isOnPlanet (132) and displayDescription
# (140) in Java order. This function ports
# ONLY getLogicId.
static func source_unlockable_content_get_logic_id_state(logic_id: int) -> Dictionary:
	return {"logic_id": logic_id}

# UnlockableContent.displayDescription() (N2607, UnlockableContent.java:140-142):
#     public String displayDescription(){
#         return minfo.mod == null ? description : description + "\n" + Core.bundle.format("mod.display", minfo.mod.meta.displayName);
#     }
# The ternary picks the bare description when
# no mod loaded the content (minfo.mod == null)
# and appends the precomputed mod suffix ("\n"
# + the bundle lookup) when one did. The
# bundle lookup is NOT modeled -- the frame
# carries mod_suffix already computed. A suffix
# passed with mod_present false is ignored.
# Fifth and last of the five N2607 bundled
# methods (Java 140), between isOnPlanet and
# isHidden in Java order. This function ports
# ONLY displayDescription: it does not touch
# getLogicId() (live, same class).
static func source_unlockable_content_display_description_state(description: String, mod_present: bool, mod_suffix: String) -> Dictionary:
	return {"display_description": description if not mod_present else description + mod_suffix}


# UnlockableContent.researchRequirements() (N2866,
# UnlockableContent.java:201-203): twin-register via
# N1311. Base default returns shared ItemStack.empty.
static func source_unlockable_content_research_requirements_state(empty_stacks: Array) -> Dictionary:
	return {"requirements": empty_stacks}

# UnlockableContent.emoji() (N2668, UnlockableContent.java:205-206):
#     public String emoji(){
#         return Fonts.getUnicodeStr(name);
#     }
# Frame: the lookup key is the precomputed content `name` and the
# Fonts stringIcons map is precomputed (Fonts.java:141,
# stringIcons.put(name, ((char)ch) + "")); GD reads the map with
# the Java default "" for a missing name. The live Fonts class is
# never carried into the frame.
# First of the three N2668 emoji methods, in Java order (emoji 205,
# emojiChar 209, hasEmoji 214), between displayDescription (140)
# and isHidden (229).
static func source_unlockable_content_emoji_state(name: String, string_icons: Dictionary) -> Dictionary:
	return {"emoji": string_icons.get(name, "")}

# UnlockableContent.emojiChar() (N2668, UnlockableContent.java:209-210):
#     public int emojiChar(){
#         return Fonts.getUnicode(name);
#     }
# Frame: the lookup key is the precomputed content `name` and the
# Fonts unicodeIcons map is precomputed (Fonts.java:140,
# unicodeIcons.put(name, ch)); GD reads the map with the Java
# default 0 for a missing name. The live Fonts class is never
# carried into the frame.
# Second of the three N2668 emoji methods, in Java order (emoji 205,
# emojiChar 209, hasEmoji 214), between displayDescription (140)
# and isHidden (229).
static func source_unlockable_content_emoji_char_state(name: String, unicode_icons: Dictionary) -> Dictionary:
	return {"emoji_char": unicode_icons.get(name, 0)}

# UnlockableContent.hasEmoji() (N2668, UnlockableContent.java:214-215):
#     public boolean hasEmoji(){
#         return Fonts.hasUnicodeStr(name);
#     }
# Frame: the lookup key is the precomputed content `name` and the
# Fonts stringIcons map is precomputed (Fonts.java:141); GD checks
# membership with the Java semantics (containsKey). The live Fonts
# class is never carried into the frame.
# Third and last of the three N2668 emoji methods, in Java order
# (emoji 205, emojiChar 209, hasEmoji 214), between
# displayDescription (140) and isHidden (229).
static func source_unlockable_content_has_emoji_state(name: String, string_icons: Dictionary) -> Dictionary:
	return {"has_emoji": string_icons.has(name)}


# UnlockableContent.getDependencies(Cons) (N2866,
# UnlockableContent.java:220-222): twin-register via
# N1316. Empty base body; cons is never invoked.
static func source_unlockable_content_get_dependencies_state(cons: Variant) -> Dictionary:
	return {"ops": [], "cons_called": false, "cons": cons}

# UnlockableContent.isHidden() (N2605, UnlockableContent.java:229-231):
#     public boolean isHidden(){
#         return false;
#     }
# A zero-param constant base default (the
# javadoc at UnlockableContent.java:228: whether
# this content is always hidden in the content
# database dialog). This is the BASE of the
# isHidden family -- the eighth member, after
# the seven N2583 overrides above; it lives in
# the ctype cluster, so it is bundled here, not
# in N2583. Third of the four N2605 bundled
# methods (Java 229), after isOnPlanet.
# This function ports ONLY isHidden: it does
# not touch showUnlock() (N2599, same class).
static func source_unlockable_content_is_hidden_state() -> Dictionary:
	return {"is_hidden": false}

# UnlockableContent.logicVisible() (N2605, UnlockableContent.java:238-240):
#     public boolean logicVisible(){
#         return !isHidden();
#     }
# A zero-param delegate: the Java body negates
# the virtual isHidden() call, so the GD
# function delegates into the GD isHidden
# function of this same slice (the base
# default, right above) and negates its
# envelope value -- the constant is NOT
# duplicated here. Fourth and last of the four
# N2605 bundled methods (Java 238), before the
# N2584 toString family. This function ports
# ONLY logicVisible.
static func source_unlockable_content_logic_visible_state() -> Dictionary:
	return {"logic_visible": not source_unlockable_content_is_hidden_state()["is_hidden"]}

# UnlockableContent.unlock() (N2747, UnlockableContent.java:243-251):
# guard reads the raw fields !unlocked && !alwaysUnlocked
# (not unlocked()); body order is field set, settings put,
# onUnlock hook, UnlockEvent fire -- the last two are flags,
# their bodies are not ported. An alwaysUnlocked content with
# unlocked=false stays false and fires nothing.
static func source_unlockable_content_unlock_state(name: String, unlocked: bool, always_unlocked: bool) -> Dictionary:
	if not unlocked and not always_unlocked:
		return {"unlocked": true, "settings_ops": [{"op": "put", "key": name + "-unlocked", "value": true}], "on_unlock_called": true, "unlock_event_fired": true}
	return {"unlocked": unlocked, "settings_ops": [], "on_unlock_called": false, "unlock_event_fired": false}

# UnlockableContent.quietUnlock() (N2747, UnlockableContent.java:254-259):
# unlocked_now is the precomputed unlocked() bool (callee body
# not quoted or ported; locked() stays F4). No onUnlock hook,
# no UnlockEvent. When unlocked() reads true via alwaysUnlocked
# while the field is false, the field stays false.
static func source_unlockable_content_quiet_unlock_state(name: String, unlocked: bool, unlocked_now: bool) -> Dictionary:
	if not unlocked_now:
		return {"unlocked": true, "settings_ops": [{"op": "put", "key": name + "-unlocked", "value": true}]}
	return {"unlocked": unlocked, "settings_ops": []}


# UnlockableContent.unlockedNowHost() (N2866,
# UnlockableContent.java:261-263): twin-register via
# N2124. Short-circuit: non-campaign is true without
# evaluating unlockedHost.
static func source_unlockable_content_unlocked_now_host_state(is_campaign: bool, unlocked_host: bool) -> Dictionary:
	if not is_campaign:
		return {"unlocked_now_host": true, "host_evaluated": false}
	return {"unlocked_now_host": unlocked_host, "host_evaluated": true}

# UnlockableContent.unlockedHost() (N2678,
# UnlockableContent.java:266-270):
#     public boolean unlockedHost(){
#         return net != null && net.client() ?
#             alwaysUnlocked || state.rules.researched.contains(this) :
#             unlocked || alwaysUnlocked;
#     }
# Frame (C8-32 SLOT-B13): net_is_client is the
# precomputed net != null && net.client() bool
# (net null reads false; the Net.client() callee
# body is NOT quoted or ported here -- it stays
# twin-pending via N804); researched_contains is
# the precomputed state.rules.researched
# .contains(this) bool; unlocked and
# always_unlocked are the two content fields.
# The client branch deliberately does NOT read
# the unlocked field -- on a client the host
# unlock state is alwaysUnlocked or the host
# researched set only. First of the three N2678
# bundled methods (Java 266), after logicVisible
# (N2605, Java 238). unlockedNowHost() (Java
# 261) is NOT ported here -- its decl+return
# pair is owned by N2124 (twin-pending). This
# function ports ONLY unlockedHost.
static func source_unlockable_content_unlocked_host_state(net_is_client: bool, researched_contains: bool, unlocked: bool, always_unlocked: bool) -> Dictionary:
	if net_is_client:
		return {"unlocked_host": always_unlocked or researched_contains}
	return {"unlocked_host": unlocked or always_unlocked}

# UnlockableContent.unlockedNow() (N2678,
# UnlockableContent.java:273-275):
#     public boolean unlockedNow(){
#         return unlocked() || !state.isCampaign();
#     }
# Frame (C8-32 SLOT-B13): the four unlocked()
# frame bools plus is_campaign, the precomputed
# state.isCampaign() bool (call-line only; the
# callee body is not quoted here). The GD
# function delegates into the GD unlocked()
# function of this same slice (right below) --
# the branch logic is NOT duplicated here -- and
# ORs in not is_campaign, Java order (unlocked()
# first). Second of the three N2678 bundled
# methods (Java 273). This function ports ONLY
# unlockedNow.
static func source_unlockable_content_unlocked_now_state(net_is_client: bool, researched_contains: bool, unlocked: bool, always_unlocked: bool, is_campaign: bool) -> Dictionary:
	return {"unlocked_now": source_unlockable_content_unlocked_state(net_is_client, researched_contains, unlocked, always_unlocked)["unlocked"] or not is_campaign}

# UnlockableContent.unlocked() (N2678,
# UnlockableContent.java:277-281):
#     public boolean unlocked(){
#         return net != null && net.client() ?
#             alwaysUnlocked || unlocked || state.rules.researched.contains(this) :
#             unlocked || alwaysUnlocked;
#     }
# Frame (C8-32 SLOT-B13): same four precomputed
# bools as unlockedHost above. Unlike
# unlockedHost, the client branch DOES read the
# unlocked field. Third and last of the three
# N2678 bundled methods (Java 277), before the
# N2607 Content.toString family. locked() (Java
# 291) stays F4 frame-blocked and
# researchRequirements() stays twin-pending;
# neither is ported here. This function ports
# ONLY unlocked.
static func source_unlockable_content_unlocked_state(net_is_client: bool, researched_contains: bool, unlocked: bool, always_unlocked: bool) -> Dictionary:
	if net_is_client:
		return {"unlocked": always_unlocked or unlocked or researched_contains}
	return {"unlocked": unlocked or always_unlocked}

# UnlockableContent.clearUnlock() (N2747, UnlockableContent.java:284-289):
# only a true unlocked field is cleared and written back as
# false; alwaysUnlocked is not read, no event or hook fires.
static func source_unlockable_content_clear_unlock_state(name: String, unlocked: bool) -> Dictionary:
	if unlocked:
		return {"unlocked": false, "settings_ops": [{"op": "put", "key": name + "-unlocked", "value": false}]}
	return {"unlocked": false, "settings_ops": []}



# UnlockableContent.locked() (N2866, UnlockableContent.java:
# 291-293): frame F4, unlocked() precomputed bool.
static func source_unlockable_content_locked_state(unlocked: bool) -> Dictionary:
	return {"locked": not unlocked}

# MappableContent.toString() (N2866, MappableContent.java:
# 16-18): twin-register via N1784. Name verbatim, no
# localizedName, no type/id suffix.
static func source_mappable_content_to_string_state(name: Variant) -> Dictionary:
	return {"to_string": name}

# Content.toString() (N2607, Content.java:74-76):
#     public String toString(){
#         return getContentType().name() + "#" + id;
#     }
# The base-class toString of the Content
# hierarchy: the enum name is the BARE constant
# name (Enum.name() never carries the
# ContentType. prefix) and the short id prints
# as a plain int (Java promotes short to int;
# GD int is 64-bit, no wrap). Item, Liquid and
# StatusEffect override it with `return
# localizedName;` (N2584); MappableContent
# .toString() is twin-pending (N1784) and is
# NOT ported here. Fourth of the five N2607
# bundled methods, right before the N2584
# toString family. This function ports ONLY
# Content.toString.
static func source_content_to_string_state(content_type_name: String, id: int) -> Dictionary:
	return {"to_string": content_type_name + "#" + str(id)}

# Item.toString() (N2584, Item.java:114-116):
#     public String toString(){
#         return localizedName;
#     }
# The localized display name, inherited from
# UnlockableContent (UnlockableContent.java:30,
# `public String localizedName;`), passed in as a
# precomputed String input and returned unchanged
# in the one-key envelope. The bundle lookup that
# fills localizedName (UnlockableContent.java:90)
# is NOT modeled here -- the frame carries the
# already-localized string.
# TRAP (name never read): the body never reads
# the `name` field, so any input -- empty, equal
# to name, different from name -- is returned
# unchanged. TRAP (String, not int): Dictionary
# equality in Godot 4 is type-strict -- the value
# is a real String, not an int. First of the three
# N2584 bundled toString() overrides (ordinal 0),
# after the N2583 isHidden family. This function
# ports ONLY toString: it does not touch
# getContentType() (N2581, same file) or
# isHidden() (N2583, same file).
static func source_item_to_string_state(localized_name: String) -> Dictionary:
	return {"to_string": localized_name}

# Item.sense(LAccess) (N2674, Item.java:149-153): the color sensor
# returns the item color packed as double bits, the id sensor the
# logic id, every other sensor NaN. Frame: the sensor name plus the
# precomputed color double bits and logic id; the live Item, its
# Color and the logic registry are never carried into the frame.
# First of the three N2674 bundled sense() overrides, after
# toString (Java 114) in the Item family, before getAllOres
# (Java 162). senseObject() is NOT ported here (twin via N1365).
static func source_item_sense_state(sensor: String, color_double_bits: float, logic_id: int) -> Dictionary:
	if sensor == "color":
		return {"sense": color_double_bits}
	if sensor == "id":
		return {"sense": float(logic_id)}
	return {"sense": NAN}

# Item.senseObject(LAccess) (N2864, Item.java:156-159): twin-register
# via original owner N1365 (approved 2026-12-21); the name
# sensor returns the name field, every other sensor the
# noSensed sentinel by identity.
static func source_item_sense_object_state(sensor: String, content_name: Variant, no_sensed: Variant) -> Dictionary:
	return {"sense_object": content_name if sensor == "name" else no_sensed}

# Item.getAllOres() (N2645, Item.java:162-163):
#     public static Seq<Item> getAllOres(){
#         return content.blocks().select(b -> b instanceof OreBlock).map(b -> b.itemDrop);
#     }
# Frame: the block list arrives precomputed as {is_ore: bool, item_drop: String}
# dicts; GD does the select+map for real (Vars.content READ is a lookup --
# Tier B per C8-27 section 0.2). Fourth of the six N2645 bundled methods,
# after toString (Java 114) in the Item family, before the Liquid toString
# that follows it.
static func source_item_get_all_ores_state(blocks: Array) -> Dictionary:
	var ores: Array = []
	for b in blocks:
		if b["is_ore"]:
			ores.append(b["item_drop"])
	return {"ores": ores}

# Liquid.sense(LAccess) (N2674, Liquid.java:171-175): the color
# sensor returns the liquid color packed as double bits, the id
# sensor the logic id, every other sensor NaN. Frame: the sensor
# name plus the precomputed color double bits and logic id; the
# live Liquid, its Color and the logic registry are never carried
# into the frame. Second of the three N2674 bundled sense()
# overrides, before the Liquid toString (Java 184) that follows
# it. senseObject() is NOT ported here (twin via N1365).
static func source_liquid_sense_state(sensor: String, color_double_bits: float, logic_id: int) -> Dictionary:
	if sensor == "color":
		return {"sense": color_double_bits}
	if sensor == "id":
		return {"sense": float(logic_id)}
	return {"sense": NAN}

# Liquid.senseObject(LAccess) (N2864, Liquid.java:178-181): twin-register
# via original owner N1365 (approved 2026-12-21); the name
# sensor returns the name field, every other sensor the
# noSensed sentinel by identity.
static func source_liquid_sense_object_state(sensor: String, content_name: Variant, no_sensed: Variant) -> Dictionary:
	return {"sense_object": content_name if sensor == "name" else no_sensed}

# Liquid.toString() (N2584, Liquid.java:184-186):
#     public String toString(){
#         return localizedName;
#     }
# The localized display name, inherited from
# UnlockableContent (UnlockableContent.java:30,
# `public String localizedName;`), passed in as a
# precomputed String input and returned unchanged.
# TRAP (name never read): the body never reads
# the `name` field, so any input is returned
# unchanged. Second of the three N2584 bundled
# toString() overrides (ordinal 4), after Item.
# This function ports ONLY toString: it does not
# touch getContentType() (N2581, same file),
# isHidden() (N2583, same file), canExtinguish()
# or barColor() (spares for C8-21 BACKUP-E).
static func source_liquid_to_string_state(localized_name: String) -> Dictionary:
	return {"to_string": localized_name}

# StatusEffect.reactsWith(StatusEffect) (N2629, StatusEffect.java:211-212):
#     public boolean reactsWith(StatusEffect effect){
#         return transitions.containsKey(effect);
#     }
# A pure map-membership check on a precomputed
# bool: the effect reacts with the given effect
# exactly when a transition for it is registered
# (transitions StatusEffect.java:71). The frame
# carries the lookup result as has_transition --
# the transitions map itself is never carried
# in. Third of the seven N2629 bundled methods,
# before toString (Java order 211 < 244).
static func source_status_effect_reacts_with_state(has_transition: bool) -> Dictionary:
	return {"reacts_with": has_transition}


# StatusEffect.applyTransition(Unit,StatusEffect,
# StatusEntry,float) (N2871, StatusEffect.java:221-228):
# descriptor lookup transitions.get(to); a present
# handler runs handle(unit, entry, time) and returns
# true, an absent or stored-null handler returns
# false with no handle leg.
static func source_status_effect_apply_transition_state(unit: Variant, to: Variant, entry: Variant, time: float, transitions: Dictionary) -> Dictionary:
	var handler: Variant = transitions.get(to)
	if handler != null:
		return {"applied": true, "ops": [["handle", unit, entry, time]], "handler": handler}
	return {"applied": false, "ops": [], "handler": null}

# StatusEffect.applied(Unit, float, boolean)
# (N2782, StatusEffect.java:230-232): entity-frame
# confirmed at numbering 2026-12-15. The time
# argument is never read by the Java body; the
# effect op fires when not extend or apply_extend.
static func source_status_effect_applied_state(effect: Dictionary, unit: Dictionary, time: float, extend: bool) -> Dictionary:
	if not extend or effect.get("apply_extend"):
		return {"ops": [{"op": "apply_effect_at", "effect": effect.get("apply_effect"), "x": unit.get("x"), "y": unit.get("y"), "rotation": 0.0, "color": effect.get("apply_color"), "parent": unit if effect.get("parentize_apply_effect") else null}], "applied": true}
	return {"ops": [], "applied": false}

# StatusEffect.createIcons(MultiPacker) (N2782,
# StatusEffect.java:235-241): packer descriptor
# ops; super body is empty, outline op carries
# page ui, make-new true, gray hex and radius 3.
static func source_status_effect_create_icons_state(effect: Dictionary, packer: Dictionary) -> Dictionary:
	var ops: Array = [{"op": "super_create_icons", "packer": packer}]
	if effect.get("outline"):
		ops.append({"op": "make_outline", "page": "ui", "packer": packer, "region": effect.get("ui_icon"), "make_new": true, "outline_color": "454545", "outline_radius": 3})
	return {"ops": ops}

# StatusEffect.toString() (N2584, StatusEffect.java:244-246):
#     public String toString(){
#         return localizedName;
#     }
# The localized display name, inherited from
# UnlockableContent (UnlockableContent.java:30,
# `public String localizedName;`), passed in as a
# precomputed String input and returned unchanged.
# TRAP (name never read): the body never reads
# the `name` field, so any input is returned
# unchanged. Third of the three N2584 bundled
# toString() overrides (ordinal 5), after Liquid --
# N2584 closes the toString family (the three
# overrides that return localizedName). This
# function ports ONLY toString: it does not touch
# getContentType() (N2581, same file) or
# isHidden() (N2583, same file).
static func source_status_effect_to_string_state(localized_name: String) -> Dictionary:
	return {"to_string": localized_name}

# ItemStack.set(Item, int) (N2624, ItemStack.java:25-29):
#     public ItemStack set(Item item, int amount){
#         this.item = item;
#         this.amount = amount;
#         return this;
#     }
# Java MUTATES the receiver and returns this -- in
# the data frame, a FRESH top-level Dictionary
# {"item": <name>, "amount": <int>} built from the
# two precomputed inputs (the N2457/N2498
# Dictionary model: item is the content name,
# amount is a real int). The mutation is
# unobservable in the value frame (the C8-25 G5
# decision), so set takes no stack input at all:
# both fields are replaced at once. First of the
# five N2624 bundled ItemStack helpers, before
# ItemStack.copy (Java order: set is the first
# ItemStack method).
# TRAP (ctor guard not modeled): the ItemStack ctor
# null-guard (ItemStack.java:14, item null ->
# Items.copper) does NOT fire in the set frame --
# the input is a valid item name, so the guard is
# never modeled here. TRAP (int, not float):
# Dictionary equality in Godot 4 is type-strict --
# the amount is a real int. This function ports
# ONLY set: it does not touch equals(Object)
# (ItemStack.java:77-79, a different method).
static func source_item_stack_set_state(item_name: String, amount: int) -> Dictionary:
	var stack: Dictionary = {
		"item": item_name,
		"amount": amount,
	}
	return {"stack": stack}

# ItemStack.copy() (N2585, ItemStack.java:31-33):
#     public ItemStack copy(){
#         return new ItemStack(item, amount);
#     }
# A pure function that builds a NEW stack from the
# same item and amount -- in the data frame, a fresh
# top-level Dictionary {"item": <name>, "amount":
# <int>} built from the input stack's two fields
# (the N2457/N2498 Dictionary model: item is the
# content name, amount is a real int). The item and
# amount are values, not references, so the fresh
# Dictionary is a full copy in observable terms (the
# shared Item reference of Java `new ItemStack(item,
# amount)` is unobservable: content is unique by
# name). First of the four N2585 bundled stack
# methods, after the N2584 toString family.
# TRAP (ctor guard not modeled): the ItemStack ctor
# null-guard (ItemStack.java:14, item null ->
# Items.copper) does NOT fire in the copy frame --
# the input is a valid stack, so the guard is never
# modeled here. TRAP (int, not float): Dictionary
# equality in Godot 4 is type-strict -- the amount
# is a real int. This function ports ONLY copy: it
# does not touch equals(Object) (ItemStack.java:
# 77-79, a different method).
static func source_item_stack_copy_state(stack: Dictionary) -> Dictionary:
	var copy: Dictionary = {
		"item": stack.get("item", ""),
		"amount": int(stack.get("amount", 0)),
	}
	return {"copy": copy}

# ItemStack.equals(ItemStack) (N2585, ItemStack.java:35-37):
#     public boolean equals(ItemStack other){
#         return other != null && other.item == item && other.amount == amount;
#     }
# A pure predicate: the item compared by identity
# in Java, by content name in the data frame
# (content is unique by name), and the amount by
# int ==. The type guard comes first (the N2457
# precedent): a null or non-Dictionary other is
# never equal, because `==` against a
# non-Dictionary is an invalid operation in
# GDScript. Second of the four N2585 bundled stack
# methods, after ItemStack.copy (Java order).
# TRAP (typed overload only): equals(Object)
# (ItemStack.java:77-79, with a `this == o`
# shortcut) is a DIFFERENT method -- it is NOT
# ported here, and the shortcut is not modeled:
# GDScript has no reference-identity operator for
# Dictionary, and the shortcut is unobservable
# anyway (the field comparison returns true for a
# stack compared with itself). This function ports
# ONLY the typed overload.
static func source_item_stack_equals_state(stack: Dictionary, other: Variant) -> Dictionary:
	if not (other is Dictionary):
		return {"equals": false}
	var other_stack: Dictionary = other
	return {"equals": stack.get("item", "") == other_stack.get("item", "") and int(stack.get("amount", 0)) == int(other_stack.get("amount", 0))}

# LiquidStack.set(Liquid, float) (N2625, LiquidStack.java:23-27):
#     public LiquidStack set(Liquid liquid, float amount){
#         this.liquid = liquid;
#         this.amount = amount;
#         return this;
#     }
# Java MUTATES the receiver and returns this; GD
# returns a NEW top-level Dictionary {"liquid":
# <name>, "amount": <float>} built from the two
# precomputed inputs (the N2457/N2498 Dictionary
# model: liquid is the content name, amount is a
# real float). The mutation is unobservable in the
# value frame (the C8-25 G5 decision), so set takes
# no stack input at all: both fields are replaced
# at once. First of the six N2625 bundled
# LiquidStack + PayloadStack helpers, before
# LiquidStack.copy (Java order: set is the first
# LiquidStack method).
# TRAP (float, not int): Dictionary equality in
# Godot 4 is type-strict -- the amount is a real
# float. This function ports ONLY set: it does not
# touch equals(Object) (LiquidStack.java:67-71, a
# different method).
static func source_liquid_stack_set_state(liquid_name: String, amount: float) -> Dictionary:
	var stack: Dictionary = {
		"liquid": liquid_name,
		"amount": amount,
	}
	return {"stack": stack}

# LiquidStack.copy() (N2585, LiquidStack.java:29-31):
#     public LiquidStack copy(){
#         return new LiquidStack(liquid, amount);
#     }
# A pure function that builds a NEW stack from the
# same liquid and amount -- in the data frame, a
# fresh top-level Dictionary {"liquid": <name>,
# "amount": <float>} built from the input stack's
# two fields (the N2457/N2498 Dictionary model:
# liquid is the content name, amount is a real
# float). The liquid and amount are values, not
# references, so the fresh Dictionary is a full copy
# in observable terms (the shared Liquid reference
# of Java `new LiquidStack(liquid, amount)` is
# unobservable: content is unique by name). Third
# of the four N2585 bundled stack methods, after
# ItemStack.equals (Java order: ItemStack before
# LiquidStack, item < liquid).
# TRAP (float, not int): Dictionary equality in
# Godot 4 is type-strict -- the amount is a real
# float. This function ports ONLY copy: it does not
# touch equals(Object) (LiquidStack.java:67-71, a
# different method).
static func source_liquid_stack_copy_state(stack: Dictionary) -> Dictionary:
	var copy: Dictionary = {
		"liquid": stack.get("liquid", ""),
		"amount": float(stack.get("amount", 0.0)),
	}
	return {"copy": copy}

# LiquidStack.equals(LiquidStack) (N2585, LiquidStack.java:33-35):
#     public boolean equals(LiquidStack other){
#         return other != null && other.liquid == liquid && other.amount == amount;
#     }
# A pure predicate: the liquid compared by identity
# in Java, by content name in the data frame
# (content is unique by name), and the amount by
# plain float `==`. The type guard comes first (the
# N2457 precedent): a null or non-Dictionary other
# is never equal, because `==` against a
# non-Dictionary is an invalid operation in
# GDScript. Fourth of the four N2585 bundled stack
# methods, after LiquidStack.copy (Java order) --
# N2585 closes the stack family. This function
# ports ONLY the typed overload.
# TRAP (plain ==, NOT Float.compare): Java `==` on
# float gives NaN != NaN and -0.0 == 0.0, and GD
# `==` on float has exactly those semantics -- the
# N2457 _float_compare helper (Float.compare
# semantics) is deliberately NOT used here. TRAP
# (typed overload only): equals(Object)
# (LiquidStack.java:67-71, with a `this == o`
# shortcut) is a DIFFERENT method -- it is NOT
# ported here, and the shortcut is not modeled.
static func source_liquid_stack_equals_state(stack: Dictionary, other: Variant) -> Dictionary:
	if not (other is Dictionary):
		return {"equals": false}
	var other_stack: Dictionary = other
	return {"equals": stack.get("liquid", "") == other_stack.get("liquid", "") and float(stack.get("amount", 0.0)) == float(other_stack.get("amount", 0.0))}

# LiquidStack.mult(LiquidStack[], float) (N2625, LiquidStack.java:37-43):
#     public static LiquidStack[] mult(LiquidStack[] stacks, float amount){
#         LiquidStack[] copy = new LiquidStack[stacks.length];
#         for(int i = 0; i < copy.length; i++){
#             copy[i] = new LiquidStack(stacks[i].liquid, stacks[i].amount * amount);
#         }
#         return copy;
#     }
# A NEW array of fresh stack Dictionaries, each
# amount scaled by the factor with a PLAIN float
# multiplication -- NO rounding (unlike the
# ItemStack.mult of N2624, which uses arc
# Mathf.round on int amounts). Second of the six
# N2625 bundled helpers, after LiquidStack.equals
# (Java order).
# TRAP (float, not int): Dictionary equality in
# Godot 4 is type-strict -- every amount is a real
# float, so the proof compares amounts with
# is_equal_approx, never ==. This function ports
# ONLY mult: it does not touch equals(Object)
# (LiquidStack.java:67-71, a different method).
static func source_liquid_stack_mult_state(stacks: Array, factor: float) -> Dictionary:
	var scaled: Array = []
	for stack in stacks:
		var stack_dict: Dictionary = stack
		scaled.append({
			"liquid": str(stack_dict.get("liquid", "")),
			"amount": float(stack_dict.get("amount", 0.0)) * factor,
		})
	return {"stacks": scaled}

# LiquidStack.with(Object...) (N2625, LiquidStack.java:45-51):
#     public static LiquidStack[] with(Object... items){
#         LiquidStack[] stacks = new LiquidStack[items.length / 2];
#         for(int i = 0; i < items.length; i += 2){
#             stacks[i / 2] = new LiquidStack((Liquid)items[i], ((Number)items[i + 1]).floatValue());
#         }
#         return stacks;
#     }
# The varargs arrive precomputed as a flat Array
# [name, amount, ...] and come out as an Array of
# fresh stack Dictionaries {"liquid": <name>,
# "amount": <float>} (the N2457/N2498 Dictionary
# model). Third of the six N2625 bundled helpers,
# after LiquidStack.mult (Java order).
# TRAP (flat pairs): the frame carries the pairs
# flattened -- an odd-length input has no last
# amount and is out of frame (Java would throw
# IndexOutOfBounds). TRAP (float, not int): every
# amount is a real float (Number.floatValue).
# This function ports ONLY with: list
# (LiquidStack.java:53-59) is its own GD function
# in the same slice.
static func source_liquid_stack_with_state(pairs: Array) -> Dictionary:
	var stacks: Array = []
	var index: int = 0
	while index + 1 < pairs.size():
		stacks.append({
			"liquid": str(pairs[index]),
			"amount": float(pairs[index + 1]),
		})
		index += 2
	return {"stacks": stacks}

# LiquidStack.list(Object...) (N2625, LiquidStack.java:53-59):
#     public static Seq<LiquidStack> list(Object... items){
#         Seq<LiquidStack> stacks = new Seq<>(items.length / 2);
#         for(int i = 0; i < items.length; i += 2){
#             stacks.add(new LiquidStack((Liquid)items[i], ((Number)items[i + 1]).floatValue()));
#         }
#         return stacks;
#     }
# The GD frame does not distinguish Seq from a plain
# array, so list has the same shape as with -- the
# varargs arrive precomputed as a flat Array [name,
# amount, ...] and come out as an Array of fresh
# stack Dictionaries {"liquid": <name>, "amount":
# <float>} (the N2457/N2498 Dictionary model) -- but
# it is a separate GD function because it is a
# different Java method. Fourth of the six N2625
# bundled helpers, after LiquidStack.with (Java
# order).
# TRAP (flat pairs): the frame carries the pairs
# flattened -- an odd-length input has no last
# amount and is out of frame (Java would throw
# IndexOutOfBounds). TRAP (float, not int): every
# amount is a real float (Number.floatValue).
# This function ports ONLY list.
static func source_liquid_stack_list_state(pairs: Array) -> Dictionary:
	var stacks: Array = []
	var index: int = 0
	while index + 1 < pairs.size():
		stacks.append({
			"liquid": str(pairs[index]),
			"amount": float(pairs[index + 1]),
		})
		index += 2
	return {"stacks": stacks}

# ItemStack.mult(ItemStack[], float) (N2624, ItemStack.java:39-45):
#     public static ItemStack[] mult(ItemStack[] stacks, float amount){
#         var copy = new ItemStack[stacks.length];
#         for(int i = 0; i < copy.length; i++){
#             copy[i] = new ItemStack(stacks[i].item, Mathf.round(stacks[i].amount * amount));
#         }
#         return copy;
#     }
# A NEW array of fresh stack Dictionaries, each
# amount scaled by the factor and rounded with arc
# Mathf.round -- in the data frame, GD roundi on the
# float product (the N2457/N2498 Dictionary model:
# item is the content name, amount is a real int).
# Second of the five N2624 bundled ItemStack
# helpers, after ItemStack.equals (Java order).
# TRAP (round, not floor): arc Mathf.round rounds
# half up, and GD roundi rounds half away from
# zero -- the two agree for the positive amounts
# the proof pins, and the frame carries ordinary
# positive amounts only (negative products are out
# of frame). TRAP (int, not float): Dictionary
# equality in Godot 4 is type-strict -- every
# amount is a real int. This function ports ONLY
# mult: it does not touch equals(Object)
# (ItemStack.java:77-79, a different method).
static func source_item_stack_mult_state(stacks: Array, factor: float) -> Dictionary:
	var scaled: Array = []
	for stack in stacks:
		var stack_dict: Dictionary = stack
		scaled.append({
			"item": str(stack_dict.get("item", "")),
			"amount": roundi(int(stack_dict.get("amount", 0)) * factor),
		})
	return {"stacks": scaled}

# ItemStack.with(Object...) (N2624, ItemStack.java:47-53):
#     public static ItemStack[] with(Object... items){
#         var stacks = new ItemStack[items.length / 2];
#         for(int i = 0; i < items.length; i += 2){
#             stacks[i / 2] = new ItemStack((Item)items[i], ((Number)items[i + 1]).intValue());
#         }
#         return stacks;
#     }
# The varargs arrive precomputed as a flat Array
# [name, amount, ...] and come out as an Array of
# fresh stack Dictionaries {"item": <name>,
# "amount": <int>} (the N2457/N2498 Dictionary
# model). Third of the five N2624 bundled ItemStack
# helpers, after ItemStack.mult (Java order).
# TRAP (flat pairs): the frame carries the pairs
# flattened -- an odd-length input has no last
# amount and is out of frame (Java would throw
# IndexOutOfBounds). TRAP (ctor guard not
# modeled): the ItemStack ctor null-guard
# (ItemStack.java:14, item null -> Items.copper)
# does NOT fire in the with frame -- the input
# carries valid item names, so the guard is never
# modeled here. This function ports ONLY with:
# list (ItemStack.java:55-61) is its own GD
# function in the same slice.
static func source_item_stack_with_state(pairs: Array) -> Dictionary:
	var stacks: Array = []
	var index: int = 0
	while index + 1 < pairs.size():
		stacks.append({
			"item": str(pairs[index]),
			"amount": int(pairs[index + 1]),
		})
		index += 2
	return {"stacks": stacks}

# ItemStack.list(Object...) (N2624, ItemStack.java:55-61):
#     public static Seq<ItemStack> list(Object... items){
#         Seq<ItemStack> stacks = new Seq<>(items.length / 2);
#         for(int i = 0; i < items.length; i += 2){
#             stacks.add(new ItemStack((Item)items[i], ((Number)items[i + 1]).intValue()));
#         }
#         return stacks;
#     }
# The GD frame does not distinguish Seq from a plain
# array, so list has the same shape as with -- the
# varargs arrive precomputed as a flat Array [name,
# amount, ...] and come out as an Array of fresh
# stack Dictionaries {"item": <name>, "amount":
# <int>} (the N2457/N2498 Dictionary model) -- but
# it is a separate GD function because it is a
# different Java method. Fourth of the five N2624
# bundled ItemStack helpers, after ItemStack.with
# (Java order).
# TRAP (flat pairs): the frame carries the pairs
# flattened -- an odd-length input has no last
# amount and is out of frame (Java would throw
# IndexOutOfBounds). TRAP (ctor guard not
# modeled): the ItemStack ctor null-guard
# (ItemStack.java:14, item null -> Items.copper)
# does NOT fire in the list frame -- the input
# carries valid item names, so the guard is never
# modeled here. This function ports ONLY list.
static func source_item_stack_list_state(pairs: Array) -> Dictionary:
	var stacks: Array = []
	var index: int = 0
	while index + 1 < pairs.size():
		stacks.append({
			"item": str(pairs[index]),
			"amount": int(pairs[index + 1]),
		})
		index += 2
	return {"stacks": stacks}

# ItemStack.copy(ItemStack[]) (N2624, ItemStack.java:63-69):
#     public static ItemStack[] copy(ItemStack[] stacks){
#         var out = new ItemStack[stacks.length];
#         for(int i = 0; i < out.length; i++){
#             out[i] = stacks[i].copy();
#         }
#         return out;
#     }
# A NEW array of fresh stack Dictionaries, each
# element copied through the N2585 no-arg copy
# (Dictionary duplicate) -- in the data frame, an
# Array of Dictionaries {"item": <name>, "amount":
# <int>} (the N2457/N2498 Dictionary model). The
# GD name carries the _array suffix because
# source_item_stack_copy_state is already taken by
# the no-arg copy() (N2585). Fifth of the five
# N2624 bundled ItemStack helpers, after
# ItemStack.list (Java order) -- N2624 closes the
# ItemStack helpers family.
# TRAP (delegate, not rebuild): each element goes
# through source_item_stack_copy_state, so the copy
# logic lives in exactly one place. TRAP (int, not
# float): Dictionary equality in Godot 4 is
# type-strict -- every amount is a real int. This
# function ports ONLY the array copy: the no-arg
# copy() (ItemStack.java:31-33) already lives in
# N2585.
static func source_item_stack_copy_array_state(stacks: Array) -> Dictionary:
	var copied: Array = []
	for stack in stacks:
		copied.append(source_item_stack_copy_state(stack).get("copy"))
	return {"stacks": copied}

# ItemStack.toString() (N2601, ItemStack.java:82-84):
#     public String toString(){
#         return item + ": " + amount;
#     }
# The item prints through Item.toString() =
# localizedName (Item.java:114-116, ported in
# N2584), so the frame carries the precomputed
# localized name plus the int amount -- never the
# live Item object. First of the three N2601
# bundled stack toString methods, in bundle order
# ItemStack -> LiquidStack -> PayloadStack, right
# after the N2585 stack family. The amount is a
# real int: Java Integer.toString and GD str(int)
# agree on plain decimal digits for every int.
static func source_item_stack_to_string_state(item_name: String, amount: int) -> Dictionary:
	return {"to_string": item_name + ": " + str(amount)}

# LiquidStack.toString() (N2601, LiquidStack.java:74-78):
#     public String toString(){
#         return "LiquidStack{" +
#         "liquid=" + liquid +
#         ", amount=" + amount +
#         '}';
#     }
# The liquid prints through Liquid.toString() =
# localizedName (Liquid.java:184-186, ported in
# N2584), so the frame carries the precomputed
# localized name plus the float amount. Second of
# the three N2601 bundled stack toString methods.
# TRAP (float rendering): Java Float.toString and
# GD str(float) diverge at extreme magnitudes
# (scientific notation), so the proof pins only
# ordinary values where both agree.
static func source_liquid_stack_to_string_state(liquid_name: String, amount: float) -> Dictionary:
	return {"to_string": "LiquidStack{liquid=" + liquid_name + ", amount=" + str(amount) + "}"}

# PayloadStack.with(Object...) (N2625, PayloadStack.java:23-29):
#     public static PayloadStack[] with(Object... items){
#         var stacks = new PayloadStack[items.length / 2];
#         for(int i = 0; i < items.length; i += 2){
#             stacks[i / 2] = new PayloadStack((UnlockableContent)items[i], ((Number)items[i + 1]).intValue());
#         }
#         return stacks;
#     }
# The varargs arrive precomputed as a flat Array
# [name, amount, ...] and come out as an Array of
# fresh stack Dictionaries {"item": <name>,
# "amount": <int>} (the N2457/N2498 Dictionary
# model: the item is an UnlockableContent name).
# Fifth of the six N2625 bundled helpers, before
# PayloadStack.toString (Java order).
# TRAP (flat pairs): the frame carries the pairs
# flattened -- an odd-length input has no last
# amount and is out of frame (Java would throw
# IndexOutOfBounds). TRAP (int, not float): the
# amount is a real int (Number.intValue truncates
# toward zero, like GD int()). This function ports
# ONLY with: list (PayloadStack.java:31-37) is its
# own GD function in the same slice.
static func source_payload_stack_with_state(pairs: Array) -> Dictionary:
	var stacks: Array = []
	var index: int = 0
	while index + 1 < pairs.size():
		stacks.append({
			"item": str(pairs[index]),
			"amount": int(pairs[index + 1]),
		})
		index += 2
	return {"stacks": stacks}

# PayloadStack.list(Object...) (N2625, PayloadStack.java:31-37):
#     public static Seq<PayloadStack> list(Object... items){
#         Seq<PayloadStack> stacks = new Seq<>(items.length / 2);
#         for(int i = 0; i < items.length; i += 2){
#             stacks.add(new PayloadStack((UnlockableContent)items[i], ((Number)items[i + 1]).intValue()));
#         }
#         return stacks;
#     }
# The GD frame does not distinguish Seq from a plain
# array, so list has the same shape as with -- the
# varargs arrive precomputed as a flat Array [name,
# amount, ...] and come out as an Array of fresh
# stack Dictionaries {"item": <name>, "amount":
# <int>} (the N2457/N2498 Dictionary model) -- but
# it is a separate GD function because it is a
# different Java method. Sixth of the six N2625
# bundled helpers, after PayloadStack.with (Java
# order) -- N2625 closes the LiquidStack +
# PayloadStack helpers family.
# TRAP (flat pairs): the frame carries the pairs
# flattened -- an odd-length input has no last
# amount and is out of frame (Java would throw
# IndexOutOfBounds). TRAP (int, not float): the
# amount is a real int (Number.intValue truncates
# toward zero, like GD int()). This function ports
# ONLY list.
static func source_payload_stack_list_state(pairs: Array) -> Dictionary:
	var stacks: Array = []
	var index: int = 0
	while index + 1 < pairs.size():
		stacks.append({
			"item": str(pairs[index]),
			"amount": int(pairs[index + 1]),
		})
		index += 2
	return {"stacks": stacks}

# PayloadStack.toString() (N2601, PayloadStack.java:50-55):
#     public String toString(){
#         return "BlockStack{" +
#         "item=" + item +
#         ", amount=" + amount +
#         '}';
#     }
# The class was renamed from BlockStack to
# PayloadStack but the toString keeps the legacy
# braced literal with the OLD class name -- it is
# preserved verbatim here, never corrected. The
# item is an UnlockableContent printed through
# MappableContent.toString() = name (twin-pending,
# NOT ported here), so the frame carries the
# precomputed content name plus the int amount.
# Third of the three N2601 bundled stack toString
# methods -- N2601 closes the stack toString
# family.
static func source_payload_stack_to_string_state(item_name: String, amount: int) -> Dictionary:
	return {"to_string": "BlockStack{item=" + item_name + ", amount=" + str(amount) + "}"}

# Content.compareTo(Content) (N2603, Content.java:69-71):
#     public int compareTo(Content c){
#         return Integer.compare(id, c.id);
#     }
# The sign of the id ordering, exactly -1, 0 or 1.
# GDScript has no Integer.compare, so the body
# spells the three cases with the lazy ternary.
# The id field is a Java short (Content.java:14)
# promoted to int by Integer.compare -- GD int is
# 64-bit and never wraps, so plain comparisons
# reproduce the Java result for every short pair.
# First of the four N2603 bundled compareTo
# methods and the callee of the other three, in
# bundle order Content -> ItemStack -> LiquidStack
# -> PayloadStack, right after the N2601 stack
# toString family.
static func source_content_compare_to_state(id: int, other_id: int) -> Dictionary:
	return {"compare_to": 1 if id > other_id else -1 if id < other_id else 0}

# ItemStack.compareTo(ItemStack) (N2603, ItemStack.java:72-74):
#     public int compareTo(ItemStack itemStack){
#         return item.compareTo(itemStack.item);
#     }
# Item does NOT override compareTo, so the call
# lands on Content.compareTo -- this function
# delegates into the GD Content.compareTo port
# above with the precomputed content ids of the
# two stack items (item field ItemStack.java:10)
# and returns its result unchanged. The ordering
# logic lives in exactly one place; the stack
# amount plays no role. Second of the four N2603
# bundled compareTo methods.
static func source_item_stack_compare_to_state(item_id: int, other_item_id: int) -> Dictionary:
	return {"compare_to": source_content_compare_to_state(item_id, other_item_id)["compare_to"]}

# ItemStack.equals(Object) (N2746, ItemStack.java:77-79):
# identity shortcut first, then instanceof ItemStack
# with amount and item identity. Frame: stack is the
# {item, amount} Dictionary of the typed-equals frame
# (N2585); other is a kind-tagged descriptor
# {kind: "item_stack", item, amount} -- any other
# kind, a missing kind, null or a non-Dictionary is
# NOT an ItemStack instance, exactly the Java
# instanceof leg (a PayloadStack descriptor carries
# the same item/amount fields and must not match).
# same_object is the precomputed this == o identity.
# The typed equals(ItemStack) overload (N2585) is a
# different method and is not called here: the Java
# Object overload inlines the field comparison.
static func source_item_stack_equals_object_state(stack: Dictionary, other: Variant, same_object: bool) -> Dictionary:
	if same_object:
		return {"equals": true}
	if not (other is Dictionary):
		return {"equals": false}
	var other_stack: Dictionary = other
	if other_stack.get("kind", "") != "item_stack":
		return {"equals": false}
	return {"equals": int(other_stack.get("amount", 0)) == int(stack.get("amount", 0)) and stack.get("item", "") == other_stack.get("item", "")}

# LiquidStack.compareTo(LiquidStack) (N2603, LiquidStack.java:62-64):
#     public int compareTo(LiquidStack liquidStack){
#         return liquid.compareTo(liquidStack.liquid);
#     }
# Liquid does NOT override compareTo, so the call
# lands on Content.compareTo -- this function
# delegates into the GD Content.compareTo port
# above with the precomputed content ids of the
# two stack liquids (liquid field LiquidStack.
# java:9) and returns its result unchanged. The
# stack amount is a float but plays no role in
# the comparison. Third of the four N2603 bundled
# compareTo methods.
static func source_liquid_stack_compare_to_state(liquid_id: int, other_liquid_id: int) -> Dictionary:
	return {"compare_to": source_content_compare_to_state(liquid_id, other_liquid_id)["compare_to"]}

# LiquidStack.equals(Object) (N2746,
# LiquidStack.java:67-71): identity shortcut, then
# the instanceof guard, then amount and liquid
# identity. Frame as ItemStack.equals(Object) above
# with kind "liquid_stack" and a float amount
# compared with plain == (NaN never equals, -0.0
# equals 0.0 -- the typed-equals N2585 semantics).
static func source_liquid_stack_equals_object_state(stack: Dictionary, other: Variant, same_object: bool) -> Dictionary:
	if same_object:
		return {"equals": true}
	if not (other is Dictionary):
		return {"equals": false}
	var other_stack: Dictionary = other
	if other_stack.get("kind", "") != "liquid_stack":
		return {"equals": false}
	return {"equals": float(stack.get("amount", 0.0)) == float(other_stack.get("amount", 0.0)) and stack.get("liquid", "") == other_stack.get("liquid", "")}

# PayloadStack.compareTo(PayloadStack) (N2603, PayloadStack.java:40-42):
#     public int compareTo(PayloadStack stack){
#         return item.compareTo(stack.item);
#     }
# The item is an UnlockableContent; neither
# UnlockableContent nor MappableContent overrides
# compareTo, so the call lands on
# Content.compareTo -- this function delegates
# into the GD Content.compareTo port above with
# the precomputed content ids of the two stack
# items (item field PayloadStack.java:8) and
# returns its result unchanged. Fourth of the
# four N2603 bundled compareTo methods -- N2603
# closes the compareTo family.
static func source_payload_stack_compare_to_state(item_id: int, other_item_id: int) -> Dictionary:
	return {"compare_to": source_content_compare_to_state(item_id, other_item_id)["compare_to"]}

# PayloadStack.equals(Object) (N2746,
# PayloadStack.java:45-47): identity shortcut, then
# instanceof PayloadStack with amount and item
# identity. Frame as ItemStack.equals(Object) above
# with kind "payload_stack"; item is the
# UnlockableContent name. PayloadStack has no typed
# equals overload in Java.
static func source_payload_stack_equals_object_state(stack: Dictionary, other: Variant, same_object: bool) -> Dictionary:
	if same_object:
		return {"equals": true}
	if not (other is Dictionary):
		return {"equals": false}
	var other_stack: Dictionary = other
	if other_stack.get("kind", "") != "payload_stack":
		return {"equals": false}
	return {"equals": int(other_stack.get("amount", 0)) == int(stack.get("amount", 0)) and stack.get("item", "") == other_stack.get("item", "")}

# PayloadSeq.isEmpty() (N2609, PayloadSeq.java:14-16):
#     public boolean isEmpty(){
#         return total == 0;
# A pure comparison on the precomputed total: true exactly when the
# sequence holds no payload amounts. First of the nine N2609
# bundled PayloadSeq/ItemSeq read methods, in Java order isEmpty (14)
# -> any (18).
# TRAP (bool, not int): the result is a real bool (TYPE_BOOL), and
# the empty branch is total == 0, never a null check.
static func source_payload_seq_is_empty_state(total: int) -> Dictionary:
	return {"is_empty": total == 0}

# PayloadSeq.any() (N2609, PayloadSeq.java:18-20):
#     public boolean any(){
#         return total > 0;
# A pure comparison on the precomputed total: the complement of
# isEmpty -- true exactly when the sequence holds any payload amount.
# Second of the nine N2609 bundled methods, in Java order any (18)
# -> get (66).
# TRAP (bool, not int): the result is a real bool (TYPE_BOOL), and
# any() is the complement of isEmpty() -- total > 0, never total != 0
# on a possibly-negative total (the total can only go negative through
# a short remove, which add() still records).
static func source_payload_seq_any_state(total: int) -> Dictionary:
	return {"any": total > 0}

# PayloadSeq.total() (N2884, PayloadSeq.java:22-24):
# twin-register via original owner N2207 (approved
# 2026-12-22); pure field read, total verbatim
# including negative after a short remove.
static func source_payload_seq_total_state(total: int) -> Dictionary:
	return {"total": total}

# PayloadSeq.add(UnlockableContent) (N2864,
# PayloadSeq.java:26-28): delegate add(block, 1); the add
# callee leg is modeled in descriptor form only (its own
# slice is later): null block is a no-op, a repeat content
# merges into its first entry, total grows by 1 with Java
# int wraparound.
static func source_payload_seq_add_block_state(entries: Array, total: int, block: Variant) -> Dictionary:
	var new_entries: Array = entries.duplicate(true)
	var new_total: int = total
	if block != null:
		var merged: bool = false
		for entry in new_entries:
			if entry.get("content") == block:
				entry["amount"] = wrapi(int(entry.get("amount", 0)) + 1, -2147483648, 2147483648)
				merged = true
				break
		if not merged:
			new_entries.append({"content": block, "amount": 1})
		new_total = wrapi(total + 1, -2147483648, 2147483648)
	return {"entries": new_entries, "total": new_total, "ops": [["add", block, 1]]}


# PayloadSeq.add(UnlockableContent,int) (N2871,
# PayloadSeq.java:30-34): twin-register via original
# owner N2131 (approved 2026-12-21); null block returns
# before the increment, a repeat content merges into
# its first entry, zero amount still creates an entry,
# amount/total wrap as Java int.
static func source_payload_seq_add_amount_state(entries: Array, total: int, block: Variant, amount: int) -> Dictionary:
	var new_entries: Array = entries.duplicate(true)
	if block == null:
		return {"entries": new_entries, "total": total, "ops": []}
	var merged: bool = false
	for entry in new_entries:
		if entry.get("content") == block:
			entry["amount"] = wrapi(int(entry.get("amount", 0)) + amount, -2147483648, 2147483648)
			merged = true
			break
	if not merged:
		new_entries.append({"content": block, "amount": amount})
	return {"entries": new_entries, "total": wrapi(total + amount, -2147483648, 2147483648), "ops": [["increment", block, amount]]}

# PayloadSeq.remove(UnlockableContent) (N2864,
# PayloadSeq.java:36-38): delegate add(block, -1); zero and
# negative entries stay in the map, total may go negative.
static func source_payload_seq_remove_block_state(entries: Array, total: int, block: Variant) -> Dictionary:
	var new_entries: Array = entries.duplicate(true)
	var new_total: int = total
	if block != null:
		var merged: bool = false
		for entry in new_entries:
			if entry.get("content") == block:
				entry["amount"] = wrapi(int(entry.get("amount", 0)) - 1, -2147483648, 2147483648)
				merged = true
				break
		if not merged:
			new_entries.append({"content": block, "amount": -1})
		new_total = wrapi(total - 1, -2147483648, 2147483648)
	return {"entries": new_entries, "total": new_total, "ops": [["add", block, -1]]}

# PayloadSeq.remove(UnlockableContent,int) (N2864,
# PayloadSeq.java:40-42): twin-register via original owner
# N2130 (approved 2026-12-21); delegate add(block, -amount)
# with Java int negation wraparound (amount -2147483648
# negates to itself).
static func source_payload_seq_remove_amount_state(entries: Array, total: int, block: Variant, amount: int) -> Dictionary:
	var delta: int = wrapi(-amount, -2147483648, 2147483648)
	var new_entries: Array = entries.duplicate(true)
	var new_total: int = total
	if block != null:
		var merged: bool = false
		for entry in new_entries:
			if entry.get("content") == block:
				entry["amount"] = wrapi(int(entry.get("amount", 0)) + delta, -2147483648, 2147483648)
				merged = true
				break
		if not merged:
			new_entries.append({"content": block, "amount": delta})
		new_total = wrapi(total + delta, -2147483648, 2147483648)
	return {"entries": new_entries, "total": new_total, "ops": [["add", block, delta]]}

# PayloadSeq.remove(Seq<PayloadStack>) (N2864,
# PayloadSeq.java:44-46): stacks.each in Seq order, each
# leg remove(b.item, b.amount); null stacks throws at
# stacks.each before any leg, null item legs are no-ops.
static func source_payload_seq_remove_seq_state(entries: Array, total: int, stacks: Variant) -> Dictionary:
	if stacks == null:
		return {"entries": entries.duplicate(true), "total": total, "ops": [], "error": "NullPointerException: Cannot invoke each because stacks is null"}
	var new_entries: Array = entries.duplicate(true)
	var new_total: int = total
	var ops: Array = []
	for stack in stacks:
		var item: Variant = stack.get("item") if stack is Dictionary else null
		var amount: int = int(stack.get("amount", 0)) if stack is Dictionary else 0
		ops.append(["remove", item, amount])
		if item == null:
			continue
		var merged: bool = false
		for entry in new_entries:
			if entry.get("content") == item:
				entry["amount"] = wrapi(int(entry.get("amount", 0)) - amount, -2147483648, 2147483648)
				merged = true
				break
		if not merged:
			new_entries.append({"content": item, "amount": wrapi(-amount, -2147483648, 2147483648)})
		new_total = wrapi(new_total - amount, -2147483648, 2147483648)
	return {"entries": new_entries, "total": new_total, "ops": ops, "error": ""}

# PayloadSeq.removeAll(Boolf) (N2724, PayloadSeq.java:49-59):
# iterator removal of every entry the predicate
# accepts, total dropping by each removed amount.
# The frame carries entries in iterator order, the
# total and the pred result per entry precomputed;
# GD removes directly, no twin delegation. TRAP
# (total can go negative): only removed amounts are
# subtracted, never recomputed from survivors.
static func source_payload_seq_remove_all_state(entries: Array, total: int, pred_results: Array) -> Dictionary:
	var kept: Array = []
	var removed: Array = []
	var new_total: int = total
	for i in range(entries.size()):
		if bool(pred_results[i]):
			removed.append(entries[i].get("content"))
			new_total = wrapi(new_total - int(entries[i].get("amount", 0)), -2147483648, 2147483648)
		else:
			kept.append(entries[i].duplicate())
	return {"entries": kept, "total": new_total, "removed": removed}

# PayloadSeq.clear() (N2864, PayloadSeq.java:61-64):
# twin-register via original owner N2130 (approved
# 2026-12-21); entries empty and total reset to exactly 0.
static func source_payload_seq_clear_state(entries: Array, total: int) -> Dictionary:
	return {"entries": [], "total": 0, "ops": [["clear"]]}

# PayloadSeq.get(UnlockableContent) (N2609, PayloadSeq.java:66-68):
#     public int get(UnlockableContent block){
#         return payloads.get(block);
# A pure Dictionary read: the amount held for the content, 0 when
# absent (ObjectIntMap.get returns 0 for a missing key). Third of the
# nine N2609 bundled methods, in Java order get (66) -> contains (74).
# The callee for the three contains methods below -- the get >= amount
# logic lives in exactly one place.
# TRAP (absent reads 0, not null): ObjectIntMap.get returns 0 for a
# missing key, so the absent branch is the int 0 -- the proof pins it.
static func source_payload_seq_get_state(payloads: Dictionary, block_name: String) -> Dictionary:
	return {"amount": payloads.get(block_name, 0)}

# PayloadSeq.contains(Seq) (N2627, PayloadSeq.java:70-72):
#     public boolean contains(Seq<PayloadStack> stacks){
#         return !stacks.contains(b -> get(b.item) < b.amount);
#     }
# A pure delegate into the get callee above: true iff no stack asks
# for more than is held. Third of the six N2627 bundled methods, in
# Java order get (66) -> contains (70) -> contains (74).
# TRAP (>=, not >): holding exactly the requested amount passes --
# the check fails only when get < amount.
# TRAP (stack Dictionary): each stack is a Dictionary (item name +
# amount, the N2585 model); a missing item reads as "" and a missing
# amount reads as 0.
static func source_payload_seq_contains_seq_state(payloads: Dictionary, stacks: Array) -> Dictionary:
	for stack in stacks:
		if source_payload_seq_get_state(payloads, str(stack.get("item", "")))["amount"] < int(stack.get("amount", 0)):
			return {"contains": false}
	return {"contains": true}

# PayloadSeq.contains(UnlockableContent, int) (N2609, PayloadSeq.java:74-76):
#     public boolean contains(UnlockableContent block, int amount){
#         return get(block) >= amount;
# A pure delegate into the get callee above: the stored amount -- 0
# when absent -- compared with >= against the threshold. Fourth of
# the nine N2609 bundled methods, in Java order contains (74) ->
# contains (78). Twin-register: the body literal is an exact_expr of
# N2129 (evidence only for ConsumePayloadDynamic.efficiency); N2129
# is the original owner.
# TRAP (>=, not >): holding exactly the requested amount passes, and
# the absent branch reads 0 through the get callee -- the proof pins
# the exact-amount boundary and the absent branch.
static func source_payload_seq_contains_state(payloads: Dictionary, block_name: String, amount: int) -> Dictionary:
	return {"contains": source_payload_seq_get_state(payloads, block_name)["amount"] >= amount}

# PayloadSeq.contains(UnlockableContent) (N2609, PayloadSeq.java:78-80):
#     public boolean contains(UnlockableContent block){
#         return get(block) >= 1;
# A pure delegate into the get callee above with the threshold fixed
# at 1: the one-argument contains is the A4.4 comparison with amount
# = 1. Fifth of the nine N2609 bundled methods, in Java order
# contains (78) -> contains (82).
# TRAP (>= 1, not >= 0): a present content with amount 0 is false --
# the threshold is 1, so presence means a positive amount.
static func source_payload_seq_contains_block_state(payloads: Dictionary, block_name: String) -> Dictionary:
	return {"contains": source_payload_seq_get_state(payloads, block_name)["amount"] >= 1}

# PayloadSeq.contains(PayloadStack) (N2609, PayloadSeq.java:82-84):
#     public boolean contains(PayloadStack stack){
#         return get(stack.item) >= stack.amount;
# A pure delegate into the get callee above with the stack item and
# amount unpacked from the stack Dictionary (the N2585 stack model:
# item name + amount int). Sixth of the nine N2609 bundled methods,
# in Java order contains (82) -> ItemSeq has (79).
# TRAP (stack Dictionary): the stack is a Dictionary (item name +
# amount, the N2585 model); a missing item reads as "" and a missing
# amount reads as 0.
static func source_payload_seq_contains_stack_state(payloads: Dictionary, stack: Dictionary) -> Dictionary:
	return {"contains": source_payload_seq_get_state(payloads, str(stack.get("item", "")))["amount"] >= int(stack.get("amount", 0))}

# PayloadSeq.write(Writes) (N2799, PayloadSeq.java:86-95):
# stream descriptor -- the negated entry count as a
# short (new format marker), then per entry in map
# iteration order the content type ordinal as a byte,
# the content id as a short and the amount as an int.
# The frame carries the entries precomputed in
# iteration order. First of the six N2799 bundled
# methods, after contains (Java 82) in Java order.
# TRAP (negated size): the count is written negated,
# so an empty sequence writes 0 and reads back as the
# old format. TRAP (narrowing): ordinal/id/amount
# narrow to byte/short/int with wraparound.
static func source_payload_seq_write_state(entries: Array) -> Dictionary:
	var ops: Array = [["s", wrapi(-entries.size(), -32768, 32768)]]
	for entry in entries:
		ops.append(["b", wrapi(int(entry.get("content_type_ordinal", 0)), -128, 128)])
		ops.append(["s", wrapi(int(entry.get("id", 0)), -32768, 32768)])
		ops.append(["i", wrapi(int(entry.get("value", 0)), -2147483648, 2147483648)])
	return {"ops": ops, "size": entries.size()}

# PayloadSeq.read(Reads) (N2799, PayloadSeq.java:97-113):
# stream descriptor -- total resets and the map clears
# first, then the short amount picks the format:
# non-negative is the old block-only format, negative
# the new typed format with -amount records. The frame
# carries the amount and the records precomputed; the
# sibling add leg is modeled as an add-op inside this
# descriptor only (the add family itself is not
# slotted here): a null content is skipped, a repeat
# content merges into its first entry, total grows by
# every added value. Second of the six N2799 bundled
# methods, after write (Java 86) in Java order.
# TRAP (zero is old): amount 0 takes the old branch
# and reads nothing. TRAP (min short): amount -32768
# expects 32768 new-format records. TRAP (short
# stream): fewer records than expected throws with
# the partial entries and total kept.
static func source_payload_seq_read_state(amount: int, records: Array) -> Dictionary:
	var ops: Array = [["s", wrapi(amount, -32768, 32768)]]
	var entries: Array = []
	var total: int = 0
	var expected: int = amount if amount >= 0 else -amount
	var format_name: String = "old" if amount >= 0 else "new"
	var count: int = mini(expected, records.size())
	for i in range(count):
		var record: Dictionary = records[i]
		if amount < 0:
			ops.append(["ub", wrapi(int(record.get("type_ordinal", 0)), 0, 256)])
		ops.append(["s", wrapi(int(record.get("id", 0)), -32768, 32768)])
		ops.append(["i", wrapi(int(record.get("value", 0)), -2147483648, 2147483648)])
		var content: Variant = record.get("content")
		if content == null:
			continue
		var value: int = int(record.get("value", 0))
		var merged: bool = false
		for entry in entries:
			if is_same(entry.get("content"), content):
				entry["amount"] = wrapi(int(entry.get("amount", 0)) + value, -2147483648, 2147483648)
				merged = true
				break
		if not merged:
			entries.append({"content": content, "amount": value})
		total = wrapi(total + value, -2147483648, 2147483648)
	return {"ops": ops, "entries": entries, "total": total, "format": format_name, "throws": records.size() < expected, "expected": expected}

# ItemSeq.checkNegative() (N2677, ItemSeq.java:24-28):
#     public void checkNegative(){
#         for(int i = 0; i < values.length; i++){
#             if(values[i] < 0) values[i] = 0;
# VOID in Java (mutates values in place); GD returns
# the new state in the Dictionary envelope. The frame
# carries the values Array and the total; GD
# duplicates the values and clamps every negative
# slot to 0. First of the six N2677 bundled
# remove/misc methods, in Java order checkNegative
# (24) -> copy (30).
# TRAP (total not adjusted): clamping a negative
# slot to 0 does NOT change total, so after clamping
# total can differ from the sum of values -- exactly
# as Java.
# TRAP (duplicate, not alias): mutating the
# returned values never touches the input Array.
static func source_item_seq_check_negative_state(values: Array, total: int) -> Dictionary:
	var new_values: Array = values.duplicate()
	for i in range(new_values.size()):
		if int(new_values[i]) < 0:
			new_values[i] = 0
	return {"values": new_values, "total": total}

# ItemSeq.copy() (N2623, ItemSeq.java:30-35):
#     public ItemSeq copy(){
#         ItemSeq out = new ItemSeq();
#         out.total = total;
#         System.arraycopy(values, 0, out.values, 0, values.length);
#         return out;
#     }
# A pure copy of the frame model: the values Array is duplicated and
# the total carried over -- the copy is independent of the source
# (mutation of one never touches the other, the N2585 precedent).
# First of the four N2623 bundled methods, in Java order
# copy (30) -> toSeq (50).
# TRAP (duplicate, not alias): Array.duplicate() copies the slots, so
# mutating the copy's values never touches the source -- the proof
# pins mutation independence.
static func source_item_seq_copy_state(values: Array, total: int) -> Dictionary:
	return {"copy": {"values": values.duplicate(), "total": total}}

# ItemSeq.each(ItemConsumer) (N2724, ItemSeq.java:37-43):
# walks slots in index order, visiting every nonzero
# amount with its item. The frame carries values and
# item names by id (the content lookup precomputed);
# GD returns the visited entries. TRAP (nonzero, not
# positive): negative amounts are visited too.
static func source_item_seq_each_state(values: Array, item_names: Array) -> Dictionary:
	var visited: Array = []
	for i in range(values.size()):
		if int(values[i]) != 0:
			visited.append({"item_id": i, "item": item_names[i], "amount": int(values[i])})
	return {"visited": visited}

# ItemSeq.clear() (N2685, ItemSeq.java:45-48):
#     public void clear(){
#         total = 0;
#         Arrays.fill(values, 0);
#     }
# VOID in Java (mutates values/total in place); GD
# returns the new state in the Dictionary envelope.
# The frame carries the values Array and the total;
# GD duplicates the values, fills every slot with 0
# and zeroes the total, keeping the Array length.
# Fourth of the six N2685 bundled methods, in Java
# order copy (30) -> clear (45) -> toSeq (50).
# TRAP (duplicate, not alias): mutating the
# returned values never touches the input Array.
static func source_item_seq_clear_state(values: Array, total: int) -> Dictionary:
	var new_values: Array = values.duplicate()
	new_values.fill(0)
	return {"values": new_values, "total": 0}

# ItemSeq.toSeq() (N2623, ItemSeq.java:50-56):
#     public Seq<ItemStack> toSeq(){
#         Seq<ItemStack> out = new Seq<>();
#         for(int i = 0; i < values.length; i++){
#             if(values[i] != 0) out.add(new ItemStack(Vars.content.item(i), values[i]));
#         }
#         return out;
#     }
# A pure filter of the frame model: only items with a nonzero amount
# become ItemStack Dictionaries (the N2585 stack model: item name +
# amount int), in id order -- the item name is the precomputed
# item_names[i] for Vars.content.item(i). Second of the four N2623
# bundled methods, in Java order toSeq (50) -> toArray (58).
# TRAP (zero skipped, not kept): an item with amount 0 produces no
# stack at all -- the proof pins the skipped slot and the order.
static func source_item_seq_to_seq_state(values: Array, item_names: Array) -> Dictionary:
	var seq: Array = []
	for i in range(values.size()):
		if values[i] != 0:
			seq.append({"item": item_names[i], "amount": values[i]})
	return {"seq": seq}

# ItemSeq.toArray() (N2623, ItemSeq.java:58-71):
#     public ItemStack[] toArray(){
#         int count = 0;
#         for(int value : values){
#             if(value != 0) count++;
#         }
#         ItemStack[] result = new ItemStack[count];
#         int index = 0;
#         for(int i = 0; i < values.length; i++){
#             if(values[i] != 0){
#                 result[index ++] = new ItemStack(Vars.content.item(i), values[i]);
#             }
#         }
#         return result;
#     }
# A pure filter of the frame model: the same shape as toSeq (the GD
# frame does not distinguish Seq from a plain array), under the
# "array" key -- a separate Java method, so a separate register
# script and GD function. Third of the four N2623 bundled methods,
# in Java order toArray (58) -> has (79).
# TRAP (same filter, different key): the result is identical to toSeq
# but keyed "array" -- the proof pins the key, not just the stacks.
static func source_item_seq_to_array_state(values: Array, item_names: Array) -> Dictionary:
	var array: Array = []
	for i in range(values.size()):
		if values[i] != 0:
			array.append({"item": item_names[i], "amount": values[i]})
	return {"array": array}

# ItemSeq.min(int) (N2677, ItemSeq.java:73-77):
#     public void min(int number){
#         for(Item item : Vars.content.items()){
#             set(item, Math.min(get(item), number));
# VOID in Java; GD returns the new state in the
# Dictionary envelope. The frame carries the values
# Array, the total, the item ids list (the
# Vars.content.items() iteration precomputed) and
# the cap number; each listed slot is threaded
# through the set callee below with
# mini(current, number), mirroring the Java loop.
# Second of the six N2677 bundled remove/misc
# methods, in Java order min (73) -> has (79).
# TRAP (negative cap sets negative): Math.min with
# a negative number sets slots negative -- nothing
# clamps at zero.
# TRAP (unlisted untouched): slots whose id is not
# in the frame list keep their amount.
static func source_item_seq_min_state(values: Array, total: int, item_ids: Array, number: int) -> Dictionary:
	var result: Dictionary = {"values": values.duplicate(), "total": total}
	for item_id in item_ids:
		var id: int = int(item_id)
		result = source_item_seq_set_state(result["values"], int(result["total"]), id, mini(int(result["values"][id]), number))
	return result

# ItemSeq.has(Item) (N2609, ItemSeq.java:79-81):
#     public boolean has(Item item){
#         return values[item.id] > 0;
# A pure Array read: the stored amount for the item id, compared with
# > 0. Seventh of the nine N2609 bundled methods, in Java order
# has (79) -> has (92).
# TRAP (index by item id): values is indexed by the precomputed item
# id -- the frame guarantees a valid id, as Java would throw on an
# out-of-range id too.
static func source_item_seq_has_state(values: Array, item_id: int) -> Dictionary:
	return {"has": values[item_id] > 0}

# ItemSeq.has(ItemSeq) (N2623, ItemSeq.java:83-90):
#     public boolean has(ItemSeq seq){
#         for(int i = 0; i < values.length; i++){
#             if(seq.values[i] > values[i]){
#                 return false;
#             }
#         }
#         return true;
#     }
# A pure Array comparison: every requested amount must be covered by
# the held amount -- one excess fails the whole check. Fourth of the
# four N2623 bundled methods, in Java order has (83) -> has (92).
# TRAP (>, not >=): holding exactly the requested amount passes --
# the proof pins the exact-amount boundary. TRAP (same length): the
# frame assumes both arrays are sized by the number of items, as
# Java sizes both by Vars.content.items() -- a shorter other_values
# would index out of range, exactly as Java would on a mismatched
# ItemSeq.
static func source_item_seq_has_seq_state(values: Array, other_values: Array) -> Dictionary:
	for i in range(values.size()):
		if other_values[i] > values[i]:
			return {"has": false}
	return {"has": true}

# ItemSeq.has(Item, int) (N2609, ItemSeq.java:92-94):
#     public boolean has(Item item, int amount){
#         return values[item.id] >= amount;
# A pure Array read with a threshold: the stored amount for the item
# id, compared with >=. Eighth of the nine N2609 bundled methods, in
# Java order has (92) -> get (96).
# TRAP (>=, not >): holding exactly the requested amount passes --
# the proof pins the exact-amount boundary.
static func source_item_seq_has_amount_state(values: Array, item_id: int, amount: int) -> Dictionary:
	return {"has": values[item_id] >= amount}

# ItemSeq.get(Item) (N2609, ItemSeq.java:96-98):
#     public int get(Item item){
#         return values[item.id];
# A pure Array read: the stored amount for the item id (0 when nothing
# is held -- the array is zero-filled). Ninth of the nine N2609
# bundled methods, in Java order get (96) -> the N2608 Planet family.
# TRAP (zero-filled): the values array is zero-filled, so an item
# with nothing held reads 0 -- never null, never an error.
static func source_item_seq_get_state(values: Array, item_id: int) -> Dictionary:
	return {"amount": values[item_id]}

# ItemSeq.set(Item, int) (N2677, ItemSeq.java:100-102):
#     public void set(Item item, int amount){
#         add(item, amount - values[item.id]);
# VOID in Java; GD returns the new state in the
# Dictionary envelope. The frame carries the values
# Array, the total, the item id and the amount; GD
# delegates to the N2676 add(Item, int) callee below
# with the delta amount - values[item_id],
# mirroring the Java delegation. Third of the six
# N2677 bundled remove/misc methods, in Java order
# set (100) -> add(ItemStack[]) (108).
# TRAP (exact assignment via delta): lowering a
# slot decreases the total by the same delta;
# setting the same amount is a no-op.
static func source_item_seq_set_state(values: Array, total: int, item_id: int, amount: int) -> Dictionary:
	return source_item_seq_add_item_amount_state(values, total, item_id, amount - int(values[item_id]))

# ItemSeq.add(ItemModule) (N2724, ItemSeq.java:104-106):
# delegates each visited module entry into add(Item,
# int). The frame carries the entries ItemModule.each
# would visit, precomputed in visited order; GD
# threads them through the ported callee below.
# TRAP (repeat accumulates): a repeated item id adds
# up; negative entries subtract, nothing clamps.
static func source_item_seq_add_module_state(values: Array, total: int, entries: Array) -> Dictionary:
	var result: Dictionary = {"values": values.duplicate(), "total": total}
	for entry in entries:
		result = source_item_seq_add_item_amount_state(result["values"], int(result["total"]), int(entry.get("item_id", 0)), int(entry.get("amount", 0)))
	return result

# ItemSeq.add(ItemStack[]) (N2676, ItemSeq.java:108-112):
#     public void add(ItemStack[] stacks){
#         for(var s : stacks){
#             add(s);
# VOID in Java (mutates values/total in place); GD
# returns the new state in the Dictionary envelope.
# The frame carries the values Array, the total and
# the stacks as an Array of stack Dictionaries
# (item_id + amount); each stack is threaded through
# the add(ItemStack) callee below, in array order,
# exactly as the Java for-each delegates. First of
# the five N2676 bundled add overloads, in Java
# order add(ItemStack[]) (108) -> add(ItemSeq) (114).
# TRAP (input never mutated): the callee duplicates
# the values, so the frame Array is left untouched
# even for an empty stacks Array.
static func source_item_seq_add_item_stack_array_state(values: Array, total: int, stacks: Array) -> Dictionary:
	var result: Dictionary = {"values": values.duplicate(), "total": total}
	for stack in stacks:
		result = source_item_seq_add_item_stack_state(result["values"], int(result["total"]), stack)
	return result

# ItemSeq.add(ItemSeq) (N2676, ItemSeq.java:114-116):
#     public void add(ItemSeq seq){
#         seq.each(this::add);
# VOID in Java; GD returns the new state in the
# Dictionary envelope. The frame carries the values
# Array, the total and the source stacks list --
# the nonzero entries seq.each would visit, as
# stack Dictionaries (item_id + amount); each entry
# is threaded through the add(Item, int) callee
# below. The live ItemSeq is never in the frame;
# the callback is internal iteration. Second of
# the five N2676 bundled add overloads, in Java
# order add(ItemSeq) (114) -> add(ItemStack) (118).
# TRAP (zero entries absent): each skips zero
# amounts, so the frame list holds nonzero entries
# only -- a zero entry passed anyway adds nothing.
static func source_item_seq_add_item_seq_state(values: Array, total: int, seq_stacks: Array) -> Dictionary:
	var result: Dictionary = {"values": values.duplicate(), "total": total}
	for stack in seq_stacks:
		result = source_item_seq_add_item_amount_state(result["values"], int(result["total"]), int(stack.get("item_id", 0)), int(stack.get("amount", 0)))
	return result

# ItemSeq.add(ItemStack) (N2676, ItemSeq.java:118-120):
#     public void add(ItemStack stack){
#         add(stack.item, stack.amount);
# VOID in Java; GD returns the new state in the
# Dictionary envelope. The frame carries the values
# Array, the total and the stack Dictionary
# (item_id + amount); GD unpacks the stack and
# delegates to the add(Item, int) callee below,
# mirroring the Java delegation. Third of the five
# N2676 bundled add overloads, in Java order
# add(ItemStack) (118) -> add(Item) (122).
# TRAP (missing keys read 0): a stack Dictionary
# without item_id or amount reads that field as 0.
static func source_item_seq_add_item_stack_state(values: Array, total: int, stack: Dictionary) -> Dictionary:
	return source_item_seq_add_item_amount_state(values, total, int(stack.get("item_id", 0)), int(stack.get("amount", 0)))

# ItemSeq.add(Item) (N2676, ItemSeq.java:122-124):
#     public void add(Item item){
#         add(item, 1);
# VOID in Java; GD returns the new state in the
# Dictionary envelope. The frame carries the values
# Array, the total and the item id; GD delegates
# to the add(Item, int) callee below with the
# amount fixed at 1, mirroring the Java delegation.
# Fourth of the five N2676 bundled add overloads,
# in Java order add(Item) (122) ->
# add(Item, int) (126).
# TRAP (exactly one): the amount is always 1,
# never a frame input.
static func source_item_seq_add_item_state(values: Array, total: int, item_id: int) -> Dictionary:
	return source_item_seq_add_item_amount_state(values, total, item_id, 1)

# ItemSeq.add(Item, int) (N2676, ItemSeq.java:126-129):
#     public void add(Item item, int amount){
#         values[item.id] += amount;
#         total += amount;
# VOID in Java; GD returns the new state in the
# Dictionary envelope. The leaf overload every
# other add delegates to: the values Array is
# duplicated, the amount added to the item slot
# and to the total. Fifth of the five N2676
# bundled add overloads, in Java order
# add(Item, int) (126) -> the Planet family.
# TRAP (negative amounts subtract): the remove
# overloads delegate here with negated amounts,
# so a negative amount lowers both the slot and
# the total -- nothing is clamped at zero.
# TRAP (duplicate, not alias): mutating the
# returned values never touches the input Array.
static func source_item_seq_add_item_amount_state(values: Array, total: int, item_id: int, amount: int) -> Dictionary:
	var new_values: Array = values.duplicate()
	new_values[item_id] = int(new_values[item_id]) + amount
	return {"values": new_values, "total": total + amount}

# ItemSeq.remove(ItemStack) (N2677, ItemSeq.java:131-133):
#     public void remove(ItemStack stack){
#         add(stack.item, -stack.amount);
# VOID in Java; GD returns the new state in the
# Dictionary envelope. The frame carries the values
# Array, the total and the stack Dictionary
# (item_id + amount); GD unpacks the stack and
# delegates to the N2676 add(Item, int) callee above
# with the negated amount, mirroring the Java
# delegation. Fourth of the six N2677 bundled
# remove/misc methods, in Java order
# remove(ItemStack) (131) -> remove(Item) (135).
# TRAP (missing keys read 0): a stack Dictionary
# without item_id or amount reads that field as 0.
# TRAP (goes negative): removing more than held
# lowers the slot below zero -- nothing clamps.
static func source_item_seq_remove_item_stack_state(values: Array, total: int, stack: Dictionary) -> Dictionary:
	return source_item_seq_add_item_amount_state(values, total, int(stack.get("item_id", 0)), -int(stack.get("amount", 0)))

# ItemSeq.remove(Item) (N2677, ItemSeq.java:135-137):
#     public void remove(Item item){
#         add(item, -1);
# VOID in Java; GD returns the new state in the
# Dictionary envelope. The frame carries the values
# Array, the total and the item id; GD delegates to
# the N2676 add(Item, int) callee above with the
# amount fixed at -1, mirroring the Java
# delegation. Fifth of the six N2677 bundled
# remove/misc methods, in Java order remove(Item)
# (135) -> remove(Item, int) (139).
# TRAP (exactly one, goes negative): a zero slot
# goes to -1 -- nothing clamps at zero.
static func source_item_seq_remove_item_state(values: Array, total: int, item_id: int) -> Dictionary:
	return source_item_seq_add_item_amount_state(values, total, item_id, -1)

# ItemSeq.remove(Item, int) (N2677, ItemSeq.java:139-141):
#     public void remove(Item item, int amount){
#         add(item, -amount);
# VOID in Java; GD returns the new state in the
# Dictionary envelope. The frame carries the values
# Array, the total, the item id and the amount; GD
# delegates to the N2676 add(Item, int) callee above
# with the negated amount, mirroring the Java
# delegation. Sixth of the six N2677 bundled
# remove/misc methods, in Java order
# remove(Item, int) (139) -> the Planet family.
# TRAP (negative amount adds): negating a negative
# amount raises both the slot and the total.
static func source_item_seq_remove_item_amount_state(values: Array, total: int, item_id: int, amount: int) -> Dictionary:
	return source_item_seq_add_item_amount_state(values, total, item_id, -amount)

# ItemSeq.write(Json) (N2817, ItemSeq.java:144-150):
# Json callee-result descriptor -- one write_value
# op per nonzero slot in item order; zero slots are
# skipped, negative amounts are written as-is.
static func source_item_seq_write_state(values: Array, item_names: Array) -> Dictionary:
	var ops: Array = []
	for i in item_names.size():
		if values[i] != 0:
			ops.append(["write_value", item_names[i], values[i]])
	return {"ops": ops}


# ItemSeq.read(Json,JsonValue) (N2817,
# ItemSeq.java:153-159): Json callee-result
# descriptor -- total resets to 0, then every slot
# is overwritten with getInt(name, 0): missing names
# read 0 (stale amounts never survive), unknown
# keys are ignored, negatives lower the total.
static func source_item_seq_read_state(item_names: Array, json_values: Dictionary) -> Dictionary:
	var values: Array = []
	var total: int = 0
	for item_name in item_names:
		var amount: int = int(json_values.get(item_name, 0))
		values.append(amount)
		total += amount
	return {"values": values, "total": total}


# ItemSeq.toString() (N2864, ItemSeq.java:162-164): frame
# F2 JsonIO-string (approved 2026-12-21) -- JsonIO.write
# leg evaluated before JsonIO.print, both callee results
# arrive as descriptors.
static func source_item_seq_to_string_state(write_text: String, pretty_text: String) -> Dictionary:
	return {"ops": [["write", "ItemSeq"], ["pretty_print", write_text]], "result": pretty_text}

# ItemSeq.iterator() (N2701, ItemSeq.java:167-169):
#     public Iterator<ItemStack> iterator(){
#         return toSeq().iterator();
#     }
# A delegate over the already-ported toSeq filter
# (N2623): GD calls it and returns the walked
# stacks plus their count. TRAP (zero skipped):
# amount 0 yields no stack; negatives are kept.
static func source_item_seq_iterator_state(values: Array, item_names: Array) -> Dictionary:
	var seq: Array = source_item_seq_to_seq_state(values, item_names).get("seq")
	return {"items": seq, "count": seq.size()}

# Planet.saveRules() (N2736, Planet.java:251-253):
# Frame: planet_name builds the key in GD;
# campaign_rules is an opaque descriptor passed by
# identity; the write is one put_json descriptor,
# GD never serializes it. Before getStartSector
# (287) in Java order.
static func source_planet_save_rules_state(planet_name: String, campaign_rules: Dictionary) -> Dictionary:
	return {"settings_ops": [{"op": "put_json", "key": planet_name + "-campaign-rules", "value": campaign_rules}]}

# Planet.loadRules() (N2775, Planet.java:255-257):
# settings getJson descriptor; GD builds the key
# name + "-campaign-rules" verbatim, loaded_rules
# is the getJson callee result (the () ->
# campaignRules supplier default precomputed
# frame-side) returned by identity. Planet.stats()
# F3 is not in this bundle. Between saveRules (251)
# and loadStats (263) in Java order.
static func source_planet_load_rules_state(planet_name: String, campaign_rules: Dictionary, loaded_rules: Dictionary) -> Dictionary:
	return {"campaign_rules": loaded_rules, "ops": [{"op": "get_json", "key": planet_name + "-campaign-rules"}]}

# Planet.stats() (N2864, Planet.java:259-261): frame F3
# dictionary (approved 2026-12-21) -- the parent
# campaignStats by identity when statParent is present,
# own campaignStats otherwise.
static func source_planet_stats_state(stat_parent: Variant, parent_stats: Dictionary, campaign_stats: Dictionary) -> Dictionary:
	if stat_parent != null:
		return {"stats": parent_stats, "from_parent": true}
	return {"stats": campaign_stats, "from_parent": false}

# Planet.loadStats() (N2775, Planet.java:263-268):
# only a null statParent loads own stats (key
# name + "-campaign-stats" built in GD, loaded
# callee result by identity); a present statParent
# keeps the current campaign_stats, no ops.
# Between loadRules (255) and saveStats (270).
static func source_planet_load_stats_state(planet_name: String, stat_parent: Variant, campaign_stats: Dictionary, loaded_stats: Dictionary) -> Dictionary:
	if stat_parent == null:
		return {"campaign_stats": loaded_stats, "ops": [{"op": "get_json", "key": planet_name + "-campaign-stats"}]}
	return {"campaign_stats": campaign_stats, "ops": []}

# Planet.saveStats() (N2746, Planet.java:270-276):
# a distinct statParent delegates the save to the
# parent; a null or self statParent writes this
# planet's campaignStats under name +
# "-campaign-stats". Frame: stat_parent is null or a
# descriptor {is_same} (is_same marks statParent ==
# this); the parent leg is one parent_save_stats
# descriptor op, the own leg one put_json descriptor
# with campaign_stats passed by identity, GD never
# serializes (the saveRules N2736 frame). After
# saveRules (251) in Java order.
static func source_planet_save_stats_state(planet_name: String, stat_parent: Variant, campaign_stats: Dictionary) -> Dictionary:
	if stat_parent is Dictionary and not bool(stat_parent.get("is_same", false)):
		return {"settings_ops": [{"op": "parent_save_stats"}]}
	return {"settings_ops": [{"op": "put_json", "key": planet_name + "-campaign-stats", "value": campaign_stats}]}

# Planet.clearStats() (N2746, Planet.java:278-285):
# a distinct statParent delegates the clear to the
# parent and this planet's campaignStats is kept by
# identity; a null or self statParent replaces
# campaignStats with a fresh empty descriptor and
# saves it through the sibling saveStats above (same
# slice), so the put_json value is the fresh
# descriptor itself.
static func source_planet_clear_stats_state(planet_name: String, stat_parent: Variant, campaign_stats: Dictionary) -> Dictionary:
	if stat_parent is Dictionary and not bool(stat_parent.get("is_same", false)):
		return {"settings_ops": [{"op": "parent_clear_stats"}], "campaign_stats": campaign_stats}
	var fresh_stats: Dictionary = {}
	var saved: Dictionary = source_planet_save_stats_state(planet_name, stat_parent, fresh_stats)
	return {"settings_ops": saved.get("settings_ops"), "campaign_stats": fresh_stats}

# Planet.getStartSector() (N2608, Planet.java:287-289):
#     public @Nullable Sector getStartSector(){
#         return sectors.size == 0 ? null : sectors.get(startSector);
#     }
# A pure branch on precomputed values: the start
# sector (sectors.get(startSector), field
# `startSector` an index, Planet.java:95) when the
# planet has sectors, else null. The frame carries
# the sector count (sectors Planet.java:53) as a
# real int and the precomputed start-sector id --
# a Sector is represented by its id int (the C8-25
# F19 design); the live sectors Seq is never
# carried into the frame. First of the eight N2608
# bundled Planet/Sector/UnitType methods, in Java
# order getStartSector (287) -> hasGrid (328).
# TRAP (null, not -1): the empty branch returns
# null (TYPE_NIL), never a sentinel id.
static func source_planet_get_start_sector_state(sectors_size: int, start_sector_id: Variant) -> Dictionary:
	return {"start_sector": start_sector_id if sectors_size > 0 else null}

# Planet.getLastSector() (N2627, Planet.java:312-317):
#     public @Nullable Sector getLastSector(){
#         if(sectors.isEmpty()){
#             return null;
#         }
#         return sectors.get(Math.min(Core.settings.getInt(name + "-last-sector", startSector), sectors.size - 1));
#     }
# The frame carries the sector count, the stored setting (present +
# value, defaulting to startSector) and the start sector; the GD
# function returns the INDEX of the last sector (the frame model of
# the Sector, as in getStartSector), or null when there are no
# sectors. Second of the six N2627 bundled methods, in Java order
# getStartSector (287) -> getLastSector (312) -> hasGrid (328).
# TRAP (null, not -1): the empty branch returns null (TYPE_NIL),
# never a sentinel index.
# TRAP (clamp): the stored value is clamped to sectors.size - 1 --
# a stored value past the end still returns the last sector.
static func source_planet_get_last_sector_state(sectors_size: int, stored_present: bool, stored_value: int, start_sector: int) -> Dictionary:
	if sectors_size == 0:
		return {"last_sector": null}
	return {"last_sector": mini(stored_value if stored_present else start_sector, sectors_size - 1)}

# Planet.setLastSector(Sector) (N2736, Planet.java:319-321):
# Frame: planet_name builds the key in GD; sector is
# an id descriptor or null. Java dereferences
# sector.id inside the put argument, so a null
# sector throws and nothing is written. After
# getLastSector (312), before hasGrid (328).
static func source_planet_set_last_sector_state(planet_name: String, sector: Variant) -> Dictionary:
	if sector == null:
		return {"settings_ops": [], "throws": true}
	return {"settings_ops": [{"op": "put", "key": planet_name + "-last-sector", "value": sector.get("id")}], "throws": false}

# Planet.hasGrid() (N2586, Planet.java:328-330):
#     public boolean hasGrid(){
#         return grid != null && generator != null && sectors.size > 0;
#     }
# A pure conjunction of three precomputed facts:
# the grid is present, the generator is present,
# and the sector count is positive. The frame
# carries the presence of the two @Nullable
# fields (grid Planet.java:49, generator
# Planet.java:51) as bools plus the sector count
# (sectors Planet.java:53) as a real int -- never
# the live grid, generator or sectors objects.
# First of the three N2586 bundled Planet methods,
# in Java order hasGrid -> isLandable -> visible.
# TRAP (all three facts precomputed): the frame
# must not pass the grid, the generator or the
# sectors Seq -- only their presence/count.
static func source_planet_has_grid_state(grid_present: bool, generator_present: bool, sectors_size: int) -> Dictionary:
	return {"has_grid": grid_present and generator_present and sectors_size > 0}

# Planet.isLandable() (N2586, Planet.java:333-335):
#     public boolean isLandable(){
#         return sectors.size > 0;
#     }
# A pure predicate on the precomputed sector
# count: the planet has sectors to land on
# exactly when the count is positive. The frame
# carries the count (sectors Planet.java:53) as a
# real int, never the live sectors Seq. Second of
# the three N2586 bundled Planet methods, after
# hasGrid (Java order).
# TRAP (int, not float): sectors.size is an int
# -- GD compares ints, no float is involved.
static func source_planet_is_landable_state(sectors_size: int) -> Dictionary:
	return {"is_landable": sectors_size > 0}

# Planet.updateTotalRadius() (N2675, Planet.java:337-343):
#     public void updateTotalRadius(){
#         totalRadius = radius;
#         for(Planet planet : children){
#             //max with highest outer bound planet
#             totalRadius = Math.max(totalRadius, planet.orbitRadius + planet.totalRadius);
#         }
#     }
# VOID in Java (mutates the totalRadius field,
# Planet.java:73); GD returns the recomputed
# value in the Dictionary envelope. The frame
# carries the radius (Planet.java:57) and the
# children (Planet.java:157) as an Array of
# step dicts (orbit_radius, total_radius) --
# never the live Planet objects. The total
# starts at the own radius and takes the max
# with each child outer bound (orbitRadius +
# totalRadius). After isLandable (Java 333)
# and before getLightNormal (Java 345).
# TRAP (own radius floor): with no children
# the total is exactly the own radius, never
# zero.
static func source_planet_update_total_radius_state(radius: float, children: Array) -> Dictionary:
	var total_radius: float = radius
	for child in children:
		var orbit_radius: float = child.get("orbit_radius", 0.0)
		var child_total_radius: float = child.get("total_radius", 0.0)
		total_radius = maxf(total_radius, orbit_radius + child_total_radius)
	return {"total_radius": total_radius}

# Planet.getLightNormal() (N2608, Planet.java:345-347):
#     public Vec3 getLightNormal(){
#         return Tmp.v31.set(solarSystem.position).sub(position).nor();
#     }
# Pure Vec3 math on two precomputed positions: the
# normalized direction from the planet position to
# its solar-system position (field `solarSystem`,
# Planet.java:155; field `position`,
# Planet.java:47). The frame carries both positions
# as Vector3s -- never the live Planet. Second of
# the eight N2608 bundled methods, in Java order
# isLandable (333) -> getLightNormal (345) ->
# visible (529). TRAP (fresh value, not alias):
# Java returns an alias of the static temp Tmp.v31;
# GD returns a fresh Vector3 value. TRAP (zero):
# nor() on a zero vector is zero on both sides, so
# coincident positions give Vector3.ZERO.
static func source_planet_get_light_normal_state(solar_system_position: Vector3, position: Vector3) -> Dictionary:
	return {"light_normal": (solar_system_position - position).normalized()}

# Planet.getOrbitAngle() (N2675, Planet.java:350-352):
#     public float getOrbitAngle(){
#         return (orbitOffset + universe.secondsf() / (orbitTime / 360f)) % 360f;
#     }
# The orbital angle in degrees from universe
# time: the random orbit offset (Planet.java:79)
# plus elapsed seconds over seconds-per-degree
# (orbitTime Planet.java:75), wrapped by the
# Java float remainder. The frame carries the
# offset, the precomputed universe.secondsf()
# value and the orbit time -- never the live
# Universe. GD fmod matches the Java float %
# (truncated, sign of the dividend), so a
# negative total stays negative instead of
# wrapping to 360. After getLightNormal
# (Java 345) and before addParentOffset
# (Java 366).
# TRAP (remainder, not modulo): Java % keeps
# the dividend sign -- GD must use fmod, not
# fposmod.
static func source_planet_get_orbit_angle_state(orbit_offset: float, seconds: float, orbit_time: float) -> Dictionary:
	return {"orbit_angle": fmod(orbit_offset + seconds / (orbit_time / 360.0), 360.0)}


# Planet.getRotation() (N2871, Planet.java:355-363):
# descriptor; tidal lock returns -getOrbitAngle() + 90
# with no remainder wrap and the random offset never
# evaluated, otherwise offset is the precomputed
# Mathf.randomSeed(id+1, 360) value and the Java float
# remainder (GD fmod) keeps the dividend sign.
static func source_planet_get_rotation_state(tidal_lock: bool, orbit_angle: float, offset: float, seconds: float, rotate_time: float) -> Dictionary:
	if tidal_lock:
		return {"rotation": -orbit_angle + 90.0, "orbit_angle_evaluated": true, "offset_evaluated": false}
	return {"rotation": fmod(offset + seconds / (rotate_time / 360.0), 360.0), "orbit_angle_evaluated": false, "offset_evaluated": true}

# Planet.addParentOffset(Vec3) (N2657, Planet.java:366-373):
#     public Vec3 addParentOffset(Vec3 in){
#         //planets with no parents are at the center, so they appear at 0,0
#         if(parent == null || Mathf.zero(orbitRadius)){
#             return in;
#         }
#
#         float angle = getOrbitAngle();
#         return in.add(Angles.trnsx(angle, orbitRadius), 0, Angles.trnsy(angle, orbitRadius));
#     }
# The live getOrbitAngle() call is precomputed
# as orbit_angle (that callee is blocked via
# the Net.client() twin N804 -- never ported
# here); GD only applies the arc Angles.trnsx /
# trnsy trig (degrees: cos/sin of the angle
# times the orbit radius) on x/z. Mathf.zero
# is |x| <= 1e-6 (arc Mathf.java:522-523,
# FLOAT_ROUNDING_ERROR) -- GD uses the explicit
# bound, NOT is_zero_approx (whose epsilon is
# 1e-5). After getLightNormal (Java 345) and
# before getWorldPosition (Java 377) in Java
# order.
static func source_planet_add_parent_offset_state(in_vec: Vector3, parent_present: bool, orbit_radius: float, orbit_angle: float) -> Dictionary:
	if not parent_present or absf(orbit_radius) <= 0.000001:
		return {"offset": in_vec}
	return {"offset": Vector3(in_vec.x + orbit_radius * cos(deg_to_rad(orbit_angle)), in_vec.y, in_vec.z + orbit_radius * sin(deg_to_rad(orbit_angle)))}

# Planet.getWorldPosition(Vec3) (N2657, Planet.java:377-382):
#     public Vec3 getWorldPosition(Vec3 in){
#         in.setZero();
#         for(Planet current = this; current != null; current = current.parent){
#             current.addParentOffset(in);
#         }
#         return in;
#     }
# The parent chain is precomputed as an Array
# of step dicts (parent_present, orbit_radius,
# orbit_angle), this planet first; GD zeroes
# the accumulator and applies the same
# addParentOffset trig per step (same slice).
# After addParentOffset (Java 366) and before
# getSector (Java 494) in Java order.
static func source_planet_get_world_position_state(chain: Array) -> Dictionary:
	var result := Vector3.ZERO
	for step in chain:
		var parent_present: bool = step.get("parent_present", false)
		var orbit_radius: float = step.get("orbit_radius", 0.0)
		if parent_present and absf(orbit_radius) > 0.000001:
			var orbit_angle: float = step.get("orbit_angle", 0.0)
			result = Vector3(result.x + orbit_radius * cos(deg_to_rad(orbit_angle)), result.y, result.z + orbit_radius * sin(deg_to_rad(orbit_angle)))
	return {"world_position": result}

# Planet.getTransform(Mat3D) (N2675, Planet.java:406-408):
#     public Mat3D getTransform(Mat3D mat){
#         return mat.setToTranslation(position).rotate(Vec3.Y, getRotation());
#     }
# The planet transform: a translation to the
# position (Planet.java:47) postmultiplied by
# the Y-axis self-rotation. getRotation() is
# NOT ported here (randomSeed frame) -- the
# frame passes the rotation in degrees
# precomputed. GD returns the arc Mat3D val
# array: 16 floats, column-major (Mat3D.java
# M00=0, M20=2, M02=8, M22=10, translation in
# the 4th column M03/M13/M23=12/13/14). The Y
# rotation has cos on M00/M22, sin on M02 and
# -sin on M20 (arc quaternion convention);
# the translation column is untouched by the
# postmultiplied rotation. After
# getWorldPosition (Java 377) and before
# getSector (Java 494).
# TRAP (column-major): val index order is
# column by column -- M02 (sin) sits at index
# 8, M20 (-sin) at index 2.
static func source_planet_get_transform_state(position: Vector3, rotation: float) -> Dictionary:
	var angle: float = deg_to_rad(rotation)
	var c: float = cos(angle)
	var s: float = sin(angle)
	return {"transform": [c, 0.0, -s, 0.0, 0.0, 1.0, 0.0, 0.0, s, 0.0, c, 0.0, position.x, position.y, position.z, 1.0]}

# Planet.reloadMesh() (N2775, Planet.java:411-418):
# headless returns before anything (mesh kept, no
# ops); otherwise the old mesh is disposed only
# when present, then the meshLoader.get() callee
# result replaces it by identity. After
# getTransform (406) in Java order.
static func source_planet_reload_mesh_state(headless: bool, mesh: Variant, new_mesh: Variant) -> Dictionary:
	if headless:
		return {"mesh": mesh, "ops": []}
	var ops: Array = []
	if mesh != null:
		ops.append(["dispose_mesh"])
	return {"mesh": new_mesh, "ops": ops}

# Planet.reloadMeshAsync() (N2800, Planet.java:420-433):
# headless returns before submitting; otherwise the
# executor computes the loader result and the posted
# runnable disposes the old mesh only when present,
# then assigns by identity. After reloadMesh (411)
# and before load (436) in Java order.
static func source_planet_reload_mesh_async_state(headless: bool, mesh: Variant, new_mesh: Variant) -> Dictionary:
	if headless:
		return {"mesh": mesh, "ops": []}
	var ops: Array = [["submit_async"], ["mesh_loader_get"], ["post_to_app"]]
	if mesh != null:
		ops.append(["dispose_mesh"])
	ops.append(["assign_mesh"])
	return {"mesh": new_mesh, "ops": ops}

# Planet.load() (N2775, Planet.java:436-444):
# super_load descriptor always first; headless
# keeps all three meshes; otherwise mesh/cloudMesh
# loader results by identity and gridMesh only
# when grid is present, ops in Java order. The
# generic decl line is owned by N2774 and not
# re-quoted in the register. After reloadMesh
# (411) in Java order.
static func source_planet_load_state(headless: bool, grid_present: bool, mesh: Variant, cloud_mesh: Variant, grid_mesh: Variant, loaded_mesh: Variant, loaded_cloud_mesh: Variant, loaded_grid_mesh: Variant) -> Dictionary:
	var ops: Array = [["super_load"]]
	if headless:
		return {"mesh": mesh, "cloud_mesh": cloud_mesh, "grid_mesh": grid_mesh, "ops": ops}
	ops.append(["mesh_loader_get"])
	ops.append(["cloud_mesh_loader_get"])
	var next_grid_mesh: Variant = grid_mesh
	if grid_present:
		next_grid_mesh = loaded_grid_mesh
		ops.append(["grid_mesh_loader_get"])
	return {"mesh": loaded_mesh, "cloud_mesh": loaded_cloud_mesh, "grid_mesh": next_grid_mesh, "ops": ops}

# Planet.init() (N2800, Planet.java:447-475): rules
# and stats legs first; the tech tree find runs only
# when unset and may still yield null; database tab
# and planet registration need tree plus
# autoAssignPlanet; every sector loads info, and
# with a generator every sector generates before
# updateBaseCoverage; clipRadius only rises. After
# load (436) in Java order.
static func source_planet_init_state(tech_tree: Variant, found_tech_tree: Variant, auto_assign_planet: bool, sectors: Array, generator_present: bool, clip_radius: float, radius: float, atmosphere_rad_out: float) -> Dictionary:
	var ops: Array = [["apply_default_rules"], ["load_rules"], ["load_stats"]]
	var tree: Variant = tech_tree
	if tree == null:
		ops.append(["find_tech_tree_root"])
		tree = found_tech_tree
	if tree != null and auto_assign_planet:
		ops.append(["add_database_tab"])
		ops.append(["add_planet"])
	for sector in sectors:
		ops.append(["load_info", sector])
	if generator_present:
		for sector in sectors:
			ops.append(["generate_sector", sector])
		ops.append(["update_base_coverage"])
	return {"ops": ops, "tech_tree": tree, "clip_radius": maxf(clip_radius, radius + atmosphere_rad_out + 0.5)}

# Planet.getData() (N2800, Planet.java:477-491): the
# file lookup runs only when loadPlanetData and no
# cached data; a missing file leaves data null; the
# JsonIO callee result is assigned and in-bounds
# attack sectors are marked, duplicates kept. After
# init (447) and before getSector (494) in Java
# order.
static func source_planet_get_data_state(load_planet_data: bool, data: Variant, planet_name: String, file_exists: bool, parsed_data: Variant, sectors_size: int) -> Dictionary:
	var ops: Array = []
	var file_path: Variant = null
	var enemy_base_sectors: Array = []
	var result_data: Variant = data
	if load_planet_data and data == null:
		file_path = "planets/" + planet_name + ".json"
		ops.append(["tree_get", file_path])
		if file_exists:
			ops.append(["read_string", file_path])
			ops.append(["json_read"])
			result_data = parsed_data
			for i in parsed_data.get("attack_sectors", []):
				if i >= 0 and i < sectors_size:
					enemy_base_sectors.append(i)
					ops.append(["mark_enemy_base", i])
	return {"data": result_data, "ops": ops, "file_path": file_path, "enemy_base_sectors": enemy_base_sectors}

# Planet.getSector(Ptile) (N2613, Planet.java:494-495):
#     public Sector getSector(Ptile tile){
#         return sectors.get(tile.id);
#     }
# A pure Seq index read: the frame carries
# the sectors Seq contents as sector id ints
# (the C8-25 F19 design) and tile.id as the
# index. This ports ONLY the Ptile overload
# -- getSector(Ray) is a different method.
# Between getLightNormal (345) and visible
# (529) in Java order.
static func source_planet_get_sector_state(sectors: Array, tile_id: int) -> Dictionary:
	return {"sector": sectors[tile_id]}

# Planet.intersect(Ray, float) (N2657, Planet.java:512-515):
#     public @Nullable Vec3 intersect(Ray ray, float radius){
#         boolean found = Intersector3D.intersectRaySphere(ray, position, radius, intersectResult);
#         if(!found) return null;
#         return intersectResult;
#     }
# GD replicates arc
# Intersector3D.intersectRaySphere
# (extensions/g3d, arc/math/geom/
# Intersector3D.java:123-136) exactly: len is
# the projection of (center - origin) on the
# (normalized) ray direction; len < 0 means
# the sphere is behind the ray; dst2 is the
# squared distance from the center to the
# closest point on the ray; dst2 > r2 misses;
# otherwise the hit is origin + direction *
# (len - sqrt(r2 - dst2)). Nullable return
# lives in the Dictionary envelope (the N2653
# validator rule). After getSector (Java 504)
# and before visible (Java 529) in Java order.
static func source_planet_intersect_state(ray_origin: Vector3, ray_direction: Vector3, sphere_center: Vector3, radius: float) -> Dictionary:
	var to_center: Vector3 = sphere_center - ray_origin
	var len: float = ray_direction.dot(to_center)
	if len < 0.0:
		return {"hit": null}
	var closest: Vector3 = ray_origin + ray_direction * len
	var dst2: float = sphere_center.distance_squared_to(closest)
	var r2: float = radius * radius
	if dst2 > r2:
		return {"hit": null}
	return {"hit": ray_origin + ray_direction * (len - sqrt(r2 - dst2))}

# Planet.visible() (N2586, Planet.java:529-531):
#     public boolean visible(){
#         return visible;
#     }
# A pure accessor returning the field value
# directly (field `visible = true`,
# Planet.java:103): the frame carries the
# precomputed bool, and the GD function is the
# identity on it. Third of the three N2586
# bundled Planet methods, after isLandable (Java
# order). TRAP (shared name): the Java field
# `visible` and the method `visible()` share a
# name -- the GD side has only the function
# source_planet_visible_state and the result key
# "visible"; the field itself is never read here
# beyond the precomputed input.
static func source_planet_visible_state(visible: bool) -> Dictionary:
	return {"visible": visible}

# Planet.draw(PlanetParams, Mat3D, Mat3D) (N2921,
# Planet.java:533-535): delegate descriptor; the
# render call is forwarded verbatim in argument
# order. TRAP (no guard): the mesh field is
# nullable (Planet.java:41) yet draw never checks
# it, so a null mesh throws at the render call
# and nothing is forwarded -- asymmetric with
# the cloud draw at Java 555, which guards its
# cloud mesh. Null params/projection/transform
# are forwarded untouched. After visible (529)
# in Java order, before fill (586).
static func source_planet_draw_state(mesh: Variant, params: Variant, projection: Variant, transform: Variant, render_throws: bool) -> Dictionary:
	if mesh == null:
		return {"ops": [], "render_called": false, "thrown_error": "NullPointerException", "thrown_stage": "mesh_render"}
	var ops: Array = [["mesh_render", params, projection, transform]]
	if render_throws:
		return {"ops": ops, "render_called": true, "thrown_error": "RenderThrow", "thrown_stage": "mesh_render"}
	return {"ops": ops, "render_called": true, "thrown_error": null, "thrown_stage": null}

# Planet.drawAtmosphere(Mesh, Camera3D) (N2951,
# Planet.java:537-553): ops-descriptor GL state
# frame, pure-draw precedent N2923/N2924. Depth
# writes off and additive blending go on first,
# then the shared atmosphere shader takes the cam
# and this planet, binds, applies, and the mesh
# renders with the triangles primitive (arc value
# 4). Normal blending and depth writes restore
# last with no try-finally: a throw at the shader
# assignment, bind, apply or render leaves depth
# mask false and blending additive. A null shader
# explodes at the camera assignment after the GL
# change; a null cam is assigned untouched and
# only explodes inside apply; a null mesh
# explodes at render. After draw (533) and
# before drawClouds (555) in Java order.
static func source_planet_draw_atmosphere_state(atmosphere: Variant, cam: Variant, planet: Variant, shader_present: bool, prior_shader_camera: Variant, prior_shader_planet: Variant, prior_depth_mask: bool, prior_blending: String, bind_throws: bool, apply_throws: bool, render_throws: bool) -> Dictionary:
	var ops: Array = [["depth_mask", false], ["blending", "additive"]]
	var shader_camera: Variant = prior_shader_camera
	var shader_planet: Variant = prior_shader_planet
	if not shader_present:
		return {"ops": ops, "depth_mask": false, "blending": "additive", "shader_camera": shader_camera, "shader_planet": shader_planet, "render_called": false, "thrown_error": "NullPointerException", "thrown_stage": "shader_camera_assign"}
	shader_camera = cam
	ops.append(["shader_camera", cam])
	shader_planet = planet
	ops.append(["shader_planet", planet])
	ops.append(["shader_bind"])
	if bind_throws:
		return {"ops": ops, "depth_mask": false, "blending": "additive", "shader_camera": shader_camera, "shader_planet": shader_planet, "render_called": false, "thrown_error": "BindThrow", "thrown_stage": "shader_bind"}
	ops.append(["shader_apply"])
	if cam == null:
		return {"ops": ops, "depth_mask": false, "blending": "additive", "shader_camera": shader_camera, "shader_planet": shader_planet, "render_called": false, "thrown_error": "NullPointerException", "thrown_stage": "shader_apply"}
	if apply_throws:
		return {"ops": ops, "depth_mask": false, "blending": "additive", "shader_camera": shader_camera, "shader_planet": shader_planet, "render_called": false, "thrown_error": "ApplyThrow", "thrown_stage": "shader_apply"}
	if atmosphere == null:
		return {"ops": ops, "depth_mask": false, "blending": "additive", "shader_camera": shader_camera, "shader_planet": shader_planet, "render_called": false, "thrown_error": "NullPointerException", "thrown_stage": "atmosphere_render"}
	ops.append(["atmosphere_render", "atmosphere_shader", 4])
	if render_throws:
		return {"ops": ops, "depth_mask": false, "blending": "additive", "shader_camera": shader_camera, "shader_planet": shader_planet, "render_called": true, "thrown_error": "RenderThrow", "thrown_stage": "atmosphere_render"}
	ops.append(["blending", "normal"])
	ops.append(["depth_mask", true])
	return {"ops": ops, "depth_mask": true, "blending": "normal", "shader_camera": shader_camera, "shader_planet": shader_planet, "render_called": true, "thrown_error": null, "thrown_stage": null}

# Planet.drawClouds(PlanetParams, Mat3D, Mat3D)
# (N2924, Planet.java:555-559): presentation
# descriptor; the cloud mesh render is an op
# forwarded verbatim in argument order. TRAP
# (guard): unlike the unguarded mesh draw at
# Java 533, a null cloud mesh is an absolute
# no-op here, even with null params, projection
# and transform. After draw (533) and before
# fill (586) in Java order.
static func source_planet_draw_clouds_state(cloud_mesh: Variant, params: Variant, projection: Variant, transform: Variant, render_throws: bool) -> Dictionary:
	if cloud_mesh == null:
		return {"ops": [], "render_called": false, "thrown_error": null, "thrown_stage": null}
	var ops: Array = [["cloud_mesh_render", params, projection, transform]]
	if render_throws:
		return {"ops": ops, "render_called": true, "thrown_error": "RenderThrow", "thrown_stage": "cloud_mesh_render"}
	return {"ops": ops, "render_called": true, "thrown_error": null, "thrown_stage": null}

# Planet.drawBorders(VertexBatch3D, Sector, Color,
# float) (N2954, Planet.java:562-583):
# ops-descriptor pure-draw frame, precedent
# N2923/N2924. Tmp.c1 takes the base color with
# alpha (base.a + 0.3 + absin(globalTime, 5, 0.3))
# * alpha, never clamped; r1 is radius, r2 is
# outlineRad * radius + 0.001. Each corner wraps
# to the next and emits two tri2 ops through
# Tmp.v31/v32/v33 in fixed vertex order. A null
# base explodes at the color set before anything
# else and leaves the prior Tmp color; a null
# sector or tile explodes after the color and
# radii; a null corner leaves the tmp vectors
# partially written; a null batch explodes at
# the first tri2 with the tmp vectors computed.
# After drawClouds (555), before fill (586).
static func source_planet_draw_borders_state(batch_null: bool, sector_null: bool, tile_null: bool, corners_null: bool, corners: Array, base_null: bool, base: Color, alpha: float, global_time: float, radius: float, outline_rad: float, prior_color: Color, prior_tmp31: Vector3, prior_tmp32: Vector3, prior_tmp33: Vector3, throw_at: String, throw_call: int) -> Dictionary:
	var ops: Array = []
	var tmp31: Vector3 = prior_tmp31
	var tmp32: Vector3 = prior_tmp32
	var tmp33: Vector3 = prior_tmp33
	if base_null:
		return {"ops": ops, "color": prior_color, "r1": null, "r2": null, "tmp31": tmp31, "tmp32": tmp32, "tmp33": tmp33, "thrown_error": "NullPointerException", "thrown_stage": "color_set"}
	var absin_value: float = PackedFloat32Array([(SourceMathState.source_arc_mathf_sin_scaled(global_time, 10.0, 0.3) + 0.3) / 2.0])[0]
	var color_alpha: float = PackedFloat32Array([PackedFloat32Array([PackedFloat32Array([base.a])[0] + 0.3 + absin_value])[0] * alpha])[0]
	var color: Color = Color(base.r, base.g, base.b, color_alpha)
	var r1: float = PackedFloat32Array([radius])[0]
	var r2: float = PackedFloat32Array([PackedFloat32Array([outline_rad * radius])[0] + 0.001])[0]
	if sector_null or tile_null:
		return {"ops": ops, "color": color, "r1": r1, "r2": r2, "tmp31": tmp31, "tmp32": tmp32, "tmp33": tmp33, "thrown_error": "NullPointerException", "thrown_stage": "sector_tile"}
	if corners_null:
		return {"ops": ops, "color": color, "r1": r1, "r2": r2, "tmp31": tmp31, "tmp32": tmp32, "tmp33": tmp33, "thrown_error": "NullPointerException", "thrown_stage": "corners_length"}
	var call_index: int = 0
	for i in range(corners.size()):
		var corner: Variant = corners[i]
		var next_corner: Variant = corners[(i + 1) % corners.size()]
		if corner == null:
			return {"ops": ops, "color": color, "r1": r1, "r2": r2, "tmp31": tmp31, "tmp32": tmp32, "tmp33": tmp33, "thrown_error": "NullPointerException", "thrown_stage": "corner_v"}
		tmp31 = _planet_set_length(corner, r2)
		if next_corner == null:
			return {"ops": ops, "color": color, "r1": r1, "r2": r2, "tmp31": tmp31, "tmp32": tmp32, "tmp33": tmp33, "thrown_error": "NullPointerException", "thrown_stage": "next_v"}
		tmp32 = _planet_set_length(next_corner, r2)
		tmp33 = _planet_set_length(corner, r1)
		if batch_null:
			return {"ops": ops, "color": color, "r1": r1, "r2": r2, "tmp31": tmp31, "tmp32": tmp32, "tmp33": tmp33, "thrown_error": "NullPointerException", "thrown_stage": "batch_tri2"}
		ops.append(["tri2", tmp31, tmp32, tmp33, color])
		if throw_at == "tri2" and throw_call == call_index:
			return {"ops": ops, "color": color, "r1": r1, "r2": r2, "tmp31": tmp31, "tmp32": tmp32, "tmp33": tmp33, "thrown_error": "Tri2Throw", "thrown_stage": "tri2"}
		call_index += 1
		tmp31 = _planet_set_length(next_corner, r2)
		tmp32 = _planet_set_length(next_corner, r1)
		tmp33 = _planet_set_length(corner, r1)
		ops.append(["tri2", tmp31, tmp32, tmp33, color])
		if throw_at == "tri2" and throw_call == call_index:
			return {"ops": ops, "color": color, "r1": r1, "r2": r2, "tmp31": tmp31, "tmp32": tmp32, "tmp33": tmp33, "thrown_error": "Tri2Throw", "thrown_stage": "tri2"}
		call_index += 1
	return {"ops": ops, "color": color, "r1": r1, "r2": r2, "tmp31": tmp31, "tmp32": tmp32, "tmp33": tmp33, "thrown_error": null, "thrown_stage": null}

# Planet.fill/renderSectors/setPlane (N2827, Planet.java:586-712):
# entity-descriptor frame; batch/shader/projector side
# effects are descriptor ops in exact Java order, no live
# planet/batch object is ported. After visible (529) in
# Java order (lookAt 692 sits after setPlane in Java but
# was ported earlier in this home).
static func _planet_set_length(vec: Vector3, length: float) -> Vector3:
	var old_len2: float = vec.length_squared()
	var len2: float = length * length
	if old_len2 == 0.0 or old_len2 == len2:
		return vec
	return vec * sqrt(len2 / old_len2)


static func _planet_rotate_y(vec: Vector3, degrees: float) -> Vector3:
	var angle: float = deg_to_rad(degrees)
	var c: float = cos(angle)
	var s: float = sin(angle)
	return Vector3(c * vec.x + s * vec.z, vec.y, -s * vec.x + c * vec.z)


static func source_planet_fill_state(outline_rad: float, radius: float, offset: float, corners: Array, tile_v: Vector3, color: Color) -> Dictionary:
	var rr: float = PackedFloat32Array([outline_rad * radius + offset])[0]
	var ops: Array = []
	for i in range(corners.size()):
		var corner: Vector3 = corners[i]
		var next_corner: Vector3 = corners[(i + 1) % corners.size()]
		ops.append(["tri", _planet_set_length(corner, rr), _planet_set_length(next_corner, rr), _planet_set_length(tile_v, rr), color])
	return {"rr": rr, "ops": ops, "tri_count": ops.size()}


# Planet.drawSelection(VertexBatch3D, Sector,
# Color, float, float) (N2954, Planet.java:
# 595-615): ops-descriptor pure-draw frame,
# precedent N2923/N2924. arad is (outlineRad +
# length) * radius. Each corner pair and the
# tile vector are scaled IN PLACE by arad, the
# inner points land at setLength(dst - stroke)
# from the tile, one quad op runs, then tile,
# next and curr restore by scl(1 / arad) in
# that order. A quad throw or null batch leaves
# every vector scaled; arad 0 scales to zero
# then restores through infinity into NaN; a
# stroke past the distance gives a negative
# setLength that keeps direction at its
# absolute length. After fill (586), before
# renderSectors (618) in Java order.
static func source_planet_draw_selection_state(batch_null: bool, sector_null: bool, tile_null: bool, corners_null: bool, corners: Array, tile_v: Variant, color: Variant, stroke: float, length: float, outline_rad: float, radius: float, prior_tmp31: Vector3, prior_tmp32: Vector3, throw_at: String, throw_call: int) -> Dictionary:
	var ops: Array = []
	var work: Array = corners.duplicate()
	var tile_after: Variant = tile_v
	var tmp31: Vector3 = prior_tmp31
	var tmp32: Vector3 = prior_tmp32
	var arad: float = PackedFloat32Array([PackedFloat32Array([outline_rad + length])[0] * radius])[0]
	if sector_null or tile_null:
		return {"ops": ops, "arad": arad, "corners_after": work, "tile_v_after": tile_after, "tmp31": tmp31, "tmp32": tmp32, "thrown_error": "NullPointerException", "thrown_stage": "sector_tile"}
	if corners_null:
		return {"ops": ops, "arad": arad, "corners_after": work, "tile_v_after": tile_after, "tmp31": tmp31, "tmp32": tmp32, "thrown_error": "NullPointerException", "thrown_stage": "corners_length"}
	var call_index: int = 0
	for i in range(work.size()):
		var next_index: int = (i + 1) % work.size()
		if work[next_index] == null:
			return {"ops": ops, "arad": arad, "corners_after": work, "tile_v_after": tile_after, "tmp31": tmp31, "tmp32": tmp32, "thrown_error": "NullPointerException", "thrown_stage": "next_scl"}
		work[next_index] = Vector3(work[next_index].x * arad, work[next_index].y * arad, work[next_index].z * arad)
		if work[i] == null:
			return {"ops": ops, "arad": arad, "corners_after": work, "tile_v_after": tile_after, "tmp31": tmp31, "tmp32": tmp32, "thrown_error": "NullPointerException", "thrown_stage": "curr_scl"}
		work[i] = Vector3(work[i].x * arad, work[i].y * arad, work[i].z * arad)
		if tile_after == null:
			return {"ops": ops, "arad": arad, "corners_after": work, "tile_v_after": tile_after, "tmp31": tmp31, "tmp32": tmp32, "thrown_error": "NullPointerException", "thrown_stage": "tile_scl"}
		tile_after = Vector3(tile_after.x * arad, tile_after.y * arad, tile_after.z * arad)
		var curr_v: Vector3 = work[i]
		var next_v: Vector3 = work[next_index]
		var tile_vec: Vector3 = tile_after
		tmp31 = _planet_set_length(curr_v - tile_vec, PackedFloat32Array([curr_v.distance_to(tile_vec) - stroke])[0]) + tile_vec
		tmp32 = _planet_set_length(next_v - tile_vec, PackedFloat32Array([next_v.distance_to(tile_vec) - stroke])[0]) + tile_vec
		if batch_null:
			return {"ops": ops, "arad": arad, "corners_after": work, "tile_v_after": tile_after, "tmp31": tmp31, "tmp32": tmp32, "thrown_error": "NullPointerException", "thrown_stage": "batch_quad"}
		ops.append(["quad", curr_v, next_v, tmp32, tmp31, color])
		if throw_at == "quad" and throw_call == call_index:
			return {"ops": ops, "arad": arad, "corners_after": work, "tile_v_after": tile_after, "tmp31": tmp31, "tmp32": tmp32, "thrown_error": "QuadThrow", "thrown_stage": "quad"}
		call_index += 1
		var inv: float = PackedFloat32Array([1.0 / arad])[0]
		tile_after = Vector3(tile_after.x * inv, tile_after.y * inv, tile_after.z * inv)
		work[next_index] = Vector3(work[next_index].x * inv, work[next_index].y * inv, work[next_index].z * inv)
		work[i] = Vector3(work[i].x * inv, work[i].y * inv, work[i].z * inv)
	return {"ops": ops, "arad": arad, "corners_after": work, "tile_v_after": tile_after, "tmp31": tmp31, "tmp32": tmp32, "thrown_error": null, "thrown_stage": null}

static func source_planet_render_sectors_state(renderer_present: bool, outline_rad: float, radius: float, tile: Variant, position: Vector3, rotation: float, mouse: Vector3, cam_combined: Array, transform_val: Array) -> Dictionary:
	var ops: Array = [["proj_mul_transform"]]
	if renderer_present:
		ops.append(["renderer_render_sectors"])
	var scaled_outline_rad: float = PackedFloat32Array([outline_rad * radius])[0]
	var mouse_target: Vector3 = Vector3.ZERO if tile == null else _planet_rotate_y((tile as Vector3) - position, rotation)
	var new_mouse: Vector3 = mouse.lerp(mouse_target, 0.2)
	ops.append(["mouse_lerp", mouse_target, 0.2])
	ops.append(["shader_bind"])
	ops.append(["set_uniform_matrix4", "u_proj", cam_combined])
	ops.append(["set_uniform_matrix4", "u_trans", transform_val])
	ops.append(["shader_apply"])
	ops.append(["mesh_render_lines"])
	return {"ops": ops, "scaled_outline_rad": scaled_outline_rad, "mouse": new_mouse, "mouse_target": mouse_target, "get_transform_calls": 2}


static func source_planet_set_plane_state(tile_v: Vector3, outline_rad: float, radius: float, position: Vector3, rotation: float, plane_projected: Vector3) -> Dictionary:
	var neg_rotation: float = -rotation
	var length: float = 0.01
	var origin: Vector3 = _planet_rotate_y(_planet_set_length(tile_v, (outline_rad + length) * radius), neg_rotation) + position
	var face: Vector3 = _planet_rotate_y(plane_projected - tile_v * radius, neg_rotation).normalized()
	var right: Vector3 = _planet_rotate_y(((_planet_rotate_y(face, rotation) + tile_v).rotated(tile_v.normalized(), deg_to_rad(90.0))) - tile_v, neg_rotation).normalized()
	return {"origin": origin, "face": face, "right": right, "ops": [["set_plane", origin, face, right]], "rotation": neg_rotation}

# Planet.drawArc/drawArcLine (N2958, Planet.java:
# 641-690): ops-descriptor pure-draw frame,
# precedent N2923/N2924. Shared preamble: dot
# is 1 - (nor(a) dot nor(b) + 1) / 2, avg is
# Tmp.v31 = (b + a) * 0.5 rescaled to radius *
# (1 + length) + dot * 1.35, and the shared
# points seq is cleared then filled b, avg, a
# at scaledOutlineRad (avg aliases points[1])
# for the quadratic Bezier Tmp.bz3. Each of
# pointCount + 1 samples lerps Tmp.c1 from-to
# at (f + globalTime / timeScale) % 1 with the
# arc Color.lerp clamp, then color/vertex ops
# in Java order and a final flush, no
# try-finally. drawArcLine adds the tmpNormal
# cross product, two stroke-offset vertices
# per sample with the color set twice, and
# Gl.disable(cullFace) after the loop around
# the flush, so a flush throw leaves cullFace
# disabled. After renderSectors (618), before
# lookAt (692) in Java order.
static func _planet_f32(value: float) -> float:
	return PackedFloat32Array([value])[0]


static func _planet_nor(vec: Vector3) -> Vector3:
	var len2: float = _planet_f32(_planet_f32(_planet_f32(vec.x * vec.x) + _planet_f32(vec.y * vec.y)) + _planet_f32(vec.z * vec.z))
	if len2 == 0.0 or len2 == 1.0:
		return vec
	var scale: float = _planet_f32(1.0 / sqrt(len2))
	return Vector3(vec.x * scale, vec.y * scale, vec.z * scale)


static func _planet_bezier_quadratic(p0: Vector3, p1: Vector3, p2: Vector3, t: float) -> Vector3:
	var dt: float = _planet_f32(1.0 - t)
	var w0: float = _planet_f32(dt * dt)
	var w1: float = _planet_f32(_planet_f32(2.0 * dt) * t)
	var w2: float = _planet_f32(t * t)
	return Vector3(p0.x * w0 + p1.x * w1 + p2.x * w2, p0.y * w0 + p1.y * w1 + p2.y * w2, p0.z * w0 + p1.z * w1 + p2.z * w2)


static func _planet_color_lerp_clamp(from_color: Color, to_color: Color, t: float) -> Color:
	var r: float = _planet_f32(from_color.r + _planet_f32(t * _planet_f32(to_color.r - from_color.r)))
	var g: float = _planet_f32(from_color.g + _planet_f32(t * _planet_f32(to_color.g - from_color.g)))
	var b: float = _planet_f32(from_color.b + _planet_f32(t * _planet_f32(to_color.b - from_color.b)))
	var a: float = _planet_f32(from_color.a + _planet_f32(t * _planet_f32(to_color.a - from_color.a)))
	if r < 0.0:
		r = 0.0
	elif r > 1.0:
		r = 1.0
	if g < 0.0:
		g = 0.0
	elif g > 1.0:
		g = 1.0
	if b < 0.0:
		b = 0.0
	elif b > 1.0:
		b = 1.0
	if a < 0.0:
		a = 0.0
	elif a > 1.0:
		a = 1.0
	return Color(r, g, b, a)


static func _planet_arc_preamble(a_null: bool, a: Vector3, b_null: bool, b: Vector3, length: float, radius: float, outline_rad: float, prior_tmp31: Vector3, prior_tmp32: Vector3, prior_tmp33: Vector3, prior_tmp34: Vector3, prior_points: Array) -> Dictionary:
	var scaled: float = _planet_f32(outline_rad * radius)
	if a_null:
		return {"thrown_stage": "a_set", "scaled_outline_rad": scaled, "dot": null, "avg": null, "points": prior_points, "tmp31": prior_tmp31, "tmp32": prior_tmp32, "tmp33": prior_tmp33, "tmp34": prior_tmp34}
	var tmp32: Vector3 = _planet_nor(a)
	if b_null:
		return {"thrown_stage": "b_set", "scaled_outline_rad": scaled, "dot": null, "avg": null, "points": prior_points, "tmp31": prior_tmp31, "tmp32": tmp32, "tmp33": prior_tmp33, "tmp34": prior_tmp34}
	var nor_b: Vector3 = _planet_nor(b)
	var dot_raw: float = _planet_f32(_planet_f32(_planet_f32(tmp32.x * nor_b.x) + _planet_f32(tmp32.y * nor_b.y)) + _planet_f32(tmp32.z * nor_b.z))
	var dot: float = _planet_f32(1.0 - _planet_f32(_planet_f32(dot_raw + 1.0) / 2.0))
	var avg: Vector3 = Vector3(_planet_f32(b.x + a.x) * 0.5, _planet_f32(b.y + a.y) * 0.5, _planet_f32(b.z + a.z) * 0.5)
	avg = _planet_set_length(avg, _planet_f32(_planet_f32(radius * _planet_f32(1.0 + length)) + _planet_f32(dot * 1.35)))
	var tmp33: Vector3 = _planet_set_length(b, scaled)
	var tmp34: Vector3 = _planet_set_length(a, scaled)
	var points: Array = [tmp33, avg, tmp34]
	return {"thrown_stage": null, "scaled_outline_rad": scaled, "dot": dot, "avg": avg, "points": points, "tmp31": avg, "tmp32": tmp32, "tmp33": tmp33, "tmp34": tmp34}


static func source_planet_draw_arc_state(batch_null: bool, a_null: bool, a: Vector3, b_null: bool, b: Vector3, from_null: bool, from_color: Color, to_null: bool, to_color: Color, length: float, time_scale: float, point_count: int, global_time: float, radius: float, outline_rad: float, prior_color: Color, prior_tmp31: Vector3, prior_tmp32: Vector3, prior_tmp33: Vector3, prior_tmp34: Vector3, prior_points: Array, throw_at: String, throw_call: int) -> Dictionary:
	var ops: Array = []
	var pre: Dictionary = _planet_arc_preamble(a_null, a, b_null, b, length, radius, outline_rad, prior_tmp31, prior_tmp32, prior_tmp33, prior_tmp34, prior_points)
	var color: Color = prior_color
	var tmp32: Vector3 = pre["tmp32"]
	if pre["thrown_stage"] != null:
		return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": pre["points"], "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "NullPointerException", "thrown_stage": pre["thrown_stage"]}
	var points: Array = pre["points"]
	var call_index: int = 0
	for i in range(point_count + 1):
		var f: float = _planet_f32(float(i) / float(point_count))
		if from_null:
			return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "NullPointerException", "thrown_stage": "color_set"}
		color = from_color
		if to_null:
			return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "NullPointerException", "thrown_stage": "color_lerp"}
		var t: float = fmod(_planet_f32(f + _planet_f32(global_time / time_scale)), 1.0)
		color = _planet_color_lerp_clamp(from_color, to_color, _planet_f32(t))
		if batch_null:
			return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "NullPointerException", "thrown_stage": "batch_color"}
		ops.append(["color", color])
		if throw_at == "color" and throw_call == call_index:
			return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "ColorThrow", "thrown_stage": "color"}
		tmp32 = _planet_bezier_quadratic(points[0], points[1], points[2], f)
		ops.append(["vertex", tmp32])
		if throw_at == "vertex" and throw_call == call_index:
			return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "VertexThrow", "thrown_stage": "vertex"}
		call_index += 1
	if batch_null:
		return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "NullPointerException", "thrown_stage": "batch_flush"}
	ops.append(["flush", 3])
	if throw_at == "flush":
		return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "FlushThrow", "thrown_stage": "flush"}
	return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": null, "thrown_stage": null}


static func source_planet_draw_arc_line_state(batch_null: bool, a_null: bool, a: Vector3, b_null: bool, b: Vector3, from_null: bool, from_color: Color, to_null: bool, to_color: Color, length: float, time_scale: float, point_count: int, global_time: float, radius: float, outline_rad: float, prior_color: Color, prior_tmp31: Vector3, prior_tmp32: Vector3, prior_tmp33: Vector3, prior_tmp34: Vector3, prior_points: Array, throw_at: String, throw_call: int, stroke: float, prior_normal: Vector3, prior_cull_face_enabled: bool) -> Dictionary:
	var ops: Array = []
	var pre: Dictionary = _planet_arc_preamble(a_null, a, b_null, b, length, radius, outline_rad, prior_tmp31, prior_tmp32, prior_tmp33, prior_tmp34, prior_points)
	var color: Color = prior_color
	var tmp32: Vector3 = pre["tmp32"]
	var normal: Vector3 = prior_normal
	var cull_face_enabled: bool = prior_cull_face_enabled
	if pre["thrown_stage"] != null:
		return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": pre["points"], "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "NullPointerException", "thrown_stage": pre["thrown_stage"], "normal": normal, "cull_face_enabled": cull_face_enabled}
	var points: Array = pre["points"]
	var point1: Vector3 = points[0]
	var point2: Vector3 = points[1]
	var point3: Vector3 = points[2]
	var diff: Vector3 = Vector3(_planet_f32(point1.x - point2.x), _planet_f32(point1.y - point2.y), _planet_f32(point1.z - point2.z))
	var cx: float = _planet_f32(point2.x - point3.x)
	var cy: float = _planet_f32(point2.y - point3.y)
	var cz: float = _planet_f32(point2.z - point3.z)
	normal = _planet_nor(Vector3(_planet_f32(_planet_f32(diff.y * cz) - _planet_f32(diff.z * cy)), _planet_f32(_planet_f32(diff.z * cx) - _planet_f32(diff.x * cz)), _planet_f32(_planet_f32(diff.x * cy) - _planet_f32(diff.y * cx))))
	var call_index: int = 0
	for i in range(point_count + 1):
		var f: float = _planet_f32(float(i) / float(point_count))
		if from_null:
			return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "NullPointerException", "thrown_stage": "color_set", "normal": normal, "cull_face_enabled": cull_face_enabled}
		color = from_color
		if to_null:
			return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "NullPointerException", "thrown_stage": "color_lerp", "normal": normal, "cull_face_enabled": cull_face_enabled}
		var t: float = fmod(_planet_f32(f + _planet_f32(global_time / time_scale)), 1.0)
		color = _planet_color_lerp_clamp(from_color, to_color, _planet_f32(t))
		if batch_null:
			return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "NullPointerException", "thrown_stage": "batch_color", "normal": normal, "cull_face_enabled": cull_face_enabled}
		ops.append(["color", color])
		if throw_at == "color" and throw_call == call_index:
			return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "ColorThrow", "thrown_stage": "color", "normal": normal, "cull_face_enabled": cull_face_enabled}
		call_index += 1
		var base_vertex: Vector3 = _planet_bezier_quadratic(points[0], points[1], points[2], f)
		tmp32 = Vector3(base_vertex.x + normal.x * stroke, base_vertex.y + normal.y * stroke, base_vertex.z + normal.z * stroke)
		ops.append(["vertex", tmp32])
		if throw_at == "vertex" and throw_call == call_index:
			return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "VertexThrow", "thrown_stage": "vertex", "normal": normal, "cull_face_enabled": cull_face_enabled}
		call_index += 1
		ops.append(["color", color])
		if throw_at == "color" and throw_call == call_index:
			return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "ColorThrow", "thrown_stage": "color", "normal": normal, "cull_face_enabled": cull_face_enabled}
		call_index += 1
		base_vertex = _planet_bezier_quadratic(points[0], points[1], points[2], f)
		tmp32 = Vector3(base_vertex.x + normal.x * -stroke, base_vertex.y + normal.y * -stroke, base_vertex.z + normal.z * -stroke)
		ops.append(["vertex", tmp32])
		if throw_at == "vertex" and throw_call == call_index:
			return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "VertexThrow", "thrown_stage": "vertex", "normal": normal, "cull_face_enabled": cull_face_enabled}
		call_index += 1
	ops.append(["gl_disable", 2884])
	if throw_at == "gl_disable":
		return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "GlDisableThrow", "thrown_stage": "gl_disable", "normal": normal, "cull_face_enabled": cull_face_enabled}
	cull_face_enabled = false
	if batch_null:
		return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "NullPointerException", "thrown_stage": "batch_flush", "normal": normal, "cull_face_enabled": cull_face_enabled}
	ops.append(["flush", 5])
	if throw_at == "flush":
		return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "FlushThrow", "thrown_stage": "flush", "normal": normal, "cull_face_enabled": cull_face_enabled}
	ops.append(["gl_enable", 2884])
	if throw_at == "gl_enable":
		return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": "GlEnableThrow", "thrown_stage": "gl_enable", "normal": normal, "cull_face_enabled": cull_face_enabled}
	cull_face_enabled = true
	return {"ops": ops, "scaled_outline_rad": pre["scaled_outline_rad"], "dot": pre["dot"], "avg": pre["avg"], "points": points, "tmp31": pre["tmp31"], "tmp32": tmp32, "tmp33": pre["tmp33"], "tmp34": pre["tmp34"], "color": color, "thrown_error": null, "thrown_stage": null, "normal": normal, "cull_face_enabled": cull_face_enabled}


# Planet.lookAt(Sector, Vec3) (N2675, Planet.java:692-694):
#     public Vec3 lookAt(Sector sector, Vec3 out){
#         return out.set(sector.tile.v).rotate(Vec3.Y, -getRotation());
#     }
# The sector tile direction un-rotated by the
# planet self-rotation: the tile vector
# (Sector.tile, Sector.java:29) rotated around
# Y by the NEGATED rotation. getRotation() is
# NOT ported here (randomSeed frame) -- the
# frame carries the tile vector and the
# rotation in degrees precomputed, never the
# live Sector. GD applies the arc Vec3.rotate
# Y formula directly (Mat3D M02=sin, M20=-sin
# at angle -rotation): x' = cos*x + sin*z,
# z' = -sin*x + cos*z, y untouched. After
# visible (Java 529), last Planet method in
# this home.
# TRAP (negated angle): lookAt rotates by
# -getRotation(), opposite sign to
# getTransform.
static func source_planet_look_at_state(tile_v: Vector3, rotation: float) -> Dictionary:
	var angle: float = deg_to_rad(-rotation)
	var c: float = cos(angle)
	var s: float = sin(angle)
	return {"look_at": Vector3(c * tile_v.x + s * tile_v.z, tile_v.y, -s * tile_v.x + c * tile_v.z)}

# Planet.project(Sector, Camera3D, Vec3) (N2921,
# Planet.java:696-698): descriptor frame; the
# chained mutate runs for real in GD -- set from
# the sector tile direction, setLength to
# outlineRad * radius (float32, arc setLength2
# keeps a zero vector at zero), rotate around Y
# by the NEGATED rotation, add position -- then
# the camera project callee result is returned
# verbatim, never assumed identical to out.
# TRAP (explosion order): sector null throws at
# the tile read with out untouched, out null
# throws at the set call after the tile direction
# was read, cam null throws only after out was
# fully mutated. After lookAt (692) in Java
# order.
static func source_planet_project_state(sector_null: bool, tile_null: bool, tile_v: Vector3, out_null: bool, out_before: Vector3, outline_rad: float, radius: float, rotation: float, position: Vector3, cam_null: bool, cam_project_result: Variant, cam_project_throws: bool) -> Dictionary:
	if sector_null:
		return {"out_after": out_before, "scaled_length": null, "result": null, "thrown_error": "NullPointerException", "thrown_stage": "sector_tile"}
	if tile_null:
		return {"out_after": out_before, "scaled_length": null, "result": null, "thrown_error": "NullPointerException", "thrown_stage": "sector_tile_v"}
	if out_null:
		return {"out_after": null, "scaled_length": null, "result": null, "thrown_error": "NullPointerException", "thrown_stage": "out_set"}
	var scaled_length: float = PackedFloat32Array([outline_rad * radius])[0]
	var mutated: Vector3 = _planet_rotate_y(_planet_set_length(tile_v, scaled_length), -rotation) + position
	if cam_null:
		return {"out_after": mutated, "scaled_length": scaled_length, "result": null, "thrown_error": "NullPointerException", "thrown_stage": "cam_project"}
	if cam_project_throws:
		return {"out_after": mutated, "scaled_length": scaled_length, "result": null, "thrown_error": "CamProjectThrow", "thrown_stage": "cam_project"}
	return {"out_after": mutated, "scaled_length": scaled_length, "result": cam_project_result, "thrown_error": null, "thrown_stage": null}

# Planet.applyRules(Rules) (N2701, Planet.java:291-293):
#     public void applyRules(Rules rules){
#         applyRules(rules, false);
#     }
# A one-line delegation: GD returns the forwarded
# Rules and ruleSetter descriptors with custom_game
# false; the two-arg callee body is not ported here.
# TRAP: customGame is hard-coded false.
static func source_planet_apply_rules_state(rules: Variant, rule_setter: Variant) -> Dictionary:
	return {"rules": rules, "custom_game": false, "rule_setter": rule_setter}

const source_game_state_for_planet_rules := preload("res://src/game/SourceGameState.gd")

# Planet.applyRules(Rules, boolean) (N2724, Planet.java:295-305):
# ruleSetter runs first (its effect precomputed in the
# frame rules descriptor), then attributes are cleared
# and defaultAttributes added, env and planet written,
# and campaignRules.apply (ported N2697) runs unless
# customGame. TRAP (clear first): setter attributes
# never survive; result attributes are the defaults.
static func source_planet_apply_rules_custom_state(rules: Dictionary, custom_game: bool, default_attributes: Dictionary, default_env: int, planet: Variant, campaign: Dictionary, wave_team_rules: Dictionary, planet_show_rts_ai_rule: bool, is_game: bool, units: Array) -> Dictionary:
	var out: Dictionary = rules.duplicate(true)
	out["attributes"] = default_attributes.duplicate(true)
	out["env"] = default_env
	out["planet"] = planet
	var wave_out: Dictionary = wave_team_rules.duplicate(true)
	var applied: bool = false
	if not custom_game:
		var res: Dictionary = source_game_state_for_planet_rules.source_campaign_rules_apply_state(campaign.duplicate(true), out, wave_out, planet_show_rts_ai_rule, is_game, units.duplicate(true))
		out = res["rules"]
		wave_out = res["wave_team_rules"]
		applied = true
	return {"rules": out, "wave_team_rules": wave_out, "campaign_applied": applied}

# Planet.applyDefaultRules(CampaignRules) (N2746,
# Planet.java:308-310): JsonIO.copy of
# campaignRuleDefaults into rules. Frame: one
# jsonio_copy descriptor op carrying both
# descriptors by identity; the JsonIO copy body is
# F2 frame-pending and is neither ported nor quoted
# here. After applyRules(Rules, boolean) (296) in
# Java order.
static func source_planet_apply_default_rules_state(campaign_rule_defaults: Dictionary, rules: Dictionary) -> Dictionary:
	return {"ops": [{"op": "jsonio_copy", "source": campaign_rule_defaults, "target": rules}]}

# Planet.preset(int, SectorPreset) (N2701, Planet.java:323-325):
#     public void preset(int index, SectorPreset preset){
#         sectors.get(index).preset = preset;
#     }
# A single assignment into the sector array; GD
# assigns into a deep copy and never mutates frame
# inputs. TRAP: a null preset clears the slot.
static func source_planet_preset_state(sectors: Array, index: int, preset: Variant) -> Dictionary:
	var out: Array = sectors.duplicate(true)
	out[index]["preset"] = preset
	return {"sectors": out, "index": index, "preset": preset}

# Planet.getSector(Ray) (N2701, Planet.java:499-501):
#     public @Nullable Sector getSector(Ray ray){
#         return getSector(ray, radius);
#     }
# A delegate to the two-arg lookup: the frame
# carries the ray, the precomputed radius and the
# precomputed lookup result. TRAP (null miss): a
# miss is null, never a sentinel; sector 0 is real.
static func source_planet_get_sector_ray_state(ray: Variant, radius: float, sector: Variant) -> Dictionary:
	return {"sector": sector, "radius": radius, "ray": ray}

# Planet.getSector(Ray, float) (N2724, Planet.java:504-509):
# intersect result precomputed (Vector3 or null);
# GD subtracts position, rotates around Y by the
# precomputed rotation degrees, and picks the sector
# minimizing dst2 to tile_v scaled to radius. TRAP
# (tie to last): arc Seq.min uses val <= min. A null
# intersect or empty sector list returns null sector.
static func source_planet_get_sector_ray_radius_state(intersect: Variant, position: Vector3, rotation: float, radius: float, sectors: Array) -> Dictionary:
	if intersect == null:
		return {"sector": null, "has_sector": false}
	var vec: Vector3 = intersect - position
	var angle: float = deg_to_rad(rotation)
	var c: float = cos(angle)
	var s: float = sin(angle)
	vec = Vector3(c * vec.x + s * vec.z, vec.y, -s * vec.x + c * vec.z)
	var best: Variant = null
	var best_dst: float = 3.4028235e38
	for sector in sectors:
		var tile_v: Vector3 = sector.get("tile_v", Vector3.ZERO)
		var len2: float = tile_v.length_squared()
		var scaled: Vector3 = tile_v
		if len2 != 0.0 and len2 != radius * radius:
			scaled = tile_v * sqrt(radius * radius / len2)
		var dst: float = scaled.distance_squared_to(vec)
		if dst <= best_dst:
			best_dst = dst
			best = sector.get("id")
	return {"sector": best, "has_sector": best != null}

# Planet.removeContent() (N2704, Planet.java:240-247):
#     public void removeContent(){
#         super.removeContent();
#         if(parent != null){
#             parent.children.remove(this);
#             parent.updateTotalRadius();
#             if(mesh != null) mesh.dispose();
#             if(cloudMesh != null) cloudMesh.dispose();
#         }
#     }
# super is the empty Content.removeContent() body
# (Content.java:33). The frame carries parent
# presence, the parent children descriptors, this
# planet identity token, the parent radius and mesh
# presence flags -- never the live Planet. Removal
# drops the first matching child (arc Seq.remove
# value equality); total radius replays the N2675
# updateTotalRadius model over the remaining
# children. TRAP (dispose inside parent branch): a
# parentless planet disposes nothing and keeps the
# children copy and parent radius untouched.
static func source_planet_remove_content_state(parent_present: bool, parent_children: Array, self_name: String, parent_radius: float, mesh_present: bool, cloud_mesh_present: bool) -> Dictionary:
	var children: Array = parent_children.duplicate()
	if not parent_present:
		return {"children": children, "total_radius": parent_radius, "mesh_disposed": false, "cloud_mesh_disposed": false}
	for i in range(children.size()):
		if children[i].get("name", "") == self_name:
			children.remove_at(i)
			break
	var total_radius: float = source_planet_update_total_radius_state(parent_radius, children)["total_radius"]
	return {"children": children, "total_radius": total_radius, "mesh_disposed": mesh_present, "cloud_mesh_disposed": cloud_mesh_present}

# Planet.updateBaseCoverage() (N2704, Planet.java:386-401):
#     public void updateBaseCoverage(){
#         for(Sector sector : sectors){
#             float sum = 1f;
#             for(Sector other : sector.near()){
#                 if(other.generateEnemyBase){
#                     sum += 0.9f;
#                 }
#             }
#             if(sector.hasEnemyBase()){
#                 sum += 0.88f;
#             }
#             sector.threat = sector.preset == null || (!sector.preset.requireUnlock && sector.preset.difficulty == 0f) ?
#                 Math.max(Math.min(sum / 5f, 1.2f), 0.3f) :
#                 Mathf.clamp(sector.preset.difficulty / 10f);
#         }
#     }
# Sector descriptors carry precomputed tile_tiles,
# generate_enemy_base, has_enemy_base and preset
# fields -- never the live Sector or SectorPreset.
# Neighbours resolve through tile ids into the same
# sectors array (the N2613 getSector model). TRAP
# (float32): every sum step and the final division
# round through float32 exactly as Java float math;
# the preset branch needs preset present and
# (requireUnlock or difficulty != 0), and
# Mathf.clamp(float) clamps into [0, 1]
# (arc Mathf.java:402-404).
static func source_planet_update_base_coverage_state(sectors: Array) -> Dictionary:
	var threats: Array = []
	for sector in sectors:
		var sum: float = 1.0
		for tile_id in sector.get("tile_tiles", []):
			if sectors[tile_id].get("generate_enemy_base", false):
				sum = PackedFloat32Array([sum + 0.9])[0]
		if sector.get("has_enemy_base", false):
			sum = PackedFloat32Array([sum + 0.88])[0]
		var preset_present: bool = sector.get("preset_present", false)
		var difficulty: float = PackedFloat32Array([sector.get("preset_difficulty", 0.0)])[0]
		var threat: float
		if not preset_present or (not sector.get("preset_require_unlock", false) and difficulty == 0.0):
			threat = maxf(minf(PackedFloat32Array([sum / 5.0])[0], PackedFloat32Array([1.2])[0]), PackedFloat32Array([0.3])[0])
		else:
			threat = maxf(minf(PackedFloat32Array([difficulty / 10.0])[0], 1.0), 0.0)
		threats.append(threat)
	return {"threats": threats}

# Planets.makeAsteroid() (N2648, Planets.java:172-210):
#     private static Planet makeAsteroid(String name, Planet parent, Block base, Block tint, int seed, float tintThresh, int pieces, float scale, Cons<AsteroidGenerator> cgen){
#         return new Planet(name, parent, 0.12f){{
#             hasAtmosphere = false;
#             updateLighting = false;
#             sectors.add(new Sector(this, Ptile.empty));
#             camRadius = 0.68f * scale;
#             minZoom = 0.6f;
#             drawOrbit = false;
#             accessible = false;
#             clipRadius = 2f;
#             defaultEnv = Env.space;
#             icon = "commandRally";
#             generator = new AsteroidGenerator();
#             cgen.get((AsteroidGenerator)generator);
#             meshLoader = () -> { ... };
#         }};
#     }
# A pure config builder: every field of the anonymous Planet
# subclass is computed from precomputed inputs -- the radius
# literal 0.12f, the twelve init-block fields, the single
# empty-ptile sector, and the generator + meshLoader
# descriptors. The frame carries the parent/base/tint as
# names, the two mapColors as Colors, and the cgen
# callback effect as the precomputed generator_config
# dict (the Cons itself is never ported). meshLoader is
# a descriptor only: mesh_count is 1 + pieces, the
# first NoiseMesh args are verbatim (NoiseMesh.java:28
# 14-arg form: seed, divisions 2, radius 0.12f,
# octaves 2, persistence 0.55f, scale 0.45f, mag
# 14f, coct 3, cper 0.6f, cscl 0.38f, cthresh),
# and the per-piece NoiseMesh records its fixed args
# plus the random radius/translation ranges -- no
# mesh is built in GD. TRAP (tinted alpha):
# tinted is tint.mapColor with alpha 1f - alpha, so
# GD rebuilds it as Color(r, g, b, 1.0 - a).
# TRAP (piece count): the Java loop runs while
# j < pieces, so a non-positive pieces still
# yields the single first mesh -- GD uses
# 1 + maxi(pieces, 0). TRAP (float): Java
# camRadius is float32 0.68f * scale; GD uses
# float64 -- proof pins with is_equal_approx
# where the product is not exactly representable.
static func source_planets_make_asteroid_state(name: String, parent_name: String, base_name: String, tint_name: String, seed: int, tint_thresh: float, pieces: int, scale: float, tint_color: Color, base_color: Color, generator_config: Dictionary) -> Dictionary:
	var tinted := Color(tint_color.r, tint_color.g, tint_color.b, 1.0 - tint_color.a)
	var planet := {
		"name": name,
		"parent": parent_name,
		"radius": 0.12,
		"has_atmosphere": false,
		"update_lighting": false,
		"sectors": [{"ptile": "empty"}],
		"cam_radius": 0.68 * scale,
		"min_zoom": 0.6,
		"draw_orbit": false,
		"accessible": false,
		"clip_radius": 2.0,
		"default_env": "space",
		"icon": "commandRally",
		"generator": {"kind": "asteroid", "config": generator_config},
		"mesh_loader": {
			"icon_color": tint_color,
			"tinted": tinted,
			"base_color": base_color,
			"mesh_count": 1 + maxi(pieces, 0),
			"first_mesh": {"seed": seed, "divisions": 2, "radius": 0.12, "octaves": 2, "persistence": 0.55, "scale": 0.45, "mag": 14.0, "color1": base_color, "color2": tinted, "coct": 3, "cper": 0.6, "cscl": 0.38, "cthresh": tint_thresh},
			"piece_mesh": {"seed_offset": 1, "divisions": 1, "radius_base": 0.022, "radius_random": 0.039, "octaves": 2, "persistence": 0.6, "scale": 0.38, "mag": 20.0, "color1": base_color, "color2": tinted, "coct": 3, "cper": 0.6, "cscl": 0.38, "cthresh": tint_thresh, "translation_length_min": 0.44, "translation_length_max": 1.4},
		},
	}
	return {"planet": planet}

# Sector.near() (N2704, Sector.java:54-61):
#     public Seq<Sector> near(){
#         tmpSeq1.clear();
#         for(Ptile tile : tile.tiles){
#             tmpSeq1.add(planet.getSector(tile));
#         }
#         return tmpSeq1;
#     }
# The frame carries the planet sector descriptor
# array plus the adjacent tile id list; each id
# resolves through the N2613 getSector model
# (sectors[tile_id]) -- never the live Sector or
# Ptile. TRAP (aliasing): Java clears and returns
# the shared static tmpSeq1, so a later near() call
# mutates an earlier result; GD returns a fresh
# Array each call. First of the three N2704 Sector
# methods, before displayThreat (Java 79).
static func source_sector_near_state(sectors: Array, tile_tiles: Array) -> Dictionary:
	var near: Array = []
	for tile_id in tile_tiles:
		near.append(source_planet_get_sector_state(sectors, tile_id)["sector"])
	return {"near": near, "count": near.size()}

# Sector.near(Cons<Sector>) (N2704, Sector.java:63-67):
#     public void near(Cons<Sector> cons){
#         for(Ptile tile : tile.tiles){
#             cons.get(planet.getSector(tile));
#         }
#     }
# Same frame as near(); the Cons callback is never
# invoked for real -- GD returns the visited
# descriptor list in Java visit order. TRAP (no
# shared tmpSeq): this overload streams per tile
# and never touches tmpSeq1.
static func source_sector_near_cons_state(sectors: Array, tile_tiles: Array) -> Dictionary:
	var visited: Array = []
	for tile_id in tile_tiles:
		visited.append(source_planet_get_sector_state(sectors, tile_id)["sector"])
	return {"visited": visited, "count": visited.size()}

# Sector.isNear(Sector) (N2704, Sector.java:69-76):
#     public boolean isNear(Sector other){
#         for(var tile : tile.tiles){
#             if(planet.getSector(tile) == other){
#                 return true;
#             }
#         }
#         return false;
#     }
# TRAP (identity): Java compares with == (reference
# identity), so an equal-but-distinct sector object
# is not near; frame descriptors carry identity
# tokens and GD compares those tokens.
static func source_sector_is_near_state(sectors: Array, tile_tiles: Array, other: Variant) -> Dictionary:
	for tile_id in tile_tiles:
		if source_planet_get_sector_state(sectors, tile_id)["sector"] == other:
			return {"is_near": true}
	return {"is_near": false}

# Sector.displayThreat() (N2656, Sector.java:79-84):
#     public String displayThreat(){
#         float step = 0.25f;
#         String color = Tmp.c1.set(Color.white).lerp(Color.scarlet, Mathf.round(threat, step)).toString();
#         String[] threats = {"low", "medium", "high", "extreme", "eradication"};
#         int index = Math.min((int)(threat / step), threats.length - 1);
#         return "[#" + color + "]" + Core.bundle.get("threat." + threats[index]);
#     }
# The white-to-scarlet lerp is precomputed as
# lerped_color (arc Color.lerp clamps; the lerp
# factor is arc Mathf.round(threat, 0.25), which
# TRUNCATES -- Mathf.java:508-510) and the bundle
# lookup is precomputed as threat_text; GD only
# formats "[#" + color + "]" + text. The color is
# the arc Color.toString() hex -- 8 hex digits
# RRGGBBAA, zero-padded (arc Color.java:775-778)
# -- which GD matches with Color.to_html(true).
# Sixth of the six N2656 bundled methods (Java
# 79), the first Sector function in this file,
# before allowLaunchSchematics (Java 93) in Java
# order. TRAP (whole Color, not components):
# proofs compare the whole formatted string, never
# float32 components against float64 literals.
static func source_sector_display_threat_state(lerped_color: Color, threat_text: String) -> Dictionary:
	return {"display_threat": "[#" + lerped_color.to_html(true) + "]" + threat_text}

# Sector.unlocked() (N2673, Sector.java:89-91):
#     public boolean unlocked(){
#         return hasBase() || (preset != null && preset.alwaysUnlocked);
#     }
# A base (the N2672 hasBase, fed its five frame
# bools) or an always-unlocked preset (field
# `preset`, @Nullable, Sector.java:33;
# SectorPreset.alwaysUnlocked) unlocks the sector.
# The frame carries precomputed bools only --
# never the live Sector or SectorPreset. First of
# the five N2673 bundled Sector methods, after
# displayThreat (Java 79) in Java order.
static func source_sector_unlocked_state(save_present: bool, info_has_core: bool, is_game: bool, rules_sector_is_this: bool, game_over: bool, preset_present: bool, preset_always_unlocked: bool) -> Dictionary:
	return {"unlocked": source_sector_has_base_state(save_present, info_has_core, is_game, rules_sector_is_this, game_over)["has_base"] or (preset_present and preset_always_unlocked)}

# Sector.allowLaunchSchematics() (N2604, Sector.java:93-95):
#     public boolean allowLaunchSchematics(){
#         return (preset != null && preset.overrideLaunchDefaults) ? preset.allowLaunchSchematics : planet.allowLaunchSchematics;
#     }
# A pure branch on precomputed bools: the preset
# value (SectorPreset.allowLaunchSchematics,
# SectorPreset.java:35) applies exactly when a
# preset is present (field `preset`, @Nullable,
# Sector.java:33) and the preset overrides launch
# defaults (SectorPreset.overrideLaunchDefaults,
# SectorPreset.java:33); otherwise the planet
# value (Planet.allowLaunchSchematics,
# Planet.java:115). The frame carries all four
# bools -- never the live Sector, SectorPreset or
# Planet. First of the three N2604 bundled Sector
# methods, in Java order allowLaunchSchematics ->
# allowLaunchLoadout -> hasSave. TRAP (lazy
# branch): the Java ternary reads only the chosen
# side; the GD port uses the lazy GD ternary form
# (`x if cond else y`), never the C-style form.
static func source_sector_allow_launch_schematics_state(preset_present: bool, preset_override_launch_defaults: bool, preset_allow_launch_schematics: bool, planet_allow_launch_schematics: bool) -> Dictionary:
	return {"allow_launch_schematics": preset_allow_launch_schematics if preset_present and preset_override_launch_defaults else planet_allow_launch_schematics}

# Sector.allowLaunchLoadout() (N2604, Sector.java:97-99):
#     public boolean allowLaunchLoadout(){
#         return (preset != null && preset.overrideLaunchDefaults) ? preset.allowLaunchLoadout : planet.allowLaunchLoadout;
#     }
# A pure branch on precomputed bools, the loadout
# twin of allowLaunchSchematics: the preset value
# (SectorPreset.allowLaunchLoadout,
# SectorPreset.java:37) applies exactly when a
# preset is present (field `preset`, @Nullable,
# Sector.java:33) and the preset overrides launch
# defaults (SectorPreset.overrideLaunchDefaults,
# SectorPreset.java:33); otherwise the planet
# value (Planet.allowLaunchLoadout,
# Planet.java:117). The frame carries all four
# bools -- never the live Sector, SectorPreset or
# Planet. Second of the three N2604 bundled
# Sector methods, after allowLaunchSchematics
# (Java order). TRAP (lazy branch): the Java
# ternary reads only the chosen side; the GD port
# uses the lazy GD ternary form (`x if cond else
# y`), never the C-style form.
static func source_sector_allow_launch_loadout_state(preset_present: bool, preset_override_launch_defaults: bool, preset_allow_launch_loadout: bool, planet_allow_launch_loadout: bool) -> Dictionary:
	return {"allow_launch_loadout": preset_allow_launch_loadout if preset_present and preset_override_launch_defaults else planet_allow_launch_loadout}

# Sector.saveInfo() (N2757, Sector.java:101-103):
# Frame: planet_name/sector_id build the key in
# GD; one put_json descriptor op, info by
# identity, GD never serializes. After
# allowLaunchLoadout (Java 97), before loadInfo
# (105) in Java order.
static func source_sector_save_info_state(planet_name: String, sector_id: int, info: Dictionary) -> Dictionary:
	return {"settings_ops": [{"op": "put_json", "key": planet_name + "-s-" + str(sector_id) + "-info", "value": info}]}

# Sector.loadInfo() (N2757, Sector.java:105-117):
# Frame: key built in GD, one get_json descriptor
# op with the fresh-info default marker; loaded
# resources arrive as {kind, name} entries or
# null. GD applies the old naming fix in Java
# order: first block-water entry removed, liquid
# water appended, then null entries filtered.
# Input descriptor never mutated. Before
# clearInfo (Java 120).
static func source_sector_load_info_state(planet_name: String, sector_id: int, loaded_info: Dictionary) -> Dictionary:
	var resources: Array = loaded_info.get("resources", []).duplicate()
	var water_index: int = -1
	for i in resources.size():
		var entry: Variant = resources[i]
		if entry is Dictionary and entry.get("kind") == "block" and entry.get("name") == "water":
			water_index = i
			break
	if water_index >= 0:
		resources.remove_at(water_index)
		resources.append({"kind": "liquid", "name": "water"})
	var filtered: Array = []
	for entry in resources:
		if entry != null:
			filtered.append(entry)
	var info: Dictionary = loaded_info.duplicate()
	info["resources"] = filtered
	return {"info": info, "settings_ops": [{"op": "get_json", "key": planet_name + "-s-" + str(sector_id) + "-info", "default": "sector_info_new"}]}

# Sector.clearInfo() (N2736, Sector.java:120-123):
# Frame: planet_name/sector_id build the key in GD;
# info is replaced by a fresh empty descriptor, the
# old info is discarded, never mutated; the write
# is one remove descriptor. Before isShielded (125)
# in Java order.
static func source_sector_clear_info_state(planet_name: String, sector_id: int, info: Dictionary) -> Dictionary:
	return {"info": {}, "settings_ops": [{"op": "remove", "key": planet_name + "-s-" + str(sector_id) + "-info"}]}

# Sector.isShielded() (N2673, Sector.java:125-127):
#     public boolean isShielded(){
#         return preset != null && preset.shieldSectors.size > 0 && preset.shieldSectors.contains(s -> !s.isCaptured());
#     }
# Shielded exactly when a preset exists, its
# shield sector list is non-empty, and at least
# one shield sector is not captured. The frame
# carries the preset presence, the precomputed
# shieldSectors size and the per-shield-sector
# captured bools (each s.isCaptured() precomputed
# frame-side, the N2672 function on that sector)
# -- never the live Sector or SectorPreset.
# Second of the five N2673 bundled Sector
# methods, after allowLaunchLoadout (Java 97).
static func source_sector_is_shielded_state(preset_present: bool, shield_sectors_size: int, shield_sector_captured: Array) -> Dictionary:
	if not preset_present or shield_sectors_size <= 0:
		return {"is_shielded": false}
	for captured in shield_sector_captured:
		if not captured:
			return {"is_shielded": true}
	return {"is_shielded": false}

# Sector.isAttacked() (N2672, Sector.java:129-132):
#     public boolean isAttacked(){
#         if(isBeingPlayed()) return state.rules.waves || state.rules.attackMode;
#         return save != null && (info.waves || info.attack) && info.hasCore;
#     }
# Two branches in Java order: while this sector is
# being played (this same slice isBeingPlayed, fed
# the four played-frame bools) the running rules
# waves/attackMode decide and save/info are ignored;
# otherwise a save with info waves or attack and a
# core is attacked. The frame carries precomputed
# bools only -- never the live Sector, SectorInfo,
# GameState or Rules. First of the five N2672
# bundled Sector state flags, after
# allowLaunchLoadout (Java 97) in Java order.
static func source_sector_is_attacked_state(is_game: bool, rules_sector_is_this: bool, game_over: bool, net_is_client: bool, rules_waves: bool, rules_attack_mode: bool, save_present: bool, info_waves: bool, info_attack: bool, info_has_core: bool) -> Dictionary:
	if source_sector_is_being_played_state(is_game, rules_sector_is_this, game_over, net_is_client)["is_being_played"]:
		return {"is_attacked": rules_waves or rules_attack_mode}
	return {"is_attacked": save_present and (info_waves or info_attack) and info_has_core}

# Sector.hasBase() (N2672, Sector.java:135-137):
#     public boolean hasBase(){
#         return save != null && info.hasCore && !(Vars.state.isGame() && Vars.state.rules.sector == this && state.gameOver);
#     }
# A save with a core is a base, negated only when
# a game is running on this sector AND it is game
# over. TRAP (grouping): gameOver enters positively
# inside the negation and there is no net client
# term here, unlike isBeingPlayed -- the GD port
# mirrors the exact Java grouping on precomputed
# bools. Second of the five N2672 bundled Sector
# state flags, after isAttacked (Java 129).
static func source_sector_has_base_state(save_present: bool, info_has_core: bool, is_game: bool, rules_sector_is_this: bool, game_over: bool) -> Dictionary:
	return {"has_base": save_present and info_has_core and not (is_game and rules_sector_is_this and game_over)}

# Sector.isFrozen() (N2672, Sector.java:139-141):
#     public boolean isFrozen(){
#         return isAttacked() && !isBeingPlayed();
#     }
# Pure delegation to this same slice isAttacked
# and isBeingPlayed, fed the same precomputed
# flags; Java && short-circuits and GD `and`
# short-circuits the same way. Third of the five
# N2672 bundled Sector state flags, after hasBase
# (Java 135).
static func source_sector_is_frozen_state(is_game: bool, rules_sector_is_this: bool, game_over: bool, net_is_client: bool, rules_waves: bool, rules_attack_mode: bool, save_present: bool, info_waves: bool, info_attack: bool, info_has_core: bool) -> Dictionary:
	return {"is_frozen": source_sector_is_attacked_state(is_game, rules_sector_is_this, game_over, net_is_client, rules_waves, rules_attack_mode, save_present, info_waves, info_attack, info_has_core)["is_attacked"] and not source_sector_is_being_played_state(is_game, rules_sector_is_this, game_over, net_is_client)["is_being_played"]}

# Sector.hasEnemyBase() (N2673, Sector.java:144-146):
#     public boolean hasEnemyBase(){
#         return ((generateEnemyBase && preset == null) || (preset != null && preset.captureWave == 0)) && (save == null || info.attack || !hasBase());
#     }
# An enemy base is generated (field
# generateEnemyBase, Sector.java:39) with no
# preset, or the preset captureWave is 0; and
# either there is no save, the info records an
# attack, or the player has no base here (the
# N2672 hasBase, fed its five frame bools).
# TRAP (grouping): the preset test flips sign
# between the two generation legs. Third of the
# five N2673 bundled Sector methods, after
# isFrozen (Java 139).
static func source_sector_has_enemy_base_state(generate_enemy_base: bool, preset_present: bool, preset_capture_wave: int, save_present: bool, info_attack: bool, info_has_core: bool, is_game: bool, rules_sector_is_this: bool, game_over: bool) -> Dictionary:
	return {"has_enemy_base": ((generate_enemy_base and not preset_present) or (preset_present and preset_capture_wave == 0)) and (not save_present or info_attack or not source_sector_has_base_state(save_present, info_has_core, is_game, rules_sector_is_this, game_over)["has_base"])}

# Sector.isBeingPlayed() (N2672, Sector.java:148-151):
#     public boolean isBeingPlayed(){
#         //after the launch dialog, a sector is no longer considered being played
#         return Vars.state.isGame() && Vars.state.rules.sector == this && !Vars.state.gameOver && !net.client();
#     }
# Four precomputed bools: a game is running, the
# rules sector is this sector (identity), the game
# is not over, and this peer is not a net client.
# The net client call is a call-line only -- the
# frame passes the bool and the callee body is not
# ported here. Fourth of the five N2672 bundled
# Sector state flags, after isFrozen (Java 139)
# and before name (Java 153).
static func source_sector_is_being_played_state(is_game: bool, rules_sector_is_this: bool, game_over: bool, net_is_client: bool) -> Dictionary:
	return {"is_being_played": is_game and rules_sector_is_this and not game_over and not net_is_client}

# Sector.name() (N2627, Sector.java:153-162):
#     public String name(){
#         if(preset != null && info.name == null && (preset.requireUnlock || preset.showHidden)){
#             return preset.localizedName;
#         }
#         //single-sector "planets" use their own name for the sector name.
#         if(info.name == null && planet.sectors.size == 1){
#             return planet.localizedName;
#         }
#         return info.name == null ? id + "" : info.name;
#     }
# Three branches in Java order: the preset branch wins when the info
# has no name and the preset requires unlock or is hidden; a
# single-sector planet lends its own name; otherwise the info name,
# or the id as a string when the info has no name. First of the six
# N2627 bundled methods, in Java order allowLaunchLoadout (97) ->
# name (153) -> hasSave (186).
# TRAP (branch order): the preset branch is checked before the
# single-sector branch, and the info-name check comes last -- the
# proof pins each branch in isolation.
# TRAP (lazy ternary): the final return is a Java ternary; the GD
# port uses the lazy GD ternary form (`x if cond else y`).
static func source_sector_name_state(preset_present: bool, info_name, preset_require_unlock: bool, preset_show_hidden: bool, preset_localized_name: String, planet_sectors_size: int, planet_localized_name: String, id: int) -> Dictionary:
	if preset_present and info_name == null and (preset_require_unlock or preset_show_hidden):
		return {"name": preset_localized_name}
	if info_name == null and planet_sectors_size == 1:
		return {"name": planet_localized_name}
	return {"name": str(id) if info_name == null else info_name}

# Sector.setName(String) (N2736, Sector.java:164-167):
# Frame: info is copied and name set in GD, the
# frame input is never mutated; saveInfo() runs
# after the assignment and is a called-descriptor
# flag, its body is not ported or quoted here. name
# is untyped: Java allows a null String. After
# name (153), before iconChar (175) in Java order.
static func source_sector_set_name_state(info: Dictionary, name: Variant) -> Dictionary:
	var result: Dictionary = info.duplicate()
	result["name"] = name
	return {"info": result, "save_info_called": true}

# Sector.iconChar() (N2657, Sector.java:175-178):
#     public String iconChar(){
#         if(info.contentIcon != null) return info.contentIcon.emoji();
#         if(info.icon != null) return (char)Iconc.codes.get(info.icon) + "";
#         return null;
#     }
# The content-icon emoji is precomputed as
# content_emoji (nullable) and the Iconc code
# char as icon_char, gated by icon_present;
# GD only picks between them in Java order,
# never the live SectorInfo. Nullable return
# lives in the Dictionary envelope (the N2653
# validator rule). After name (Java 153) and
# Sector.icon() (N2775, Sector.java:170-172):
# ternary chain with Java short-circuit order:
# contentIcon.uiIcon first; else info.icon null
# falls to the preset leg (requireUnlock &&
# unlocked() && uiIcon.found(), else null); else
# the Fonts.getLargeIcon callee result. Branch
# pinned in the envelope. Between setName (165)
# and iconChar (174) in Java order.
static func source_sector_icon_state(content_icon: Variant, info_icon: Variant, preset: Variant, large_icon: Variant) -> Dictionary:
	if content_icon != null:
		return {"icon": content_icon.get("ui_icon"), "branch": "content"}
	if info_icon == null:
		if preset != null and bool(preset.get("require_unlock", false)) and bool(preset.get("unlocked", false)) and bool(preset.get("ui_icon_found", false)):
			return {"icon": preset.get("ui_icon"), "branch": "preset"}
		return {"icon": null, "branch": "none"}
	return {"icon": large_icon, "branch": "large"}

# before hasSave (Java 186) in Java order.
static func source_sector_icon_char_state(content_emoji, icon_present: bool, icon_char: String) -> Dictionary:
	if content_emoji != null:
		return {"icon_char": content_emoji}
	if icon_present:
		return {"icon_char": icon_char}
	return {"icon_char": null}

# Sector.isCaptured() (N2672, Sector.java:181-184):
#     public boolean isCaptured(){
#         if(isBeingPlayed()) return !state.rules.waves && !state.rules.attackMode;
#         return save != null && !info.waves && !info.attack;
#     }
# Two branches in Java order, the negated twin of
# isAttacked: while this sector is being played
# (this same slice isBeingPlayed) quiet rules mean
# captured and save/info are ignored; otherwise a
# save with neither info waves nor info attack is
# captured. Fifth of the five N2672 bundled Sector
# state flags, after iconChar (Java 175) and before
# hasSave (Java 186).
static func source_sector_is_captured_state(is_game: bool, rules_sector_is_this: bool, game_over: bool, net_is_client: bool, rules_waves: bool, rules_attack_mode: bool, save_present: bool, info_waves: bool, info_attack: bool) -> Dictionary:
	if source_sector_is_being_played_state(is_game, rules_sector_is_this, game_over, net_is_client)["is_being_played"]:
		return {"is_captured": not rules_waves and not rules_attack_mode}
	return {"is_captured": save_present and not info_waves and not info_attack}

# Sector.hasSave() (N2604, Sector.java:186-188):
#     public boolean hasSave(){
#         return save != null;
#     }
# A pure presence check on the @Nullable save
# field (Sector.java:32): the frame carries the
# precomputed presence bool, and the GD function
# is the identity on it -- the SaveSlot itself is
# never read here, mirroring how Java only tests
# `save != null`. Third of the three N2604
# bundled Sector methods, after
# allowLaunchLoadout (Java order).
static func source_sector_has_save_state(save_present: bool) -> Dictionary:
	return {"has_save": save_present}

# Sector.locked() (N2673, Sector.java:190-192):
#     public boolean locked(){
#         return !unlocked();
#     }
# Pure negation of this same slice unlocked,
# fed the same seven frame bools. Fourth of
# the five N2673 bundled Sector methods, after
# hasSave (Java 186).
static func source_sector_locked_state(save_present: bool, info_has_core: bool, is_game: bool, rules_sector_is_this: bool, game_over: bool, preset_present: bool, preset_always_unlocked: bool) -> Dictionary:
	return {"locked": not source_sector_unlocked_state(save_present, info_has_core, is_game, rules_sector_is_this, game_over, preset_present, preset_always_unlocked)["unlocked"]}

# Sector.getLight() (N2608, Sector.java:195-199):
#     public float getLight(){
#         Vec3 normal = Tmp.v31.set(tile.v).rotate(Vec3.Y, -planet.getRotation()).nor();
#         Vec3 light = Tmp.v32.set(planet.solarSystem.position).sub(planet.position).nor();
#         //lightness in [0, 1]
#         return (normal.dot(light) + 1f) / 2f;
#     }
# Pure Vec3 math on precomputed values: the tile
# direction (field `tile`, Sector.java:29) rotated
# by the planet rotation, dotted with the direction
# from the planet to its solar system, remapped
# from [-1, 1] to [0, 1]. The frame carries the
# tile vector, the precomputed planet rotation and
# both positions -- never the live Sector or
# Planet. Third of the eight N2608 bundled methods,
# in Java order hasSave (186) -> getLight (195) ->
# getSize (203). TRAP (degrees, not radians): arc
# Vec3.rotate(Vec3.Y, -r) takes DEGREES
# (Vec3.java:432-437) and Planet.getRotation()
# returns degrees (Planet.java:355-362), while
# GDScript Vector3.rotated takes RADIANS -- the GD
# port converts with deg_to_rad. TRAP (live call):
# the body calls planet.getRotation() (universe
# time); the frame carries the rotation
# PRECOMPUTED and this slice does NOT port
# getRotation(). TRAP (zero): nor() on zero is
# zero on both sides, so zero vectors give the
# 0.5 midpoint.
static func source_sector_get_light_state(tile_v: Vector3, planet_rotation: float, solar_system_position: Vector3, planet_position: Vector3) -> Dictionary:
	return {"light": (tile_v.rotated(Vector3.UP, deg_to_rad(-planet_rotation)).normalized().dot((solar_system_position - planet_position).normalized()) + 1.0) / 2.0}

# Sector.getSize() (N2608, Sector.java:203-205):
#     public int getSize(){
#         return planet.generator == null ? 1 : planet.generator.getSectorSize(this);
#     }
# A pure branch on precomputed values: the
# generator's sector size when the planet has a
# generator, else 1. The frame carries the
# precomputed generator presence (field
# `generator`, Planet.java:51) and the precomputed
# sector size -- the virtual dispatch
# planet.generator.getSectorSize(this) is already
# resolved by the frame (getSectorSize ported in
# N2593 base / N2594 subclass); the live Planet
# and PlanetGenerator are never carried into the
# frame. Fourth of the eight N2608 bundled
# methods, in Java order getLight (195) -> getSize
# (203) -> toString (249). TRAP (int, not float):
# the size is a real int (TYPE_INT), and the
# fallback is the int 1.
static func source_sector_get_size_state(generator_present: bool, sector_size: int) -> Dictionary:
	return {"size": sector_size if generator_present else 1}

# Sector.removeItems(ItemSeq) (N2685, Sector.java:207-211):
#     public void removeItems(ItemSeq items){
#         ItemSeq copy = items.copy();
#         copy.each((i, a) -> copy.set(i, -a));
#         addItems(copy);
#     }
# VOID in Java; GD returns the addItems envelope
# plus the negated copy. The frame carries the
# precomputed isBeingPlayed/hasBase flags (the
# N2672/N2673 callees), the core storage, the info
# items and the items seq -- never the live Sector.
# The copy/set callees are the ported N2623/N2677
# functions, threaded exactly as Java delegates;
# each visits only nonzero slots. First of the six
# N2685 bundled methods, in Java order removeItems
# (207) -> removeItem (213) -> addItems (219).
# TRAP (copy total via set deltas): negating each
# nonzero slot through set moves the copy total by
# -2a per slot, so an inconsistent frame total does
# not simply negate -- exactly as Java.
static func source_sector_remove_items_state(is_being_played: bool, has_base: bool, core_present: bool, core_values: Array, core_total: int, storage_capacity: int, info_values: Array, info_total: int, info_storage_capacity: int, items_values: Array, items_total: int) -> Dictionary:
	var copy: Dictionary = source_item_seq_copy_state(items_values, items_total)["copy"]
	var copy_values: Array = copy["values"]
	var copy_total: int = int(copy["total"])
	for i in range(items_values.size()):
		var amount: int = int(items_values[i])
		if amount != 0:
			var set_result: Dictionary = source_item_seq_set_state(copy_values, copy_total, i, -amount)
			copy_values = set_result["values"]
			copy_total = int(set_result["total"])
	var result: Dictionary = source_sector_add_items_state(is_being_played, has_base, core_present, core_values, core_total, storage_capacity, info_values, info_total, info_storage_capacity, copy_values)
	result["copy"] = {"values": copy_values, "total": copy_total}
	return result

# Sector.removeItem(Item, int) (N2685, Sector.java:213-217):
#     public void removeItem(Item item, int amount){
#         ItemSeq seq = new ItemSeq();
#         seq.add(item, -amount);
#         addItems(seq);
#     }
# VOID in Java; GD returns the addItems envelope
# plus the built seq. The frame carries the sector
# frame of addItems below plus the item id, the
# amount and the item count sizing the fresh seq;
# the add callee is the ported N2676 function.
# Second of the six N2685 bundled methods, in Java
# order removeItem (213) -> addItems (219).
# TRAP (zero amount still saves): a zero amount
# builds an all-zero seq, each skips every slot,
# but the info branch still runs saveInfo.
static func source_sector_remove_item_state(is_being_played: bool, has_base: bool, core_present: bool, core_values: Array, core_total: int, storage_capacity: int, info_values: Array, info_total: int, info_storage_capacity: int, item_id: int, amount: int, item_count: int) -> Dictionary:
	var seq_values: Array = []
	seq_values.resize(item_count)
	seq_values.fill(0)
	var seq: Dictionary = source_item_seq_add_item_amount_state(seq_values, 0, item_id, -amount)
	var result: Dictionary = source_sector_add_items_state(is_being_played, has_base, core_present, core_values, core_total, storage_capacity, info_values, info_total, info_storage_capacity, seq["values"])
	result["seq"] = seq
	return result

# Sector.addItems(ItemSeq) (N2685, Sector.java:219-232):
#     public void addItems(ItemSeq items){
#         if(isBeingPlayed()){
#             if(state.rules.defaultTeam.core() != null){
#                 ItemModule storage = state.rules.defaultTeam.items();
#                 int cap = state.rules.defaultTeam.core().storageCapacity;
#                 items.each((item, amount) -> storage.add(item, Math.min(cap - storage.get(item), amount)));
#             }
#         }else if(hasBase()){
#             items.each((item, amount) -> info.items.add(item, Math.min(info.storageCapacity - info.items.get(item), amount)));
#             info.items.checkNegative();
#             saveInfo();
#         }
#     }
# VOID in Java; GD returns the core/info state plus
# the save_info flag. The frame carries the
# precomputed isBeingPlayed/hasBase flags (the
# N2672/N2673 callees), the core presence, core
# storage values/total and storage capacity, the
# info items values/total and storage capacity, and
# the items values -- never the live Sector, team
# or SectorInfo. each visits only nonzero slots.
# The info branch threads the ported N2676 add and
# N2677 checkNegative callees. Third of the six
# N2685 bundled methods, in Java order addItems
# (219) -> items (235).
# TRAP (negative delta, no clamp): Math.min(cap -
# stored, amount) is negative when stored exceeds
# the cap, so adding can remove items -- replicated
# exactly, never clamped at zero. TRAP (else-if):
# while being played without a core, the hasBase
# branch is not consulted. TRAP (played branch has
# no checkNegative): core slots can go negative.
static func source_sector_add_items_state(is_being_played: bool, has_base: bool, core_present: bool, core_values: Array, core_total: int, storage_capacity: int, info_values: Array, info_total: int, info_storage_capacity: int, items_values: Array) -> Dictionary:
	var new_core_values: Array = core_values.duplicate()
	var new_core_total: int = core_total
	var new_info_values: Array = info_values.duplicate()
	var new_info_total: int = info_total
	var save_info: bool = false
	if is_being_played:
		if core_present:
			for i in range(items_values.size()):
				var amount: int = int(items_values[i])
				if amount != 0:
					var delta: int = mini(storage_capacity - int(new_core_values[i]), amount)
					new_core_values[i] = int(new_core_values[i]) + delta
					new_core_total += delta
	elif has_base:
		for i in range(items_values.size()):
			var amount: int = int(items_values[i])
			if amount != 0:
				var delta: int = mini(info_storage_capacity - int(new_info_values[i]), amount)
				var add_result: Dictionary = source_item_seq_add_item_amount_state(new_info_values, new_info_total, i, delta)
				new_info_values = add_result["values"]
				new_info_total = int(add_result["total"])
		var checked: Dictionary = source_item_seq_check_negative_state(new_info_values, new_info_total)
		new_info_values = checked["values"]
		new_info_total = int(checked["total"])
		save_info = true
	return {"core_values": new_core_values, "core_total": new_core_total, "info_values": new_info_values, "info_total": new_info_total, "save_info": save_info}

# Sector.items() (N2673, Sector.java:235-247):
#     public ItemSeq items(){
#         ItemSeq count = new ItemSeq();
#         if(isBeingPlayed()){
#             if(state.rules.defaultTeam.core() != null) count.add(state.rules.defaultTeam.items());
#         }else{
#             count.add(info.items);
#         }
#         return count;
#     }
# A fresh ItemSeq (the {values, total} model of
# the N2623 copy): while this sector is being
# played (the N2672 isBeingPlayed) the default
# team core items are added when a core exists,
# otherwise the sector info items. ItemSeq.add
# adds only nonzero entries, so the result
# values equal the source values and the total
# is their sum; the frame carries the precomputed
# core presence plus both values Arrays and the
# item count for the empty played-no-core seq --
# never the live Sector, team or SectorInfo.
# Fifth of the five N2673 bundled Sector
# methods, after getSize (Java 203).
static func source_sector_items_state(is_game: bool, rules_sector_is_this: bool, game_over: bool, net_is_client: bool, core_present: bool, core_values: Array, info_values: Array, item_count: int) -> Dictionary:
	var values: Array
	if source_sector_is_being_played_state(is_game, rules_sector_is_this, game_over, net_is_client)["is_being_played"]:
		values = core_values.duplicate() if core_present else []
		if not core_present:
			values.resize(item_count)
			values.fill(0)
	else:
		values = info_values.duplicate()
	var total := 0
	for value in values:
		total += int(value)
	return {"items": {"values": values, "total": total}}

# Sector.toString() (N2608, Sector.java:249-251):
#     public String toString(){
#         return planet.name + "#" + id + " (" + name() + ")";
#     }
# A pure string join on three precomputed values:
# the planet name (field `planet`, Sector.java:28),
# the sector id (field `id`, Sector.java:30) and
# the sector name as returned by name() -- name()
# itself is ported separately in B6, this slice
# only takes its precomputed result. Fifth of the
# eight N2608 bundled methods, in Java order
# getSize (203) -> toString (249) -> project (299).
# TRAP (decimal id): the id renders with str(id),
# never hex.
static func source_sector_to_string_state(planet_name: String, id: int, sector_name: String) -> Dictionary:
	return {"to_string": planet_name + "#" + str(id) + " (" + sector_name + ")"}

# Sector.makeRect() (N2663, Sector.java:255-282):
#     protected SectorRect makeRect(){
#         Vec3[] corners = new Vec3[tile.corners.length];
#         for(int i = 0; i < corners.length; i++){
#             corners[i] = tile.corners[i].v.cpy().setLength(planet.radius);
#         }
#         Tmp.v33.setZero();
#         for(Vec3 c : corners){
#             Tmp.v33.add(c);
#         }
#         Vec3 center = Tmp.v33.scl(1f / corners.length).cpy();
#         float radius = Tmp.v33.dst(corners[0]) * 0.98f;
#         plane.set(corners[0], corners[2], corners[4]);
#         Vec3 planeTop = plane.project(center.cpy().add(0f, 1f, 0f)).sub(center).setLength(radius);
#         Vec3 planeRight = plane.project(center.cpy().rotate(Vec3.Y, -4f)).sub(center).setLength(radius);
#         Vec3 first = corners[1].cpy().sub(center);
#         float angle = first.angle(planeTop);
#         return new SectorRect(radius, center, planeTop, planeRight, angle);
#     }
# Pure Vec3/plane math on precomputed values: each
# tile corner scaled to the planet radius, their
# mean as center, the circle radius from the first
# corner, the tile plane through corners 0/2/4,
# and the top/right basis vectors projected onto
# that plane. The frame carries the corner unit
# vectors (tile.corners[i].v) + the planet radius
# -- never the live Sector, Ptile or Planet. The
# single method of N2663, in Java order toString
# (249) -> makeRect (255) -> project (299). TRAP
# (degrees, not radians): arc Vec3.rotate takes
# DEGREES and Vec3.angle returns DEGREES, while
# GDScript Vector3.rotated takes RADIANS and
# Vector3.angle_to returns RADIANS -- converted
# with deg_to_rad(-4.0) and rad_to_deg(...)
# (N2608 precedent). TRAP (setLength on a zero
# vector): arc leaves a zero vector unchanged
# and GD normalized() * radius on a zero vector
# is also zero, so both sides agree. TRAP
# (plane): arc Plane.set normal is
# (p1-p2) x (p2-p3) and Godot Plane(p1, p2, p3)
# computes the same direction; Plane.project is
# invariant to a normal sign flip anyway. The
# return Dictionary keys match the SectorRect
# constructor/fields (radius, center, top, right,
# rotation -- Sector.java:285-288).
static func source_sector_make_rect_state(corners: Array, planet_radius: float) -> Dictionary:
	var scaled: Array[Vector3] = []
	for corner in corners:
		var v: Vector3 = corner
		scaled.append(v.normalized() * planet_radius)
	var center := Vector3.ZERO
	for corner in scaled:
		center += corner
	center /= float(scaled.size())
	var radius: float = center.distance_to(scaled[0]) * 0.98
	var plane := Plane(scaled[0], scaled[2], scaled[4])
	var plane_top: Vector3 = (plane.project(center + Vector3.UP) - center).normalized() * radius
	var plane_right: Vector3 = (plane.project(center.rotated(Vector3.UP, deg_to_rad(-4.0))) - center).normalized() * radius
	var first: Vector3 = scaled[1] - center
	var angle: float = rad_to_deg(first.angle_to(plane_top))
	return {"radius": radius, "center": center, "top": plane_top, "right": plane_right, "rotation": angle}

# SectorRect.project(float, float) (N2608, Sector.java:299-302):
#     public Vec3 project(float x, float y){
#         float nx = (x - 0.5f) * 2f, ny = (y - 0.5f) * 2f;
#         return result.set(center).add(right, nx).add(top, ny);
#     }
# Pure Vec3 math on precomputed values: a
# normalized [0, 1] coordinate projected into 3D
# space as center + right * nx + top * ny, on the
# three final basis vectors (center, right, top,
# Sector.java:285). The frame carries the
# coordinates and the basis vectors -- never the
# live SectorRect. Sixth of the eight N2608 bundled
# methods, in Java order toString (249) -> project
# (299) -> needsBodyOutline (1217). TRAP (fresh
# value, not alias): Java returns an alias of the
# `result` temp field (Sector.java:286); GD returns
# a fresh Vector3 value. TRAP (float32): the 0.5f
# and 2f constants are float32 in Java and float64
# in GD -- the proof pins ordinary values only.
static func source_sector_rect_project_state(x: float, y: float, center: Vector3, right: Vector3, top: Vector3) -> Dictionary:
	return {"projected": center + right * ((x - 0.5) * 2.0) + top * ((y - 0.5) * 2.0)}

# UnitType.needsBodyOutline() (N2608, UnitType.java:1217-1219):
#     public boolean needsBodyOutline(){
#         return alwaysCreateOutline;
#     }
# A pure accessor returning the alwaysCreateOutline
# field directly (UnitType.java:256, default
# false): the frame carries the precomputed bool,
# and the GD function is the identity on it.
# Seventh of the eight N2608 bundled methods, in
# Java order project (299) -> needsBodyOutline
# (1217) -> shieldColor (1597). TRAP (bool, not
# int): the value is a real bool (TYPE_BOOL).
static func source_unit_type_needs_body_outline_state(always_create_outline: bool) -> Dictionary:
	return {"needs_body_outline": always_create_outline}

# UnitType.shieldColor(Unit) (N2608, UnitType.java:1597-1599):
#     public Color shieldColor(Unit unit){
#         return shieldColor == null ? unit.team.color : shieldColor;
#     }
# A pure branch on precomputed Colors: the
# shieldColor field (UnitType.java:297, @Nullable)
# when set, else the unit team color. The frame
# carries the precomputed presence bool and both
# Colors -- never the live UnitType or Unit.
# Eighth of the eight N2608 bundled methods, after
# needsBodyOutline (Java 1217), before the Liquid
# family. TRAP (lazy branch): the GD ternary reads
# only the chosen side, mirroring how Java only
# reads the chosen side -- an absent shield color
# may carry any dummy value. TRAP (Color, not
# String): the result is a real Color (TYPE_COLOR).
static func source_unit_type_shield_color_state(shield_color_present: bool, shield_color: Color, team_color: Color) -> Dictionary:
	return {"shield_color": shield_color if shield_color_present else team_color}

# Liquid.willBoil() (N2629, Liquid.java:111-112):
#     public boolean willBoil(){
#         return Attribute.heat.env() >= boilPoint;
#     }
# A pure comparison on two precomputed floats:
# the liquid boils exactly when the heat
# attribute of the world-gen context reaches
# its boil point (boilPoint Liquid.java:62,
# default 2f; -1 for some liquids). The frame
# carries Attribute.heat.env() as heat_env
# (Attribute.env() is world-gen context state,
# never the live Attribute) and boilPoint as
# boil_point -- never the live Liquid. First of
# the seven N2629 bundled methods, before
# canExtinguish (Java order 111 < 115).
# TRAP (>=, not >): at exactly the boil point
# the result is true.
static func source_liquid_will_boil_state(heat_env: float, boil_point: float) -> Dictionary:
	return {"will_boil": heat_env >= boil_point}

# Liquid.canExtinguish() (N2587, Liquid.java:115-117):
#     public boolean canExtinguish(){
#         return flammability < 0.1f && temperature <= 0.5f;
#     }
# A pure predicate on two precomputed floats: the
# liquid can extinguish fire exactly when its
# flammability is below 0.1 and its temperature is
# at most 0.5. The frame carries both fields
# (flammability Liquid.java:38, temperature
# Liquid.java:40, default 0.5f) as real floats --
# never the live Liquid. First of the two N2587
# bundled Liquid methods, in Java order
# canExtinguish -> barColor.
# TRAP (two different thresholds): flammability
# uses strict `< 0.1f` while temperature uses
# `<= 0.5f` -- at exactly 0.1 flammability the
# result is false, at exactly 0.5 temperature the
# result is true. TRAP (float32): Java compares
# float32 values, GD compares doubles -- the proof
# pins values away from the ULP gap between the
# 0.1 double and 0.1f.
static func source_liquid_can_extinguish_state(flammability: float, temperature: float) -> Dictionary:
	return {"can_extinguish": flammability < 0.1 and temperature <= 0.5}

# Liquid.barColor() (N2587, Liquid.java:119-121):
#     public Color barColor(){
#         return barColor == null ? color : barColor;
#     }
# A pure branch on the presence of the @Nullable
# barColor field: the bar color when set, else the
# base color. The frame carries the field's
# presence (barColor Liquid.java:34, @Nullable) as
# a bool plus both Colors precomputed (color
# Liquid.java:30) -- never the live Liquid.
# Second of the two N2587 bundled Liquid methods,
# after canExtinguish (Java order). TRAP (shared
# name): the Java field `barColor` and the method
# `barColor()` share a name -- the GD side has
# only the function source_liquid_bar_color_state
# and the result key "bar_color"; the field itself
# is never read here beyond the precomputed
# inputs. TRAP (null, not black): an absent
# barColor is a missing Color, not Color black --
# the frame signals it with bar_color_present.
static func source_liquid_bar_color_state(bar_color_present: bool, bar_color: Color, color: Color) -> Dictionary:
	return {"bar_color": bar_color if bar_color_present else color}


# Liquid.drawPuddle / CellLiquid.drawPuddle helpers
# (N2952): arc Rand xorshift128+ with murmurHash3
# setSeed (Rand.java), table sin via SourceMathState,
# arc Color shiftValue/lerp HSV legs. File-local so
# this family file does not depend on another
# family's helpers.
static func _liquid_puddle_f32(value: float) -> float:
	return PackedFloat32Array([value])[0]

static func _liquid_puddle_murmur(value: int) -> int:
	var h: int = value
	h = h ^ ((h >> 33) & 0x7FFFFFFF)
	h = h * -49064778989728563
	h = h ^ ((h >> 33) & 0x7FFFFFFF)
	h = h * -4265267296055464877
	h = h ^ ((h >> 33) & 0x7FFFFFFF)
	return h

static func _liquid_puddle_rand_seed(seed: int) -> Dictionary:
	var seed0: int = _liquid_puddle_murmur(-9223372036854775808 if seed == 0 else seed)
	return {"seed0": seed0, "seed1": _liquid_puddle_murmur(seed0)}

static func _liquid_puddle_rand_next_float(state: Dictionary) -> float:
	var s1: int = int(state.get("seed0", 0))
	var s0: int = int(state.get("seed1", 0))
	state["seed0"] = s0
	s1 = s1 ^ (s1 << 23)
	var next_seed1: int = s1 ^ s0 ^ ((s1 >> 17) & 0x7FFFFFFFFFFF) ^ ((s0 >> 26) & 0x3FFFFFFFFF)
	state["seed1"] = next_seed1
	var out: int = next_seed1 + s0
	return float((out >> 40) & 0xFFFFFF) * (1.0 / 16777216.0)

static func _liquid_puddle_rand_random(state: Dictionary, max_value: float) -> float:
	return _liquid_puddle_f32(_liquid_puddle_rand_next_float(state) * max_value)

static func _liquid_puddle_rand_random_range(state: Dictionary, min_value: float, max_value: float) -> float:
	return _liquid_puddle_f32(min_value + (max_value - min_value) * _liquid_puddle_rand_next_float(state))

static func _liquid_puddle_sin_scaled(in_value: float, scl: float, mag: float) -> float:
	return _liquid_puddle_f32(SourceMathState.source_arc_mathf_sin_scaled(in_value, scl, mag))

static func _liquid_puddle_absin(in_value: float, scl: float, mag: float) -> float:
	return _liquid_puddle_f32((_liquid_puddle_sin_scaled(in_value, scl * 2.0, mag) + mag) / 2.0)

static func _liquid_puddle_trns(angle_degrees: float, amount: float) -> Array:
	var radians: float = _liquid_puddle_f32(angle_degrees * 0.017453292519943295)
	var cos_value: float = SourceMathState.source_arc_mathf_cos_lookup(radians)
	var sin_value: float = SourceMathState.source_arc_mathf_sin_lookup(radians)
	return [_liquid_puddle_f32(amount * cos_value), _liquid_puddle_f32(amount * sin_value)]

static func _liquid_puddle_clamp_color(c: Color) -> Color:
	return Color(clampf(c.r, 0.0, 1.0), clampf(c.g, 0.0, 1.0), clampf(c.b, 0.0, 1.0), clampf(c.a, 0.0, 1.0))

static func _liquid_puddle_shift_value(c: Color, amount: float) -> Color:
	var max_c: float = maxf(maxf(c.r, c.g), c.b)
	var min_c: float = minf(minf(c.r, c.g), c.b)
	var range_c: float = max_c - min_c
	var h: float = 0.0
	if range_c == 0.0:
		h = 0.0
	elif max_c == c.r:
		h = fmod(60.0 * (c.g - c.b) / range_c + 360.0, 360.0)
	elif max_c == c.g:
		h = 60.0 * (c.b - c.r) / range_c + 120.0
	else:
		h = 60.0 * (c.r - c.g) / range_c + 240.0
	var s: float = 1.0 - min_c / max_c if max_c > 0.0 else 0.0
	var v: float = max_c + amount
	var x: float = fmod(h / 60.0 + 6.0, 6.0)
	var i: int = int(x)
	var f: float = x - float(i)
	var p: float = v * (1.0 - s)
	var q: float = v * (1.0 - s * f)
	var t: float = v * (1.0 - s * (1.0 - f))
	var out := Color(v, t, p, c.a)
	match i:
		1:
			out = Color(q, v, p, c.a)
		2:
			out = Color(p, v, t, c.a)
		3:
			out = Color(p, q, v, c.a)
		4:
			out = Color(t, p, v, c.a)
		5:
			out = Color(v, p, q, c.a)
	return _liquid_puddle_clamp_color(out)

static func _liquid_puddle_lerp_color(a: Color, b: Color, s: float) -> Color:
	return _liquid_puddle_clamp_color(Color(a.r + s * (b.r - a.r), a.g + s * (b.g - a.g), a.b + s * (b.b - a.b), a.a + s * (b.a - a.a)))

# Liquid.drawPuddle(Puddle) (N2952, Liquid.java:124-149):
# ops-descriptor pure-draw frame (precedent
# N2923/N2924). f = clamp(amount / (maxLiquid / 1.5))
# with maxLiquid 70; smag 0.8 on a liquid floor else
# 0; the shifted color, main circle radius f*8, three
# seeded satellite circles radius f*5 (rand.setSeed
# on the CONTENT id, angle draw before length draw
# each iteration), color reset, then light only when
# lightColor.a > 0.001 strict and f > 0. A null
# puddle explodes at the amount read; a null tile or
# floor explodes after f is computed, before any op.
# throw_at names the descriptor stage that throws
# after its op is recorded; later ops never run and
# the color reset is skipped on a mid throw.
static func source_liquid_draw_puddle_state(puddle_null: bool, amount: float, x: float, y: float, content_id: int, color: Color, light_color: Color, tile_null: bool, floor_null: bool, floor_is_liquid: bool, time: float, throw_at: String) -> Dictionary:
	var ops: Array = []
	if puddle_null:
		return {"ops": ops, "f": null, "smag": null, "light_drawn": false, "thrown_error": "NullPointerException", "thrown_stage": "puddle_amount"}
	var f: float = _liquid_puddle_f32(amount / _liquid_puddle_f32(70.0 / 1.5))
	if not is_nan(f):
		f = clampf(f, 0.0, 1.0)
	if tile_null:
		return {"ops": ops, "f": f, "smag": null, "light_drawn": false, "thrown_error": "NullPointerException", "thrown_stage": "tile_floor"}
	if floor_null:
		return {"ops": ops, "f": f, "smag": null, "light_drawn": false, "thrown_error": "NullPointerException", "thrown_stage": "floor_is_liquid"}
	var smag: float = 0.8 if floor_is_liquid else 0.0
	var sscl: float = 25.0
	ops.append(["draw_color", _liquid_puddle_shift_value(color, -0.05)])
	if throw_at == "draw_color":
		return {"ops": ops, "f": f, "smag": smag, "light_drawn": false, "thrown_error": "DrawColorThrow", "thrown_stage": "draw_color"}
	var main_cx: float = _liquid_puddle_f32(x + _liquid_puddle_sin_scaled(_liquid_puddle_f32(time + float(content_id * 532)), sscl, smag))
	var main_cy: float = _liquid_puddle_f32(y + _liquid_puddle_sin_scaled(_liquid_puddle_f32(time + float(content_id * 53)), sscl, smag))
	ops.append(["fill_circle", main_cx, main_cy, _liquid_puddle_f32(f * 8.0)])
	if throw_at == "fill_circle":
		return {"ops": ops, "f": f, "smag": smag, "light_drawn": false, "thrown_error": "FillCircleThrow", "thrown_stage": "fill_circle"}
	var length: float = _liquid_puddle_f32(f * 6.0)
	var rand_state: Dictionary = _liquid_puddle_rand_seed(content_id)
	for i in range(3):
		var angle: float = _liquid_puddle_rand_random(rand_state, 360.0)
		var dist: float = _liquid_puddle_rand_random(rand_state, length)
		var offset: Array = _liquid_puddle_trns(angle, dist)
		var vx: float = _liquid_puddle_f32(x + float(offset[0]))
		var vy: float = _liquid_puddle_f32(y + float(offset[1]))
		var cx: float = _liquid_puddle_f32(vx + _liquid_puddle_sin_scaled(_liquid_puddle_f32(time + float(i * 532)), sscl, smag))
		var cy: float = _liquid_puddle_f32(vy + _liquid_puddle_sin_scaled(_liquid_puddle_f32(time + float(i * 53)), sscl, smag))
		ops.append(["fill_circle", cx, cy, _liquid_puddle_f32(f * 5.0)])
		if throw_at == "loop_circle":
			return {"ops": ops, "f": f, "smag": smag, "light_drawn": false, "thrown_error": "FillCircleThrow", "thrown_stage": "loop_circle"}
	ops.append(["draw_color_reset"])
	if throw_at == "draw_color_reset":
		return {"ops": ops, "f": f, "smag": smag, "light_drawn": false, "thrown_error": "DrawColorThrow", "thrown_stage": "draw_color_reset"}
	var light_drawn: bool = false
	if light_color.a > _liquid_puddle_f32(0.001) and f > 0.0:
		ops.append(["light", x, y, _liquid_puddle_f32(30.0 * f), light_color, _liquid_puddle_f32(_liquid_puddle_f32(color.a * f) * 0.8)])
		light_drawn = true
		if throw_at == "light":
			return {"ops": ops, "f": f, "smag": smag, "light_drawn": light_drawn, "thrown_error": "DrawfLightThrow", "thrown_stage": "light"}
	return {"ops": ops, "f": f, "smag": smag, "light_drawn": light_drawn, "thrown_error": null, "thrown_stage": null}

# Liquid.react(Liquid, float, Tile, float, float)
# (N2685, Liquid.java:157-159):
#     public float react(Liquid other, float amount, Tile tile, float x, float y){
#         return 0f;
#     }
# The base liquid never reacts: the result is the
# float 0f whatever the frame carries. The frame
# carries the other liquid name descriptor, the
# amount, the tile presence and the position --
# never the live Liquid or Tile. Fifth of the six
# N2685 bundled methods, in Java order barColor
# (119) -> react (157) -> sense (171).
# TRAP (positive zero): the literal 0f is positive
# zero even for a negative-zero amount input.
static func source_liquid_react_state(other_name: String, amount: float, tile_present: bool, x: float, y: float) -> Dictionary:
	return {"react": 0.0}

# CellLiquid.update(Puddle) (N2802,
# CellLiquid.java:36-92): neoplasm-style spread
# against the spreadTarget liquid. Frame: entity
# descriptor; tile/build/liquids presence and the
# spreadTarget amounts arrive per neighbor in
# Java iteration order (d4c corners, center build,
# d4 cardinals, nearby puddles); deposits, removes
# and build damage are descriptor ops. The fire
# rule gate returns before anything, and a null
# spreadTarget skips the whole body.
# TRAP (asymmetric conversion): corner removes
# amount * removeScaling but deposits
# amount * spreadConversion. TRAP (center spread
# unscaled): amountSpread divides by 2 and never
# multiplies by scaling, unlike the corner and
# nearby legs. TRAP (strict threshold): the
# spreadTarget amount must exceed 0.0001f, an
# exact 0.0001 does not react.
static func source_cell_liquid_update_state(fire: bool, spread_target_present: bool, max_spread: float, spread_conversion: float, spread_damage: float, remove_scaling: float, max_liquid: float, delta: float, puddle_amount: float, is_neoplasm: bool, corner_neighbors: Array, center_build: Dictionary, cardinal_neighbors: Array, nearby_puddles: Array) -> Dictionary:
	var ops: Array = []
	var amount_out: float = puddle_amount
	var reacted: bool = false
	var scaling: float = 0.0
	if not fire:
		return {"ops": ops, "puddle_amount": amount_out, "reacted": reacted, "scaling": scaling}
	if spread_target_present:
		var ratio := PackedFloat32Array([puddle_amount / max_liquid])
		var clamped: float = ratio[0]
		if not is_nan(clamped):
			clamped = clampf(clamped, 0.0, 1.0)
		var sq := PackedFloat32Array([clamped * clamped])
		scaling = sq[0]
		for i in corner_neighbors.size():
			var n: Dictionary = corner_neighbors[i] if corner_neighbors[i] is Dictionary else {}
			if n.get("tile_present", false) and n.get("build_present", false) and n.get("liquids_present", false) and float(n.get("spread_amount", 0.0)) > 0.0001:
				var cap := PackedFloat32Array([max_spread * delta * scaling])
				var amt: float = _cell_liquid_min(float(n.get("spread_amount", 0.0)), cap[0])
				var rem := PackedFloat32Array([amt * remove_scaling])
				ops.append({"op": "liquids_remove", "index": i, "amount": rem[0]})
				var dep := PackedFloat32Array([amt * spread_conversion])
				ops.append({"op": "deposit", "kind": "corner", "index": i, "amount": dep[0]})
				reacted = true
		if spread_damage > 0.0 and center_build.get("build_present", false) and center_build.get("liquids_present", false) and float(center_build.get("spread_amount", 0.0)) > 0.0001:
			reacted = true
			var conv := PackedFloat32Array([float(center_build.get("spread_amount", 0.0)) * spread_conversion, max_spread * delta])
			var spread_amt := PackedFloat32Array([_cell_liquid_min(conv[0], conv[1]) / 2.0])
			for i in cardinal_neighbors.size():
				var n2: Dictionary = cardinal_neighbors[i] if cardinal_neighbors[i] is Dictionary else {}
				if n2.get("tile_present", false):
					ops.append({"op": "deposit", "kind": "center", "index": i, "amount": spread_amt[0]})
			var dmg := PackedFloat32Array([spread_damage * delta * scaling])
			ops.append({"op": "build_damage", "amount": dmg[0]})
		for i in nearby_puddles.size():
			var p: Dictionary = nearby_puddles[i] if nearby_puddles[i] is Dictionary else {}
			if p.get("tile_present", false) and p.get("other_present", false) and p.get("other_is_spread_target", false):
				var other_amount: float = float(p.get("other_amount", 0.0))
				var a1 := PackedFloat32Array([max_spread * delta * scaling, other_amount * 0.25 * scaling])
				var amt2: float = _cell_liquid_min(other_amount, _cell_liquid_max(a1[0], a1[1]))
				var other_out := PackedFloat32Array([other_amount - amt2, amount_out + amt2])
				amount_out = other_out[1]
				reacted = true
				var third := PackedFloat32Array([max_liquid / 3.0])
				if other_out[0] <= third[0]:
					ops.append({"op": "other_remove", "index": i})
					ops.append({"op": "deposit", "kind": "nearby", "index": i, "amount": _cell_liquid_max(amt2, third[0])})
		if reacted and is_neoplasm:
			ops.append({"op": "event", "trigger": "neoplasmReact"})
	return {"ops": ops, "puddle_amount": amount_out, "reacted": reacted, "scaling": scaling}

static func _cell_liquid_min(a: float, b: float) -> float:
	if is_nan(a) or is_nan(b):
		return NAN
	return minf(a, b)

static func _cell_liquid_max(a: float, b: float) -> float:
	if is_nan(a) or is_nan(b):
		return NAN
	return maxf(a, b)

# CellLiquid.react(Liquid, float, Tile, float, float)
# (N2685, CellLiquid.java:95-100):
#     public float react(Liquid other, float amount, Tile tile, float x, float y){
#         if(other == spreadTarget){
#             return amount;
#         }
#         return 0f;
#     }
# Identity against the spreadTarget field, compared
# by name descriptor in the frame (null when the
# field is unset, which no other name matches).
# Sixth of the six N2685 bundled methods, after the
# Liquid.react base above.
# TRAP (amount as-is): a matching amount returns
# unchanged, including negative and negative-zero
# amounts; a mismatch returns positive 0f.
static func source_cell_liquid_react_state(other_name: String, spread_target_name: Variant, amount: float, tile_present: bool, x: float, y: float) -> Dictionary:
	return {"react": amount if other_name == spread_target_name else 0.0}

# CellLiquid.drawPuddle(Puddle) (N2952,
# CellLiquid.java:104-128): ops-descriptor pure-draw
# frame; super.drawPuddle runs first as the Liquid
# leg above (callee-result: its ops lead, its throw
# cuts everything here, so a null tile explodes in
# super at tile_floor and the baseLayer precedence
# leg never sees a null tile). baseLayer is
# Layer.blockOver 35 when the block is solid or a
# build is present, else Layer.debris 20 - 0.5; a
# null block explodes at the solid read only when
# reached. The local id is the PUDDLE id (shadowing
# the content id super seeded with): rand.setSeed(id)
# reseeds, each cell draws z = baseLayer + i/1000f
# (float division) + (id % 100)/10000f with the Java
# remainder sign, color lerp draw, then radius draws
# rand(0.35,1) before the absin scale rand(1,2).
# Draw.color() reset at the end; Draw.z is never
# reset. cells <= 0 skips the loop but the reset
# still runs.
static func source_cell_liquid_draw_puddle_state(puddle_null: bool, amount: float, x: float, y: float, puddle_id: int, content_id: int, color: Color, light_color: Color, tile_null: bool, floor_null: bool, floor_is_liquid: bool, block_null: bool, block_solid: bool, build_present: bool, cells: int, color_from: Color, color_to: Color, time: float, throw_at: String) -> Dictionary:
	var super_result: Dictionary = source_liquid_draw_puddle_state(puddle_null, amount, x, y, content_id, color, light_color, tile_null, floor_null, floor_is_liquid, time, throw_at)
	var ops: Array = super_result.get("ops", [])
	if super_result.get("thrown_error") != null:
		return {"ops": ops, "base_layer": null, "f": super_result.get("f"), "smag": super_result.get("smag"), "thrown_error": super_result.get("thrown_error"), "thrown_stage": super_result.get("thrown_stage")}
	if block_null:
		return {"ops": ops, "base_layer": null, "f": super_result.get("f"), "smag": super_result.get("smag"), "thrown_error": "NullPointerException", "thrown_stage": "block_solid"}
	var base_layer: float = 35.0 if (block_solid or build_present) else 19.5
	var f: float = _liquid_puddle_f32(amount / _liquid_puddle_f32(70.0 / 1.5))
	if not is_nan(f):
		f = clampf(f, 0.0, 1.0)
	var smag: float = 0.8 if floor_is_liquid else 0.0
	var sscl: float = 25.0
	var length: float = _liquid_puddle_f32(maxf(f, 0.3) * 9.0)
	var rand_state: Dictionary = _liquid_puddle_rand_seed(puddle_id)
	for i in range(maxi(cells, 0)):
		var z: float = _liquid_puddle_f32(_liquid_puddle_f32(base_layer + float(i) / 1000.0) + float(puddle_id % 100) / 10000.0)
		ops.append(["draw_z", z])
		if throw_at == "draw_z":
			return {"ops": ops, "base_layer": base_layer, "f": f, "smag": smag, "thrown_error": "DrawZThrow", "thrown_stage": "draw_z"}
		var angle: float = _liquid_puddle_rand_random(rand_state, 360.0)
		var dist: float = _liquid_puddle_rand_random(rand_state, length)
		var offset: Array = _liquid_puddle_trns(angle, dist)
		var vx: float = _liquid_puddle_f32(x + float(offset[0]))
		var vy: float = _liquid_puddle_f32(y + float(offset[1]))
		var mix: float = _liquid_puddle_rand_random(rand_state, 1.0)
		ops.append(["draw_color", _liquid_puddle_lerp_color(color_from, color_to, mix)])
		if throw_at == "cell_draw_color":
			return {"ops": ops, "base_layer": base_layer, "f": f, "smag": smag, "thrown_error": "DrawColorThrow", "thrown_stage": "cell_draw_color"}
		var radius_rand: float = _liquid_puddle_rand_random_range(rand_state, 0.35, 1.0)
		var absin_scl: float = _liquid_puddle_f32(75.0 * _liquid_puddle_rand_random_range(rand_state, 1.0, 2.0))
		var absin_in: float = _liquid_puddle_f32(time + float(((i + puddle_id) % 60) * 54))
		var radius: float = _liquid_puddle_f32(_liquid_puddle_f32(_liquid_puddle_f32(f * 3.8) * radius_rand) * _liquid_puddle_absin(absin_in, absin_scl, 1.0))
		var cx: float = _liquid_puddle_f32(vx + _liquid_puddle_sin_scaled(_liquid_puddle_f32(time + float(i * 532)), sscl, smag))
		var cy: float = _liquid_puddle_f32(vy + _liquid_puddle_sin_scaled(_liquid_puddle_f32(time + float(i * 53)), sscl, smag))
		ops.append(["fill_circle", cx, cy, radius])
		if throw_at == "cell_fill_circle":
			return {"ops": ops, "base_layer": base_layer, "f": f, "smag": smag, "thrown_error": "FillCircleThrow", "thrown_stage": "cell_fill_circle"}
	ops.append(["draw_color_reset"])
	if throw_at == "cell_draw_color_reset":
		return {"ops": ops, "base_layer": base_layer, "f": f, "smag": smag, "thrown_error": "DrawColorThrow", "thrown_stage": "cell_draw_color_reset"}
	return {"ops": ops, "base_layer": base_layer, "f": f, "smag": smag, "thrown_error": null, "thrown_stage": null}

# Item.setStats() (N2686, Item.java:106-111):
#     public void setStats(){
#         stats.addPercent(Stat.explosiveness, explosiveness);
#         stats.addPercent(Stat.flammability, flammability);
#         stats.addPercent(Stat.radioactivity, radioactivity);
#         stats.addPercent(Stat.charge, charge);
#     }
# Four unconditional addPercent rows in Java order;
# the frame carries the four item fields and the
# result is the ordered entry list [kind, stat,
# value]. First of the four N2686 bundled methods.
# TRAP (raw percent): Stats.addPercent renders the
# int percent at display time (Stats.java:37-39);
# the row stores the RAW field value, unconverted
# and unclamped -- zero, negative and above-one
# values are all listed as-is.
static func source_item_set_stats_state(explosiveness: float, flammability: float, radioactivity: float, charge: float) -> Dictionary:
	return {"stats": [["percent", "Stat.explosiveness", explosiveness], ["percent", "Stat.flammability", flammability], ["percent", "Stat.radioactivity", radioactivity], ["percent", "Stat.charge", charge]]}

# Liquid.setStats() (N2686, Liquid.java:162-168):
#     public void setStats(){
#         stats.addPercent(Stat.explosiveness, explosiveness);
#         stats.addPercent(Stat.flammability, flammability);
#         stats.addPercent(Stat.temperature, temperature);
#         stats.addPercent(Stat.heatCapacity, heatCapacity);
#         stats.addPercent(Stat.viscosity, viscosity);
#     }
# Five unconditional addPercent rows in Java order.
# Second of the four N2686 bundled methods. TRAP
# (raw percent): same display-time conversion as
# Item.setStats above -- raw values, never clamped.
static func source_liquid_set_stats_state(explosiveness: float, flammability: float, temperature: float, heat_capacity: float, viscosity: float) -> Dictionary:
	return {"stats": [["percent", "Stat.explosiveness", explosiveness], ["percent", "Stat.flammability", flammability], ["percent", "Stat.temperature", temperature], ["percent", "Stat.heatCapacity", heat_capacity], ["percent", "Stat.viscosity", viscosity]]}

# StatusEffect.setStats() (N2686, StatusEffect.java:98-135):
# multiplier rows only when the multiplier is not 1,
# damage/healing per-second rows by damage sign, the
# interval damage + frequency pair, sorted opposites,
# then either the reactive row or the affinities.
# The frame carries the fields plus pre-sorted
# emoji-prefixed opposite/affinity strings, the
# reactive other string (null when none) with its
# transition damage, and the localized damage text.
# Third of the four N2686 bundled methods.
# TRAP (reactive suppresses affinities): when the
# reactive row is added, affinities and the affinity
# transition row are NOT listed. TRAP (int cast):
# transition damage text truncates toward zero.
static func source_status_effect_set_stats_state(damage_multiplier: float, health_multiplier: float, speed_multiplier: float, reload_multiplier: float, build_speed_multiplier: float, damage: float, interval_damage_time: float, interval_damage: float, opposites: Array, reactive: bool, reactive_other: Variant, reactive_transition_damage: float, affinities: Array, transition_damage: float, damage_localized: String) -> Dictionary:
	var stats: Array = []
	if damage_multiplier != 1.0:
		stats.append(["mult_modifier", "Stat.damageMultiplier", damage_multiplier])
	if health_multiplier != 1.0:
		stats.append(["mult_modifier", "Stat.healthMultiplier", health_multiplier])
	if speed_multiplier != 1.0:
		stats.append(["mult_modifier", "Stat.speedMultiplier", speed_multiplier])
	if reload_multiplier != 1.0:
		stats.append(["mult_modifier", "Stat.reloadMultiplier", reload_multiplier])
	if build_speed_multiplier != 1.0:
		stats.append(["mult_modifier", "Stat.buildSpeedMultiplier", build_speed_multiplier])
	if damage > 0.0:
		stats.append(["add", "Stat.damage", damage * 60.0, "StatUnit.perSecond"])
	if damage < 0.0:
		stats.append(["add", "Stat.healing", -damage * 60.0, "StatUnit.perSecond"])
	if interval_damage_time > 0.0 and interval_damage > 0.0:
		stats.append(["add", "Stat.damage", interval_damage])
		stats.append(["add", "Stat.frequency", 60.0 / interval_damage_time, "StatUnit.perSecond"])
	var reacts := false
	for entry in opposites:
		stats.append(["add", "Stat.opposites", entry])
	if reactive:
		if reactive_other != null and reactive_transition_damage > 0.0:
			stats.append(["add", "Stat.reactive", str(reactive_other) + " / [accent]" + str(int(reactive_transition_damage)) + "[lightgray] " + damage_localized])
			reacts = true
	if not reacts:
		for entry in affinities:
			stats.append(["add", "Stat.affinities", entry])
		if affinities.size() > 0 and transition_damage != 0.0:
			stats.append(["add", "Stat.affinities", "/ [accent]" + str(int(transition_damage)) + " " + damage_localized])
	return {"stats": stats}

# UnlockableContent.checkStats() (N2686,
# UnlockableContent.java:145-150):
#     public void checkStats(){
#         if(!stats.intialized){
#             setStats();
#             stats.intialized = true;
#         }
#     }
# Lazy one-time initialization: setStats runs only
# when the flag is unset, and the flag ends set
# either way. The frame keeps the Java field
# spelling intialized. Fourth of the four N2686
# bundled methods. The empty base setStats itself
# is not ported.
static func source_unlockable_content_check_stats_state(stats_intialized: bool) -> Dictionary:
	return {"set_stats_called": not stats_intialized, "stats_intialized": true}

# UnlockableContent.setStats() (N2799,
# UnlockableContent.java:153-154): the empty base
# body -- no ops, the stats descriptor passes through
# by identity. Subclass overrides are other methods.
# Fifth of the six N2799 bundled methods, after
# checkStats (Java 145) in Java order.
# TRAP (empty base): calling it changes nothing, not
# even the intialized flag (checkStats owns that).
static func source_unlockable_content_set_stats_state(stats: Dictionary) -> Dictionary:
	return {"stats": stats, "ops": []}

# UnlockableContent.createIcons(MultiPacker) (N2799,
# UnlockableContent.java:166-168): the empty base
# body under CallSuper -- no ops, the packer passes
# through by identity, null included. Subclass
# overrides are other methods. Sixth of the six N2799
# bundled methods, after setStats (Java 153) in Java
# order.
# TRAP (empty base): no region is generated and the
# packer is never touched.
static func source_unlockable_content_create_icons_state(packer: Variant) -> Dictionary:
	return {"packer": packer, "ops": []}

# UnlockableContent.makeOutline(PageType,...)
# (N2801, UnlockableContent.java:170-184): outline
# generation for an atlas region. Frame: Pixmap/atlas
# descriptor -- register/get/outline/checkBleed/add/
# dispose are ops in Java order. Fourth of the six
# N2801 bundled methods, after createIcons (Java
# 166) in Java order.
# TRAP (short-circuit): packer.has is consulted only
# when makeNew; with makeNew false the outline is
# always regenerated under the plain region name.
# TRAP (guards): a non-atlas or not-found region is
# a silent no-op, reg_name stays null.
static func source_unlockable_content_make_outline_page_state(page: String, region: Dictionary, make_new: bool, outline_color: Variant, outline_radius: int, packer_has_outline: bool, register_outlined: bool, base: Variant, result: Variant) -> Dictionary:
	var ops: Array = []
	var reg_name: Variant = null
	var outlined: bool = false
	var has_checked: bool = false
	if region.get("is_atlas_region", false) and region.get("found", false):
		var region_name: String = region.get("name", "")
		var proceed: bool = not make_new
		if make_new:
			has_checked = true
			proceed = not packer_has_outline
		if proceed:
			reg_name = region_name + ("-outline" if make_new else "")
			ops.append({"op": "register_outlined", "name": reg_name, "result": register_outlined})
			if register_outlined:
				ops.append({"op": "packer_get", "region": region, "base": base})
				ops.append({"op": "outline", "base": base, "outline_color": outline_color, "outline_radius": outline_radius, "result": result})
				ops.append({"op": "check_bleed", "result": result})
				ops.append({"op": "packer_add", "page": page, "name": reg_name, "result": result})
				ops.append({"op": "dispose", "result": result})
				outlined = true
	return {"ops": ops, "reg_name": reg_name, "outlined": outlined, "has_checked": has_checked}

# UnlockableContent.makeOutline(MultiPacker,
# TextureRegion,String,Color,int) (N2801,
# UnlockableContent.java:186-194): the named-outline
# overload, always added on the main page. Frame:
# Pixmap/atlas descriptor, ops in Java order. Fifth
# of the six N2801 bundled methods, after the page
# overload (Java 170) in Java order.
# TRAP (no atlas test): unlike the page overload
# this one never checks AtlasRegion, only found().
# TRAP (short-circuit): registerOutlined is not
# consulted when the region is not found.
static func source_unlockable_content_make_outline_named_state(region: Dictionary, outline_name: String, outline_color: Variant, outline_radius: int, register_outlined: bool, base: Variant, result: Variant) -> Dictionary:
	var ops: Array = []
	var outlined: bool = false
	var register_called: bool = false
	if region.get("found", false):
		register_called = true
		ops.append({"op": "register_outlined", "name": outline_name, "result": register_outlined})
		if register_outlined:
			ops.append({"op": "packer_get", "region": region, "base": base})
			ops.append({"op": "outline", "base": base, "outline_color": outline_color, "outline_radius": outline_radius, "result": result})
			ops.append({"op": "check_bleed", "result": result})
			ops.append({"op": "packer_add", "page": "main", "name": outline_name, "result": result})
			ops.append({"op": "dispose", "result": result})
			outlined = true
	return {"ops": ops, "outlined": outlined, "register_called": register_called}

# UnlockableContent.makeOutline(MultiPacker,
# TextureRegion,String,Color) (N2801,
# UnlockableContent.java:196-198): pure delegate to
# the named overload with the hard-coded radius 4.
# Sixth of the six N2801 bundled methods, after the
# named overload (Java 186) in Java order.
static func source_unlockable_content_make_outline_delegate_state(region: Dictionary, outline_name: String, outline_color: Variant, register_outlined: bool, base: Variant, result: Variant) -> Dictionary:
	var named: Dictionary = source_unlockable_content_make_outline_named_state(region, outline_name, outline_color, 4, register_outlined, base, result)
	var ops: Array = [{"op": "make_outline_delegate", "outline_radius": 4}]
	ops.append_array(named.get("ops", []))
	return {"ops": ops, "outlined": named.get("outlined", false), "register_called": named.get("register_called", false), "outline_radius": 4}

# UnlockableContent.postInit() (N2687,
# UnlockableContent.java:98-105): defaults an unset
# database category to the content type name and an
# unset tag to the default tag, then unions the shown
# planets into the database tabs. The frame carries
# the fields (null when unset), the precomputed
# content type name and the two name lists; the super
# leg is the empty Content.postInit, not ported.
# First of the six N2687 bundled methods.
# TRAP (empty defaults): an empty string defaults
# exactly like null. TRAP (set union): tabs already
# present are not duplicated; inputs never mutate.
static func source_unlockable_content_post_init_state(database_category: Variant, database_tag: Variant, content_type_name: String, shown_planets: Array, database_tabs: Array) -> Dictionary:
	var category: Variant = database_category
	if category == null or category == "":
		category = content_type_name
	var tag: Variant = database_tag
	if tag == null or tag == "":
		tag = "default"
	var tabs: Array = database_tabs.duplicate()
	for planet in shown_planets:
		if planet not in tabs:
			tabs.append(planet)
	return {"database_category": category, "database_tag": tag, "database_tabs": tabs}

# UnlockableContent.afterPatch() (N2687,
# UnlockableContent.java:121-126): resets stats to a
# fresh empty Stats. The frame carries the
# intialized flag (Java spelling); the super leg is
# the empty Content.afterPatch, not ported. Second
# of the six N2687 bundled methods.
# TRAP (unconditional): the reset runs whatever the
# flag was, and each call returns a fresh list.
static func source_unlockable_content_after_patch_state(stats_intialized: bool) -> Dictionary:
	return {"stats_intialized": false, "stats": []}

# SectorPreset.initialize(Planet, int) (N2688,
# SectorPreset.java:70-72): delegates to the
# three-arg initialize with override false. The frame
# carries the preset fields, the planet descriptor,
# the sector index, the precomputed data presets
# map-or-null and the planet sector count. First of
# the six N2688 bundled methods.
# TRAP (delegation): override is always false here,
# so the data remap always applies when data exists.
static func source_sector_preset_initialize_state(name: String, file_name: Variant, generator_present: bool, planet: Variant, sector: int, data_presets: Variant, sectors_size: int) -> Dictionary:
	return source_sector_preset_initialize_override_state(name, file_name, generator_present, planet, sector, false, data_presets, sectors_size)

# SectorPreset.initialize(Planet, int, boolean)
# (N2688, SectorPreset.java:74-95): stores the
# planet, creates the generator when missing, keeps
# the original position, remaps the sector from
# planet data unless override, wraps it with the
# Java modulo and registers the preset. The frame
# carries the preset fields, the planet descriptor,
# the sector index, the override flag, the
# precomputed data presets map-or-null (the
# planet.getData result only) and the sector count.
# Second of the six N2688 bundled methods.
# TRAP (Java modulo): the remainder keeps the
# dividend sign, so -1 stays -1; the assigned
# sector is then index 0 but the preset call is
# skipped and the warning fires instead. TRAP
# (original position): stored before the remap.
static func source_sector_preset_initialize_override_state(name: String, file_name: Variant, generator_present: bool, planet: Variant, sector: int, override: bool, data_presets: Variant, sectors_size: int) -> Dictionary:
	var generator_created: bool = not generator_present
	var generator_file_name: Variant = null
	if generator_created:
		generator_file_name = name if file_name == null else file_name
	var resolved: int = sector
	if not override and data_presets != null:
		resolved = int(data_presets.get(name, sector))
	var remainder: int = absi(resolved) % sectors_size
	if resolved < 0:
		remainder = -remainder
	resolved = remainder
	var preset_called: bool = resolved != -1
	return {"planet": planet, "generator_created": generator_created, "generator_file_name": generator_file_name, "original_position": sector, "sector_index": resolved, "assigned_sector_index": 0 if resolved == -1 else resolved, "preset_called": preset_called, "preset_sector_index": resolved if preset_called else null, "warn_message": null if preset_called else "Preset '" + name + "' doesn't have a sector assigned."}

# SectorPreset.removeContent() (N2688,
# SectorPreset.java:98-103): clears the sector
# preset slot when it points at this preset. The
# frame carries sector presence and the identity
# check; the super leg is the empty
# Content.removeContent, not ported. Third of the
# six N2688 bundled methods.
# TRAP (identity): another preset in the slot, or
# no sector at all, leaves the slot untouched.
static func source_sector_preset_remove_content_state(sector_present: bool, sector_preset_is_self: bool) -> Dictionary:
	return {"sector_preset_cleared": sector_present and sector_preset_is_self}

# SectorPreset.init() (N2688, SectorPreset.java:
# 106-114): every shield sector gets this sector as
# its shield target. The frame carries the shield
# sector names and the sector descriptor; the super
# leg is the empty Content.init, not ported.
# Fourth of the six N2688 bundled methods.
# TRAP (order): assignments keep list order,
# duplicates included; a null sector is assigned
# as-is.
static func source_sector_preset_init_state(shield_sectors: Array, sector: Variant) -> Dictionary:
	var shield_targets: Array = []
	for other in shield_sectors:
		shield_targets.append([other, sector])
	return {"shield_targets": shield_targets}

# SectorPreset.loadIcon() (N2775,
# SectorPreset.java:116-120): Icon.terrain guard;
# present -> atlas_find descriptor (key
# "sector-" + name built in GD, terrain region
# fallback) and the found icon assigned to BOTH
# ui_icon and full_icon by identity; absent keeps
# both, no ops. After init (106) in Java order.
static func source_sector_preset_load_icon_state(terrain_present: bool, name: String, found_icon: Variant, ui_icon: Variant, full_icon: Variant) -> Dictionary:
	if terrain_present:
		return {"ui_icon": found_icon, "full_icon": found_icon, "ops": [{"op": "atlas_find", "key": "sector-" + name, "fallback": "terrain_region"}]}
	return {"ui_icon": ui_icon, "full_icon": full_icon, "ops": []}

# Liquid.init() (N2688, Liquid.java:83-98): gases
# always boil, get a copied transparent color that
# doubles as the gas color, and a default bar
# color. The frame carries the gas flag, boil
# point and the three colors; the super leg is the
# empty Content.init, not ported. Fifth of the six
# N2688 bundled methods.
# TRAP (gas identity): gasColor becomes the very
# color object, flagged in the envelope; barColor
# defaults only when unset. Non-gases pass through.
static func source_liquid_init_state(gas: bool, boil_point: float, color: Color, gas_color: Color, bar_color: Variant) -> Dictionary:
	if not gas:
		return {"boil_point": boil_point, "color": color, "gas_color": gas_color, "bar_color": bar_color, "gas_color_is_color": false}
	var new_color: Color = color
	new_color.a = 0.6
	var new_bar_color: Variant = bar_color
	if bar_color == null:
		new_bar_color = Color(new_color, 1.0)
	return {"boil_point": -1.0, "color": new_color, "gas_color": new_color, "bar_color": new_bar_color, "gas_color_is_color": true}

# StatusEffect.init() (N2688, StatusEffect.java:
# 81-86): runs the init block when one is set. The
# frame carries block presence (the default is a
# no-op runnable); the super leg is the empty
# Content.init, not ported. Sixth of the six N2688
# bundled methods.
# TRAP (null block): a null block is skipped
# silently; the default no-op still counts as run.
static func source_status_effect_init_state(initblock_present: bool) -> Dictionary:
	return {"initblock_ran": initblock_present}

# StatusEffect.init(Runnable) (N2701, StatusEffect.java:88-90):
#     public void init(Runnable run){
#         this.initblock = run;
#     }
# A setter: GD stores the token without invoking
# it (init() runs it later). TRAP: storing null
# clears initblock.
static func source_status_effect_init_runnable_state(run: Variant, previous_initblock: Variant) -> Dictionary:
	return {"initblock": run, "replaced": previous_initblock != null}

# StatusEffect.draw(Unit, float) (N2921,
# StatusEffect.java:203-205): backwards
# compatibility delegate descriptor; time is
# ignored completely and the virtual one-arg
# draw is forwarded with the unit untouched,
# null included. TRAP (reserved stem): the
# empty base one-arg body at Java 207-209 is
# NOT ported here, so an override may still
# throw on a null unit. Last StatusEffect
# method in this home.
static func source_status_effect_draw_timed_state(unit: Variant, _time: float, draw_throws: bool) -> Dictionary:
	var ops: Array = [["draw", unit]]
	if draw_throws:
		return {"ops": ops, "draw_called": true, "time_forwarded": false, "thrown_error": "DrawThrow", "thrown_stage": "draw_unit"}
	return {"ops": ops, "draw_called": true, "time_forwarded": false, "thrown_error": null, "thrown_stage": null}

# StatusEffect.draw(Unit) (N2950,
# StatusEffect.java:207-209): empty base body,
# absolute no-op for any unit including null.
# TRAP (asymmetry): the timed delegate above
# forwards to this virtual method, so an
# override may throw where the base cannot.
# Ops-descriptor pure-draw frame (precedent
# N2923/N2924). After the timed delegate
# (Java 203), before MapLocales (Java order).
static func source_status_effect_draw_state(_unit: Variant) -> Dictionary:
	return {"ops": [], "thrown_error": null, "thrown_stage": null}

# MapLocales.write(Json) (N2799, MapLocales.java:15-19):
# Json descriptor -- one writeValue op per locale
# entry in map iteration order, value typed StringMap
# with String elements. The frame carries the entries
# precomputed. Third of the six N2799 bundled
# methods, before read (Java 22) and copy (Java 35)
# in Java order.
# TRAP (identity): the value map is handed over by
# identity, never copied. TRAP (empty): no entries
# means no ops at all.
static func source_map_locales_write_state(entries: Array) -> Dictionary:
	var ops: Array = []
	for entry in entries:
		ops.append({"op": "write_value", "key": entry.get("key"), "value": entry.get("value"), "type": "StringMap", "element_type": "String"})
	return {"ops": ops, "count": entries.size()}

# MapLocales.read(Json,JsonValue) (N2799,
# MapLocales.java:22-32): Json descriptor -- each
# top-level value becomes a fresh StringMap of its
# children (child name to the readValue result),
# stored under the value name. The frame carries the
# values and readValue results precomputed. Fourth of
# the six N2799 bundled methods, after write
# (Java 15), before copy (Java 35) in Java order.
# TRAP (overwrite): a repeated child name and a
# repeated locale name both overwrite, the later one
# wins whole. TRAP (null value): a null readValue
# result is still stored under its child name.
static func source_map_locales_read_state(values: Array) -> Dictionary:
	var locales: Dictionary = {}
	for value in values:
		var map: Dictionary = {}
		for child in value.get("children", []):
			map[child.get("name")] = child.get("value")
		locales[value.get("name")] = map
	return {"locales": locales, "count": locales.size()}

# MapLocales.copy() (N2656, MapLocales.java:35-44):
#     public MapLocales copy(){
#         MapLocales out = new MapLocales();
#
#         for(var entry : this.entries()){
#             StringMap map = new StringMap();
#             map.putAll(entry.value);
#             out.put(entry.key, map);
#         }
#
#         return out;
#     }
# A deep copy of the locale maps -- a new MapLocales
# dict. The frame carries the locale maps
# precomputed; GD deep-copies with duplicate(true),
# so mutating the copy never touches the original.
# First of the six N2656 bundled methods (Java 35),
# before getProperty (Java 47) in Java order.
static func source_map_locales_copy_state(locales: Dictionary) -> Dictionary:
	return {"copy": locales.duplicate(true)}

# MapLocales.getProperty(String) (N2656, MapLocales.java:47-53):
#     public String getProperty(String key){
#         if(!containsProperty(currentLocale(), key)){
#             if(containsProperty("en", key)) return get("en").get(key);
#             if(bundle.has(key)) return bundle.get(key);
#             return "???" + key + "???";
#         }
#         return get(currentLocale()).get(key);
#     }
# The locale-fallback chain -- current locale, then
# English, then the bundle, else the "???" marker.
# The frame carries the two lookups and the bundle
# value precomputed; the containsProperty lookups
# and currentLocale() are separate ports (N2629,
# N2651). Second of the six N2656 bundled methods
# (Java 47), after copy (Java 35) in Java order.
static func source_map_locales_get_property_state(in_current_locale: bool, current_value: String, in_english: bool, english_value: String, bundle_present: bool, bundle_value: String, key: String) -> Dictionary:
	if not in_current_locale:
		if in_english:
			return {"property": english_value}
		if bundle_present:
			return {"property": bundle_value}
		return {"property": "???" + key + "???"}
	return {"property": current_value}

# MapLocales.getProperty(String, String) (N2656, MapLocales.java:56-61):
#     private String getProperty(String locale, String key){
#         if(!containsProperty(locale, key)){
#             if(containsProperty("en", key)) return get("en").get(key);
#             return "???" + key + "???";
#         }
#         return get(locale).get(key);
#     }
# The explicit-locale fallback chain -- the given
# locale, then English, else the "???" marker. No
# bundle branch, unlike the 1-arg overload. Private
# in Java -- ported as a GD function anyway, with
# the `_locale` suffix to keep the two overloads
# apart. Third of the six N2656 bundled methods
# (Java 56), after the 1-arg getProperty (Java 47)
# in Java order. NOT a twin of the 1-arg
# getProperty: different decl, different body.
static func source_map_locales_get_property_locale_state(in_locale: bool, locale_value: String, in_english: bool, english_value: String, key: String) -> Dictionary:
	if not in_locale:
		if in_english:
			return {"property": english_value}
		return {"property": "???" + key + "???"}
	return {"property": locale_value}

# MapLocales.containsProperty(String) (N2629, MapLocales.java:64-65):
#     public boolean containsProperty(String key){
#         return containsProperty(currentLocale(), key) || containsProperty("en", key);
#     }
# A pure OR over two precomputed bools: the key
# is present either in the current locale or in
# the English fallback. The frame carries the
# two lookups (MapLocales.java:68, the 2-arg
# containsProperty delegate, is a private
# internal delegate -- NOT ported) as
# in_current_locale and in_english -- never the
# live MapLocales. Second of the seven N2629
# bundled methods, the first MapLocales
# function in this file.
# TRAP (||, not &&): either bundle containing
# the key is enough.
static func source_map_locales_contains_property_state(in_current_locale: bool, in_english: bool) -> Dictionary:
	return {"contains": in_current_locale or in_english}

# MapLocales.containsProperty(String, String) (N2701, MapLocales.java:68-71):
#     private boolean containsProperty(String locale, String key){
#         if(!containsKey(locale)) return false;
#         return get(locale).containsKey(key);
#     }
# The private two-arg helper, body as written.
# TRAP (no fallback): NO English fallback here;
# that lives in the one-arg form. A missing locale
# is false, never an error.
static func source_map_locales_contains_property_locale_state(locales: Dictionary, locale: String, key: String) -> Dictionary:
	if not locales.has(locale):
		return {"contains": false}
	return {"contains": locales[locale].has(key)}

# MapLocales.getFormatted(String, Object...) (N2656, MapLocales.java:73-93):
#     public String getFormatted(String key, Object... args){
#         StringBuilder result = new StringBuilder();
#         if(!containsProperty(currentLocale(), key)){
#             if(containsProperty("en", key)){
#                 result.append(getProperty("en", key));
#             }else{
#                 return "???" + key + "???";
#             }
#         }else{
#             result.append(getProperty(currentLocale(), key));
#         }
#
#         for(var arg : args){
#             int placeholderIndex = result.indexOf("@");
#
#             if(placeholderIndex == -1) break;
#
#             result.replace(placeholderIndex, placeholderIndex + 1, arg.toString());
#         }
#
#         return result.toString();
#     }
# The `@` template substitution on precomputed
# strings -- the resolved property pattern comes
# in as base_text (the getProperty resolution is
# precomputed; the 2-arg getProperty port in this
# same slice models it); GD replaces each "@" with
# the next arg in order, breaking when no "@" is
# left. Fourth of the six N2656 bundled methods
# (Java 73), after containsProperty (Java 64) in
# Java order.
static func source_map_locales_get_formatted_state(base_text: String, args: Array) -> Dictionary:
	var result: String = base_text
	for arg in args:
		var placeholder_index: int = result.find("@")
		if placeholder_index == -1:
			break
		result = result.substr(0, placeholder_index) + str(arg) + result.substr(placeholder_index + 1)
	return {"formatted": result}

# MapLocales.currentLocale() (N2651, MapLocales.java:97-103):
#     // To handle default locale properly
#     public static String currentLocale(){
#         String locale = settings.getString("locale");
#         if(locale.equals("default")){
#             locale = Locale.getDefault().getLanguage();
#         }
#         return locale;
#     }
# Frame: the settings value and the default language
# are both precomputed strings (no live Locale or
# settings access in GD); GD only picks between
# them. Second of the thirteen N2651 bundled
# methods (MapLocales.java:97), right after
# containsProperty (MapLocales.java:64) in Java order.
static func source_map_locales_current_locale_state(locale_setting: String, default_language: String) -> Dictionary:
	return {"locale": default_language if locale_setting == "default" else locale_setting}

# ContentLoader.copy() (N2747, ContentLoader.java:43-55):
# shallow copy -- fresh initialization/name_map/per-type
# collections holding the same elements, while last_added,
# current_mod and temporary_mapper are shared by identity.
# Per-type arrays are indexed by content-type ordinal and
# assumed parallel, as in Java.
static func source_content_loader_copy_state(state: Dictionary) -> Dictionary:
	var content_map: Array = []
	var content_name_map: Array = []
	var source_map: Array = state.get("content_map", [])
	var source_name_map: Array = state.get("content_name_map", [])
	for i in range(source_map.size()):
		content_map.append(source_map[i].duplicate())
		content_name_map.append(source_name_map[i].duplicate())
	return {"copy": {"initialization": state.get("initialization", []).duplicate(), "last_added": state.get("last_added"), "current_mod": state.get("current_mod"), "temporary_mapper": state.get("temporary_mapper"), "name_map": state.get("name_map", {}).duplicate(), "content_map": content_map, "content_name_map": content_name_map}}

# ContentLoader.createBaseContent() (ContentLoader.java:58-74,
# N2812): the fifteen load delegates in exact Java order as
# a descriptor op list; a throw at one leg skips every
# later leg, completed counts the legs before it. After
# copy (43), before createModContent (77), Java order.
static func source_content_loader_create_base_content_state(throw_at: int, error: Variant) -> Dictionary:
	var legs: Array = ["unit_command_load_all", "team_entries_load", "items_load", "unit_stance_load_all", "status_effects_load", "liquids_load", "bullets_load", "unit_types_load", "blocks_load", "loadouts_load", "weathers_load", "planets_load", "sector_presets_load", "serpulo_tech_tree_load", "erekir_tech_tree_load"]
	var ops: Array = []
	for i in range(legs.size()):
		ops.append([legs[i]])
		if i == throw_at:
			return {"ops": ops, "throws": true, "error": error, "completed": i}
	return {"ops": ops, "throws": false, "error": null, "completed": legs.size()}

# ContentLoader.createModContent() (ContentLoader.java:77-81,
# N2776): mods-present flag precomputed; load_content
# delegate descriptor only when mods != null. After
# copy (43), before logContent (84), Java order.
static func source_content_loader_create_mod_content_state(mods_present: bool) -> Dictionary:
	if mods_present:
		return {"ops": [["load_content"]], "loaded": true}
	return {"ops": [], "loaded": false}


# ContentLoader.logContent() (ContentLoader.java:84-101,
# N2730): Frame: content descriptors plus type
# names precomputed; id-check throw and log
# lines as descriptors. Before getLastAdded (161).
static func source_content_loader_log_content_state(content_map: Array, type_names: Array) -> Dictionary:
	for arr in content_map:
		for i in range(arr.size()):
			var entry: Dictionary = arr[i]
			if int(entry.get("id", -1)) != i:
				return {"throws": true, "error": "Out-of-order IDs for content '" + str(entry.get("name", "")) + "' (expected " + str(i) + " but got " + str(entry.get("id")) + ")", "lines": [], "total": 0}
	var lines: Array = ["--- CONTENT INFO ---"]
	for k in range(content_map.size()):
		if k >= type_names.size():
			return {"throws": true, "error": "IndexOutOfBounds", "lines": lines, "total": 0}
		lines.append("[" + str(type_names[k]) + "]: loaded " + str(content_map[k].size()))
	var total := 0
	for k in range(type_names.size()):
		if k >= content_map.size():
			return {"throws": true, "error": "IndexOutOfBounds", "lines": lines, "total": total}
		total += content_map[k].size()
	lines.append("Total content loaded: " + str(total))
	lines.append("-------------------")
	return {"throws": false, "error": null, "lines": lines, "total": total}

# ContentLoader.init() (ContentLoader.java:104-109,
# N2776): initialize init/postInit delegates in Java
# order, logic_vars_init only when logicVars present,
# then fire ContentInitEvent. After logContent (84),
# before getLastAdded (161), Java order.
static func source_content_loader_init_state(logic_vars_present: bool) -> Dictionary:
	var ops: Array = [["initialize", "init"], ["initialize", "post_init"]]
	if logic_vars_present:
		ops.append(["logic_vars_init"])
	ops.append(["fire", "ContentInitEvent"])
	return {"ops": ops}


# ContentLoader.load() (ContentLoader.java:112-115,
# N2776): initialize loadIcon then load delegates.
# After init (104), before getLastAdded (161).
static func source_content_loader_load_state() -> Dictionary:
	return {"ops": [["initialize", "load_icon"], ["initialize", "load"]]}


# ContentLoader.initialize(Cons) (ContentLoader.java:118-137,
# N2812): an already-registered callable returns before any
# content is touched; otherwise contents run in type order,
# a mod content error is logged and handled and iteration
# continues, a vanilla error rethrows wrapped and the
# callable is never added; the add happens only after the
# full pass. After load (112), before loadColors (140),
# Java order.
static func source_content_loader_initialize_state(callable: Variant, already_initialized: bool, content_map: Array) -> Dictionary:
	if already_initialized:
		return {"ops": [], "throws": false, "error": null, "added": false, "called": 0}
	var ops: Array = []
	var called := 0
	for arr in content_map:
		for content in arr:
			var entry: Dictionary = content
			ops.append(["callable_get", entry.get("name")])
			called += 1
			if bool(entry.get("throws", false)):
				if bool(entry.get("mod_present", false)):
					ops.append(["log_err", entry.get("error")])
					ops.append(["handle_content_error", entry.get("name"), entry.get("error")])
				else:
					return {"ops": ops, "throws": true, "error": "RuntimeException: " + str(entry.get("error")), "added": false, "called": called}
	ops.append(["initialization_add", callable])
	return {"ops": ops, "throws": false, "error": null, "added": true, "called": called}

# ContentLoader.loadColors() (ContentLoader.java:140-158,
# N2812): Pixmap-frame -- row-zero colors by block index;
# indices at or past the block count are never read, a
# short pixel row reads 0, colors 0 and 255 are skipped,
# squareSprite is the strict alpha > 0.5 test before alpha
# is forced to 1; dispose then the color-mapper load.
# After initialize (118), before getLastAdded (161),
# Java order.
static func source_content_loader_load_colors_state(pixmap_width: int, pixels: Array, blocks_size: int) -> Dictionary:
	var ops: Array = [["pixmap_new", "sprites/block_colors.png"]]
	var colors: Array = []
	var skipped: Array = []
	for i in range(pixmap_width):
		if blocks_size > i:
			var color := int(pixels[i]) if i < pixels.size() else 0
			if color == 0 or color == 255:
				skipped.append(i)
				continue
			var alpha := float(color & 255) / 255.0
			var map_color: Array = [float((color >> 24) & 255) / 255.0, float((color >> 16) & 255) / 255.0, float((color >> 8) & 255) / 255.0, 1.0]
			colors.append({"index": i, "map_color": map_color, "square_sprite": alpha > 0.5, "has_color": true})
	ops.append(["pixmap_dispose"])
	ops.append(["color_mapper_load"])
	return {"ops": ops, "colors": colors, "skipped": skipped}

# ContentLoader.getLastAdded() (N2607, ContentLoader.java:161-163):
#     public @Nullable Content getLastAdded(){
#         return lastAdded;
#     }
# A one-line passthrough: the frame carries the
# last-added content as its name String or null
# (lastAdded is @Nullable, ContentLoader.java:33
# -- the C8-25 F18 design: Content is
# represented by name String or null, no live
# Content object crosses the frame). Null means
# no content was added yet. First of the five
# N2607 bundled methods (Java 161), before
# transformName. This function ports ONLY
# getLastAdded: it does not touch removeLast()
# (ContentLoader.java:166-174, live state
# surgery on exception).
static func source_content_loader_get_last_added_state(last_added) -> Dictionary:
	return {"last_added": last_added}

# ContentLoader.removeLast() (ContentLoader.java:166-174, N2703):
# Frame: state {content_map, content_name_map, name_map,
# last_added, current_mod} by type ordinal; content
# descriptor {name, type_ordinal, is_mappable, minfo};
# identity via is_same. Peek identity decides the pop;
# only the per-type name map loses a mappable name --
# the global name_map keeps it, and last_added is NOT
# cleared. Empty seq with last_added set is the Java
# peek throw, returned as an error descriptor.
static func source_content_loader_remove_last_state(state: Dictionary) -> Dictionary:
	var last_added = state.get("last_added")
	if last_added == null:
		return {"state": state, "removed": false, "error": null}
	var seq: Array = state["content_map"][last_added["type_ordinal"]]
	if seq.is_empty():
		return {"state": state, "removed": false, "error": "peek on empty content seq"}
	if not is_same(seq[seq.size() - 1], last_added):
		return {"state": state, "removed": false, "error": null}
	seq.pop_back()
	if last_added.get("is_mappable", false):
		state["content_name_map"][last_added["type_ordinal"]].erase(last_added["name"])
	return {"state": state, "removed": true, "error": null}

# ContentLoader.handleContent(Content)
# (ContentLoader.java:175-178, N2703):
# Sets last_added, then appends to the per-type seq.
# Name maps are not touched here.
static func source_content_loader_handle_content_state(content: Dictionary, state: Dictionary) -> Dictionary:
	state["last_added"] = content
	state["content_map"][content["type_ordinal"]].append(content)
	return {"state": state, "last_added": content}

# ContentLoader.setCurrentMod(LoadedMod)
# (ContentLoader.java:180-182, N2699):
# Frame: LoadedMod descriptor token stored by identity;
# null clears the current mod.
static func source_content_loader_set_current_mod_state(mod: Variant, state: Dictionary) -> Dictionary:
	state["current_mod"] = mod
	return {"state": state, "current_mod": state["current_mod"]}

# ContentLoader.transformName(String) (N2553, ContentLoader.java:184-186):
#     public String transformName(String name){
#         return currentMod == null ? name : currentMod.name + "-" + name;
#     }
# A pure function on the frame: current_mod_name is
# the current mod name, precomputed from currentMod
# (ContentLoader.java:30, `private @Nullable
# LoadedMod currentMod`; LoadedMod.name is `public
# final String name` at Mods.java:1263) -- null when
# currentMod == null, else the mod name string.
# Only the mod name is read here, so the frame
# carries the name, not the whole LoadedMod.
# TRAP (null mod): currentMod == null returns the
# name unchanged -- no prefix, no "-" added. TRAP
# (dash): with a mod set the result is modName +
# "-" + name -- the dash appears only when a mod
# is set. TRAP (empty name): name may be the empty
# string -- the prefix still applies with a mod
# ("" -> "modName-"), and a null mod still returns
# "" unchanged. TRAP (empty mod name): the Java
# test is currentMod == null, NOT the mod name
# being empty -- an empty-string mod name still
# prefixes "-" ("" + "-" + name = "-name").
static func source_content_loader_transform_name_state(name: String, current_mod_name) -> Dictionary:
	if current_mod_name == null:
		return {"transformed_name": name}
	return {"transformed_name": current_mod_name + "-" + name}

# ContentLoader.handleMappableContent(MappableContent)
# (ContentLoader.java:188-207, N2703):
# Duplicate name in the per-type map pops the peek only
# when it is the same object, then throws -- returned
# as an error descriptor. Under a current mod, minfo
# mod is assigned and a null source_file defaults to
# the content name. Success puts into both name maps.
static func source_content_loader_handle_mappable_content_state(content: Dictionary, state: Dictionary) -> Dictionary:
	var ordinal: int = content["type_ordinal"]
	if state["content_name_map"][ordinal].has(content["name"]):
		var list: Array = state["content_map"][ordinal]
		if list.size() > 0 and is_same(list[list.size() - 1], content):
			list.pop_back()
		return {"state": state, "error": "Two content objects defined with the same name: '" + content["name"] + "'"}
	if state.get("current_mod") != null:
		content["minfo"]["mod"] = state["current_mod"]
		if content["minfo"].get("source_file") == null:
			content["minfo"]["source_file"] = content["name"]
	state["content_name_map"][ordinal][content["name"]] = content
	state["name_map"][content["name"]] = content
	return {"state": state, "error": null}

# ContentLoader.setTemporaryMapper(MappableContent[][])
# (ContentLoader.java:209-211, N2699):
# Frame: mapper descriptor (Array of per-type Arrays, or
# null) stored by identity, never copied.
static func source_content_loader_set_temporary_mapper_state(temporary_mapper: Variant, state: Dictionary) -> Dictionary:
	state["temporary_mapper"] = temporary_mapper
	return {"state": state, "temporary_mapper": state["temporary_mapper"]}

# ContentLoader.byName(String) (N2555, ContentLoader.java:214-216):
#     /** @return the last registered content with the specified name. Note that the content loader makes no attempt to resolve name conflicts. This method can be unreliable. */
#     public @Nullable MappableContent byName(String name){
#         return nameMap.get(name);
#     }
# A pure lookup on the frame: name_map is the global
# nameMap (ContentLoader.java:30,
# ObjectMap<String, MappableContent>, every content
# type in one map), modeled as a Dictionary name ->
# content identifier (string), passed in as a
# precomputed input. The returned content is the
# element itself (passthrough -- Java returns the
# reference). TRAP (no null-check): Java calls
# nameMap.get(name) directly -- a null name returns
# null because no null key is ever put in the map
# (content names are non-null strings), NOT because
# of a guard, so the GD function keeps no guard.
# TRAP (no fallback): unlike getByName (N2554),
# byName never consults the legacy-name fallback --
# a legacy name like "water" returns null when it
# is absent from nameMap. TRAP (unreliable): the
# Java docstring warns the method "can be
# unreliable" -- it makes no attempt to resolve
# name conflicts; the last registered content with
# a name wins (nameMap.put overwrites), and that is
# a property of the precomputed frame, not of this
# function. TRAP (global map): nameMap holds every
# content type in one map, unlike the per-type
# contentNameMap of getByName -- a block name and
# an item name both resolve through the same lookup,
# with no type distinction. This slice is CLEAN --
# its body is 0-hit in the ledger, no twin-register.
static func source_content_loader_by_name_state(name, name_map: Dictionary) -> Dictionary:
	return {"content": name_map.get(name)}

# ContentLoader.getContentMap() (N2607, ContentLoader.java:218-220):
#     public Seq<Content>[] getContentMap(){
#         return contentMap;
#     }
# A one-line passthrough: the frame carries the
# whole contentMap (Seq<Content>[] at
# ContentLoader.java:29, indexed by
# ContentType.ordinal()) as a precomputed
# flattened Array -- one entry per type, each an
# Array of content identifiers in id order.
# Java returns the reference, not a copy, so
# the GD function returns the input Array
# itself (alias -- mutating it mutates the
# frame, the N2558 getBy precedent). Second of
# the five N2607 bundled methods (Java 218),
# between byName and getByName. This function
# ports ONLY getContentMap: it does not touch
# each() (ContentLoader.java:222-226, a live
# callback iteration).
static func source_content_loader_get_content_map_state(content_map: Array) -> Dictionary:
	return {"content_map": content_map}

# ContentLoader.each(Cons<Content>)
# (ContentLoader.java:222-226, N2703):
# Ordinal-major, then seq order. The visited-order
# list replaces the Cons callback, never invoked.
static func source_content_loader_each_state(content_map: Array) -> Dictionary:
	var visited: Array = []
	for seq in content_map:
		for content in seq:
			visited.append(content)
	return {"visited": visited}

# ContentLoader.getByName(ContentType, String) (N2554, ContentLoader.java:228-240):
#     public <T extends MappableContent> T getByName(ContentType type, String name){
#         if(name == null) return null;
#         var map = contentNameMap[type.ordinal()];
#         if(map == null) return null;
#         //load fallbacks
#         if(type == ContentType.block){
#             name = SaveVersion.modContentNameMap.get(name, name);
#         }
#         return (T)map.get(name);
#     }
# A pure lookup on the frame: name_map is the
# per-type contentNameMap entry (ContentLoader.java:28,
# ObjectMap<String, MappableContent>[] indexed by
# ContentType.ordinal()), modeled as a Dictionary
# name -> content identifier (string), or null when
# the per-type map is absent; fallback_map is the
# static modContentNameMap (SaveFileReader.java:70),
# a Dictionary of legacy -> current block names,
# passed in as a precomputed input. The returned
# content is the element itself (passthrough --
# Java returns the reference). TRAP (null name):
# name == null returns null BEFORE anything else,
# even before touching the map. TRAP (null map): a
# null per-type map returns null, a separate branch
# after the name check. TRAP (fallback): the
# legacy-name fallback applies ONLY when type ==
# ContentType.block -- ordinal 1, the second
# declared constant in ContentType.java -- other
# types never consult the fallback even when the
# name is in the table. TRAP (default keeps name):
# modContentNameMap.get(name, name) keeps the name
# itself when absent from the table -- it never
# returns null. TRAP (missing name): a name absent
# from the per-type map returns null (ObjectMap.get
# default). The guard literal `if(name == null)
# return null;` also appears in N2331
# (SoundControl.findMusic) as a shared generic
# literal, NOT a twin -- this slice is CLEAN.
static func source_content_loader_get_by_name_state(type_ordinal: int, name, name_map, fallback_map: Dictionary) -> Dictionary:
	if name == null:
		return {"content": null}
	if name_map == null:
		return {"content": null}
	if type_ordinal == 1:
		name = fallback_map.get(name, name)
	return {"content": name_map.get(name)}

# ContentLoader.getByID(ContentType, int) (N2551, ContentLoader.java:242-259):
#     public <T extends Content> T getByID(ContentType type, int id){
#         if(temporaryMapper != null && temporaryMapper[type.ordinal()] != null && temporaryMapper[type.ordinal()].length != 0){
#             //-1 = invalid content
#             if(id < 0){
#                 return null;
#             }
#             if(temporaryMapper[type.ordinal()].length <= id || temporaryMapper[type.ordinal()][id] == null){
#                 return (T)contentMap[type.ordinal()].get(0); //default value is always ID 0
#             }
#             return (T)temporaryMapper[type.ordinal()][id];
#         }
#         if(id >= contentMap[type.ordinal()].size || id < 0){
#             return null;
#         }
#         return (T)contentMap[type.ordinal()].get(id);
#     }
# A pure lookup on the frame: content_map is the full
# contentMap (ContentLoader.java:29, Seq<Content>[]
# indexed by ContentType.ordinal()), each entry an
# Array of content identifiers (strings) for that
# type in id order; temporary_mapper is null or an
# Array indexed by ordinal whose entries are null or
# an Array of content identifiers (which may contain
# nulls) -- the MappableContent[][] of
# ContentLoader.java:31, held only while a data
# patcher maps ids. The returned content is the
# element itself (passthrough -- Java returns the
# reference). TRAP (activation): the mapper branch
# fires only when ALL THREE hold -- mapper != null,
# mapper[type] != null, length != 0 -- so a per-type
# mapper of [] or a null per-type entry falls through
# to the normal branch. TRAP (fallback): inside the
# mapper branch an id past the length OR a null
# element returns content_map[type][0] (default ID
# 0), NOT null -- unlike the normal branch, where
# id >= size or id < 0 returns null. TRAP (negative
# id): id < 0 returns null even inside the mapper
# branch, before the fallback is considered.
# ContentType ordinals follow the declaration order
# in ctype/ContentType.java (item=0, block=1,
# bullet=3, liquid=4, unit=6, team=15) and are
# passed here as a plain int, never inferred.
static func source_content_loader_get_by_id_state(type_ordinal: int, id: int, content_map: Array, temporary_mapper) -> Dictionary:
	if temporary_mapper != null and temporary_mapper[type_ordinal] != null and temporary_mapper[type_ordinal].size() != 0:
		var mapped: Array = temporary_mapper[type_ordinal]
		if id < 0:
			return {"content": null}
		if mapped.size() <= id or mapped[id] == null:
			return {"content": content_map[type_ordinal][0]}
		return {"content": mapped[id]}
	var contents: Array = content_map[type_ordinal]
	if id >= contents.size() or id < 0:
		return {"content": null}
	return {"content": contents[id]}

# ContentLoader.getBy(ContentType) (N2558, ContentLoader.java:261-263):
#     public <T extends Content> Seq<T> getBy(ContentType type){
#         return (Seq<T>)contentMap[type.ordinal()];
#     }
# A pure passthrough on the frame: content_map is the full
# contentMap (ContentLoader.java:29, Seq<Content>[]
# indexed by ContentType.ordinal()), each entry an
# Array of content identifiers (strings) for that
# type in id order. The returned Seq is the element
# itself (passthrough -- Java returns the reference,
# not a copy), so the frame returns the input Array
# as-is. TRAP (no bounds-check): an ordinal outside
# the array is a Java ArrayIndexOutOfBounds, NOT
# null -- the GD function keeps no guard. TRAP
# (alias): the returned Array is the frame entry
# itself -- mutating it mutates the frame.
# ContentType ordinals follow the declaration order
# in ctype/ContentType.java (item=0, block=1,
# bullet=3, liquid=4, unit=6, team=15) and are
# passed here as a plain int, never inferred.
static func source_content_loader_get_by_state(type_ordinal: int, content_map: Array) -> Dictionary:
	return {"contents": content_map[type_ordinal]}

# ContentLoader.getNamesBy(ContentType) (N2560, ContentLoader.java:265-267):
#     public <T extends Content> ObjectMap<String, T> getNamesBy(ContentType type){
#         return (ObjectMap<String, T>)contentNameMap[type.ordinal()];
#     }
# A pure passthrough on the frame: content_name_map
# is the full contentNameMap (ContentLoader.java:28,
# ObjectMap<String, MappableContent>[] indexed by
# ContentType.ordinal()), each entry a Dictionary
# name -> content identifier (strings) for that
# type, or null when the per-type map is absent.
# The returned ObjectMap is the element itself
# (passthrough -- Java returns the reference, not
# a copy), so the frame returns the input Dictionary
# as-is. TRAP (no bounds-check): an ordinal outside
# the array is a Java ArrayIndexOutOfBounds, NOT
# null -- the GD function keeps no guard. TRAP
# (alias): the returned Dictionary is the frame
# entry itself -- mutating it mutates the frame.
# TRAP (null slot): the ctor allocates the array
# but a slot stays null until that type is loaded
# (which is why getByName guards it in N2554);
# getNamesBy returns the null through. ContentType
# ordinals follow the declaration order in
# ctype/ContentType.java (item=0, block=1, bullet=3,
# liquid=4, unit=6, team=15) and are passed here as
# a plain int, never inferred.
static func source_content_loader_get_names_by_state(type_ordinal: int, content_name_map: Array) -> Dictionary:
	return {"names": content_name_map[type_ordinal]}

# ContentLoader.remove(Content)
# (ContentLoader.java:270-280, N2703):
# Null is a no-op without removeContent. Non-null
# removes by identity from the per-type seq (ordered
# shift), drops the per-type name entry, drops the
# global name entry only when it points at the same
# object, and always calls removeContent -- flagged
# as remove_content_called, callee not ported.
static func source_content_loader_remove_state(content, state: Dictionary) -> Dictionary:
	if content == null:
		return {"state": state, "remove_content_called": false}
	var ordinal: int = content["type_ordinal"]
	var seq: Array = state["content_map"][ordinal]
	for i in range(seq.size()):
		if is_same(seq[i], content):
			seq.remove_at(i)
			break
	if content.get("is_mappable", false):
		state["content_name_map"][ordinal].erase(content["name"])
		if is_same(state["name_map"].get(content["name"]), content):
			state["name_map"].erase(content["name"])
	return {"state": state, "remove_content_called": true}

# ContentLoader.blocks() (N2566, ContentLoader.java:284-286):
#     public Seq<Block> blocks(){
#         return getBy(ContentType.block);
#     }
# A pure delegate into source_content_loader_get_by_state
# (N2558) with the type ordinal fixed to 1 (block --
# ContentType.java declares item=0, block=1, the
# second declared constant). NO logic is copied: the
# passthrough of the Seq reference, the lack of a
# bounds-check on the ordinal and the id order of the
# elements all live in the callee. If the callee
# changes, this delegate follows it with no edit of
# its own -- the N2552 precedent
# (Version.isAtLeast(String) delegating into N2548).
# TRAP (id order): loadColors()
# (ContentLoader.java:143, `if(blocks().size > i){`)
# indexes blocks() by block id to assign mapColor,
# so the first element is the id-0 block. TRAP
# (alias): the returned Seq IS the frame entry --
# mutating it mutates the frame. TRAP (Seq, not a
# Block): blocks() returns the whole Seq<Block>,
# unlike block(int)/block(String) which return one
# Block. No overload exists, so no `_int`/`_string`
# suffix is needed.
static func source_content_loader_blocks_state(content_map: Array) -> Dictionary:
	return source_content_loader_get_by_state(1, content_map)

# ContentLoader.block(int) (N2559, ContentLoader.java:288-290):
#     public Block block(int id){
#         return getByID(ContentType.block, id);
#     }
# A pure delegate into source_content_loader_get_by_id_state
# (N2551) with the type ordinal fixed to 1 (block --
# ContentType.java declares item=0, block=1, the
# second declared constant). NO logic is copied: the
# mapper activation triple-condition, the fallback to
# contentMap[1][0] (default ID 0) and the negative-id
# null all live in the callee. If the callee changes,
# this delegate follows it with no edit of its own --
# the N2552 precedent (Version.isAtLeast(String)
# delegating into N2548). TRAP (inherited id
# semantics): normal branch -- id < 0 or id >= size
# returns null; mapper branch -- id < 0 returns null,
# an id past the mapped length OR a null mapped
# element returns contentMap[1][0], NOT null. TRAP
# (no name fallback): block(int) goes through
# getByID, which never consults the legacy-name
# modContentNameMap that getByName (N2554) uses --
# only the numeric id matters. The `_int` suffix is
# mandatory: block(String) (ContentLoader.java:292-294)
# delegates into getByName and is a separate slot.
static func source_content_loader_block_int_state(id: int, content_map: Array, temporary_mapper) -> Dictionary:
	return source_content_loader_get_by_id_state(1, id, content_map, temporary_mapper)

# ContentLoader.block(String) (N2597, ContentLoader.java:292-294):
#     public Block block(String name){
#         return getByName(ContentType.block, name);
#     }
# A pure delegate into source_content_loader_get_by_name_state
# (N2554) with the type ordinal fixed to 1 (block --
# ContentType.java declares item=0, block=1, the
# second declared constant). NO logic is copied: the
# null-name guard, the null-map guard, the
# block-only fallback and the map lookup all live in
# the callee. If the callee changes, this delegate
# follows it with no edit of its own -- the N2552
# precedent (Version.isAtLeast(String) delegating
# into N2548). TRAP (the ONLY delegate the fallback
# applies to): the callee remaps the name through
# the legacy-name table BEFORE the lookup when the
# type is block -- water becomes shallow-water,
# craters becomes crater-stone, slag becomes
# molten-slag (SaveFileReader.java:70-76); a name
# absent from the table keeps itself. TRAP (no
# fallback for others): every other getByName
# delegate fixes a non-block type, so the fallback
# never fires for them -- only block(String) sees
# the remap. TRAP (sibling): block(int)
# (ContentLoader.java:288-290) is a DIFFERENT
# method delegating into getByID (N2551) -- the
# `_string` suffix is mandatory.
static func source_content_loader_block_string_state(name, name_map, fallback_map: Dictionary) -> Dictionary:
	return source_content_loader_get_by_name_state(1, name, name_map, fallback_map)

# ContentLoader.items() (N2816, ContentLoader.java:296-298):
#     public Seq<Item> items(){
#         return getBy(ContentType.item);
#     }
# A pure delegate into source_content_loader_get_by_state
# (N2558) with the type ordinal fixed to 0 (item -- the
# first ContentType constant). NO logic is copied: the
# passthrough of the Seq reference and the id order live
# in the callee. TRAP (alias): the returned Array IS
# content_map[0] -- mutating it mutates the frame. TRAP
# (Seq, not an Item): items() returns the whole
# Seq<Item>, unlike item(int)/item(String) which return
# one Item; item(int) stays twin-pending via N1468.
static func source_content_loader_items_state(content_map: Array) -> Dictionary:
	return source_content_loader_get_by_state(0, content_map)


# ContentLoader.item(int) (N2866, ContentLoader.java:300-302):
# twin-register via N1468 (decl owned there). Pure delegate
# into get_by_id with ordinal 0 (item), like liquid(int).
static func source_content_loader_item_int_state(id: int, content_map: Array, temporary_mapper) -> Dictionary:
	return source_content_loader_get_by_id_state(0, id, content_map, temporary_mapper)

# ContentLoader.item(String) (N2564, ContentLoader.java:304-306):
#     public Item item(String name){
#         return getByName(ContentType.item, name);
#     }
# A pure delegate into source_content_loader_get_by_name_state
# (N2554) with the type ordinal fixed to 0 (item --
# ContentType.java declares item=0, the first
# declared constant). NO logic is copied: the
# null-name guard, the null-map guard, the
# block-only fallback and the map lookup all live in
# the callee. If the callee changes, this delegate
# follows it with no edit of its own -- the N2552
# precedent (Version.isAtLeast(String) delegating
# into N2548). TRAP (inherited name semantics):
# name == null returns null before anything else; a
# null per-type map returns null; the legacy-name
# fallback applies ONLY when type ==
# ContentType.block -- here the type is always
# item, so the fallback NEVER applies (unlike
# block(String), where it always applies); a name
# absent from the fallback keeps itself, and a name
# absent from the per-type map returns null. TRAP
# (no fallback): "water" stays "water" and resolves
# through the item map, never remapped to
# "shallow-water". The `_string` suffix is
# mandatory: item(int) (ContentLoader.java:300-302)
# delegates into getByID and is a DIFFERENT method
# -- it is TWIN-PENDING via N1468, NOT ported here.
static func source_content_loader_item_string_state(name, name_map, fallback_map: Dictionary) -> Dictionary:
	return source_content_loader_get_by_name_state(0, name, name_map, fallback_map)

# ContentLoader.liquid(int) (N2562, ContentLoader.java:312-314):
#     public Liquid liquid(int id){
#         return getByID(ContentType.liquid, id);
#     }
# A pure delegate into source_content_loader_get_by_id_state
# (N2551) with the type ordinal fixed to 4 (liquid --
# ContentType.java declares item=0, block=1,
# mech_UNUSED=2, bullet=3, liquid=4, the fifth
# declared constant). NO logic is copied: the
# mapper activation triple-condition, the fallback to
# contentMap[4][0] (default ID 0) and the negative-id
# null all live in the callee. If the callee changes,
# this delegate follows it with no edit of its own --
# the N2552 precedent (Version.isAtLeast(String)
# delegating into N2548). TRAP (inherited id
# semantics): normal branch -- id < 0 or id >= size
# returns null; mapper branch -- id < 0 returns null,
# an id past the mapped length OR a null mapped
# element returns contentMap[4][0], NOT null. TRAP
# (no name fallback): liquid(int) goes through
# getByID, which never consults the legacy-name
# modContentNameMap that getByName (N2554) uses --
# only the numeric id matters. The `_int` suffix is
# mandatory: liquid(String) (ContentLoader.java:316-318)
# delegates into getByName and was already ported,
# bundled, inside N1999 (liquids() + liquid(String)).
static func source_content_loader_liquid_int_state(id: int, content_map: Array, temporary_mapper) -> Dictionary:
	return source_content_loader_get_by_id_state(4, id, content_map, temporary_mapper)

# ContentLoader.bullets() (N2596, ContentLoader.java:320-322):
#     public Seq<BulletType> bullets(){
#         return getBy(ContentType.bullet);
#     }
# A pure delegate into source_content_loader_get_by_state
# (N2558) with the type ordinal fixed to 3 (bullet --
# ContentType.java declares item=0, block=1,
# mech_UNUSED=2, bullet=3, the fourth declared
# constant). NO logic is copied: the passthrough of
# the Seq reference, the lack of a bounds-check on
# the ordinal and the id order of the elements all
# live in the callee. If the callee changes, this
# delegate follows it with no edit of its own -- the
# N2552 precedent (Version.isAtLeast(String)
# delegating into N2548). TRAP (fixed ordinal): the
# delegate fixes the ordinal to 3 -- bullets()
# always returns the bullet Seq, never another
# type's Seq. TRAP (id order): the Seq is indexed
# by content id, so the first element is the id-0
# bullet ("placeholder", Bullets.java:11). TRAP
# (alias): the returned Seq IS the frame entry --
# mutating it mutates the frame. TRAP (Seq, not a
# BulletType): bullets() returns the whole
# Seq<BulletType>, unlike bullet(int)
# (ContentLoader.java:324-326) which returns one
# BulletType. TRAP (unchecked generic): bullets()
# declares Seq<BulletType> but getBy returns
# Seq<Content> -- the delegate follows blocks()
# and does NOT cast. No overload exists, so no
# `_int`/`_string` suffix is needed. NOTE (the
# N2580 lesson): draft C8-24 §1 says bullets sits
# between item_string and liquid_int -- that is
# WRONG by Java order (320 > 312); the file
# follows the actual Java lines, so bullets sits
# between liquid_int and status_effects.
static func source_content_loader_bullets_state(content_map: Array) -> Dictionary:
	return source_content_loader_get_by_state(3, content_map)

# ContentLoader.bullet(int) (N2607, ContentLoader.java:324-326):
#     public BulletType bullet(int id){
#         return getByID(ContentType.bullet, id);
#     }
# A pure delegate into source_content_loader_get_by_id_state
# (N2551) with the type ordinal fixed to 3 (bullet --
# ContentType.java declares item=0, block=1,
# mech_UNUSED=2, bullet=3, the fourth declared
# constant). NO logic is copied: the mapper
# activation triple-condition, the fallback to
# contentMap[3][0] (default ID 0) and the
# negative-id null all live in the callee. If
# the callee changes, this delegate follows it
# with no edit of its own -- the N2552 precedent
# (Version.isAtLeast(String) delegating into
# N2548). TRAP (inherited id semantics):
# normal branch -- id < 0 or id >= size returns
# null; mapper branch -- id < 0 returns null,
# an id past the mapped length OR a null mapped
# element returns contentMap[3][0], NOT null.
# TRAP (no name fallback): bullet(int) goes
# through getByID, which never consults the
# legacy-name modContentNameMap that getByName
# (N2554) uses -- only the numeric id matters.
# The `_int` suffix follows the getByID delegate
# family (block(int) N2559, liquid(int) N2562).
# Third of the five N2607 bundled methods
# (Java 324), between bullets() and
# statusEffects(). This function ports ONLY
# bullet(int).
static func source_content_loader_bullet_int_state(id: int, content_map: Array, temporary_mapper) -> Dictionary:
	return source_content_loader_get_by_id_state(3, id, content_map, temporary_mapper)

# ContentLoader.statusEffects() (N2569, ContentLoader.java:328-330):
#     public Seq<StatusEffect> statusEffects(){
#         return getBy(ContentType.status);
#     }
# A pure delegate into source_content_loader_get_by_state
# (N2558) with the type ordinal fixed to 5 (status --
# ContentType.java:16 declares status as the sixth
# constant: item=0, block=1, mech_UNUSED=2, bullet=3,
# liquid=4, status=5). NO logic is copied: the
# passthrough of the Seq reference, the lack of a
# bounds-check on the ordinal and the id order of the
# elements all live in the callee. If the callee
# changes, this delegate follows it with no edit of
# its own -- the N2552 precedent
# (Version.isAtLeast(String) delegating into N2548).
# TRAP (fixed ordinal): the delegate fixes the
# ordinal to 5 -- statusEffects() always returns the
# status Seq, never another type's Seq. TRAP (id
# order): the Seq is indexed by content id, so the
# first element is the id-0 status effect. TRAP
# (alias): the returned Seq IS the frame entry --
# mutating it mutates the frame. TRAP (Seq, not a
# StatusEffect): statusEffects() returns the whole
# Seq<StatusEffect>, unlike statusEffect(String)
# (N2567) which returns one StatusEffect. No
# overload exists, so no `_int`/`_string` suffix is
# needed.
static func source_content_loader_status_effects_state(content_map: Array) -> Dictionary:
	return source_content_loader_get_by_state(5, content_map)

# ContentLoader.statusEffect(String) (N2567, ContentLoader.java:332-334):
#     public StatusEffect statusEffect(String name){
#         return getByName(ContentType.status, name);
#     }
# A pure delegate into source_content_loader_get_by_name_state
# (N2554) with the type ordinal fixed to 5 (status --
# ContentType.java:16 declares status as the sixth
# constant: item=0, block=1, mech_UNUSED=2, bullet=3,
# liquid=4, status=5). NO logic is copied: the
# null-name guard, the null-map guard, the block-only
# fallback and the map lookup all live in the callee.
# If the callee changes, this delegate follows it with
# no edit of its own -- the N2552 precedent
# (Version.isAtLeast(String) delegating into N2548).
# TRAP (inherited name semantics): name == null
# returns null before anything else; a null per-type
# map returns null; the legacy-name fallback applies
# ONLY when type == ContentType.block -- here the type
# is always status, so the fallback NEVER applies
# (unlike block(String), where it always applies); a
# name absent from the fallback keeps itself, and a
# name absent from the per-type map returns null.
# TRAP (no overload): statusEffect has NO int
# overload -- only one `statusEffect(` appears in
# ContentLoader.java -- so NO `_string` suffix is
# needed, unlike item/unit/block/liquid. TRAP (one
# content, not a Seq): statusEffect(String) returns a
# single StatusEffect (a MappableContent), unlike
# statusEffects() (ContentLoader.java:328-330) which
# returns the whole Seq<StatusEffect>.
static func source_content_loader_status_effect_state(name, name_map, fallback_map: Dictionary) -> Dictionary:
	return source_content_loader_get_by_name_state(5, name, name_map, fallback_map)

# ContentLoader.sectors() (N2572, ContentLoader.java:336-338):
#     public Seq<SectorPreset> sectors(){
#         return getBy(ContentType.sector);
#     }
# A pure delegate into source_content_loader_get_by_state
# (N2558) with the type ordinal fixed to 9 (sector --
# ContentType.java declares item=0, block=1,
# mech_UNUSED=2, bullet=3, liquid=4, status=5,
# unit=6, weather=7, effect_UNUSED=8, sector=9, the
# tenth declared constant). NO logic is copied: the
# passthrough, the lack of a bounds-check and the
# alias all live in the callee. If the callee
# changes, this delegate follows it with no edit of
# its own -- the N2552 precedent
# (Version.isAtLeast(String) delegating into N2548).
# TRAP (fixed ordinal): the delegate fixes the
# ordinal to 9 -- sectors() always returns the
# sector Seq, never another type's Seq. TRAP (id
# order): Saves.java:136 matches a sector by
# `content.sectors().find(s -> s.planet ==
# sector.planet && s.originalPosition == sector.id)`,
# so the first element is the id-0 sector preset
# and the order is the Seq order. TRAP (alias):
# Java returns the Seq itself, not a copy -- the
# returned Array IS the frame entry, so mutating it
# mutates the frame. TRAP (Seq, not a SectorPreset):
# sectors() returns the whole Seq<SectorPreset>,
# unlike sector(String) (N2570) which returns one
# SectorPreset by name. No overload exists, so no
# `_int`/`_string` suffix is needed.
static func source_content_loader_sectors_state(content_map: Array) -> Dictionary:
	return source_content_loader_get_by_state(9, content_map)

# ContentLoader.sector(String) (N2570, ContentLoader.java:340-342):
#     public SectorPreset sector(String name){
#         return getByName(ContentType.sector, name);
#     }
# A pure delegate into source_content_loader_get_by_name_state
# (N2554) with the type ordinal fixed to 9 (sector --
# ContentType.java declares item=0, block=1,
# mech_UNUSED=2, bullet=3, liquid=4, status=5,
# unit=6, weather=7, effect_UNUSED=8, sector=9, the
# tenth declared constant). NO logic is copied: the
# null-name guard, the null-map guard, the block-only
# fallback and the map lookup all live in the callee.
# If the callee changes, this delegate follows it
# with no edit of its own -- the N2552 precedent
# (Version.isAtLeast(String) delegating into N2548).
# TRAP (inherited name semantics): name == null
# returns null before anything else; a null per-type
# map returns null; the legacy-name fallback applies
# ONLY when type == ContentType.block -- here the type
# is always sector, so the fallback NEVER applies
# (unlike block(String), where it always applies); a
# name absent from the fallback keeps itself, and a
# name absent from the per-type map returns null.
# TRAP (no overload): sector has NO other overload --
# only one `sector(` appears in ContentLoader.java --
# so NO `_string` suffix is needed, unlike
# item/unit/block/liquid. TRAP (one content, not a
# Seq): sector(String) returns a single SectorPreset
# (a MappableContent), unlike sectors()
# (ContentLoader.java:336-338) which returns the
# whole Seq<SectorPreset>.
static func source_content_loader_sector_state(name, name_map, fallback_map: Dictionary) -> Dictionary:
	return source_content_loader_get_by_name_state(9, name, name_map, fallback_map)

# ContentLoader.units() (N2575, ContentLoader.java:344-346):
#     public Seq<UnitType> units(){
#         return getBy(ContentType.unit);
#     }
# A pure delegate into source_content_loader_get_by_state
# (N2558) with the type ordinal fixed to 6 (unit --
# ContentType.java declares item=0, block=1,
# mech_UNUSED=2, bullet=3, liquid=4, status=5,
# unit=6, the seventh declared constant). NO logic
# is copied: the passthrough, the lack of a
# bounds-check and the alias all live in the callee.
# If the callee changes, this delegate follows it
# with no edit of its own -- the N2552 precedent
# (Version.isAtLeast(String) delegating into N2548).
# TRAP (fixed ordinal): the delegate fixes the
# ordinal to 6 -- units() always returns the unit
# Seq, never another type's Seq. TRAP (id order):
# the Seq is indexed by content id, so the first
# element is the id-0 unit type ("dagger",
# UnitTypes.java:99, the first UnitType declared in
# UnitTypes.load()) and the order is the Seq order.
# TRAP (alias): Java returns the Seq itself, not a
# copy -- the returned Array IS the frame entry, so
# mutating it mutates the frame. TRAP (Seq, not a
# UnitType): units() returns the whole
# Seq<UnitType>, unlike unit(int) (N2563) which
# returns one UnitType by id. No overload exists,
# so no `_int`/`_string` suffix is needed.
static func source_content_loader_units_state(content_map: Array) -> Dictionary:
	return source_content_loader_get_by_state(6, content_map)

# ContentLoader.unit(int) (N2563, ContentLoader.java:348-350):
#     public UnitType unit(int id){
#         return getByID(ContentType.unit, id);
#     }
# A pure delegate into source_content_loader_get_by_id_state
# (N2551) with the type ordinal fixed to 6 (unit --
# ContentType.java declares item=0, block=1,
# mech_UNUSED=2, bullet=3, liquid=4, status=5,
# unit=6, the seventh declared constant). NO logic
# is copied: the mapper activation triple-condition,
# the fallback to contentMap[6][0] (default ID 0)
# and the negative-id null all live in the callee.
# If the callee changes, this delegate follows it
# with no edit of its own -- the N2552 precedent
# (Version.isAtLeast(String) delegating into
# N2548). TRAP (inherited id semantics): normal
# branch -- id < 0 or id >= size returns null;
# mapper branch -- id < 0 returns null, an id past
# the mapped length OR a null mapped element returns
# contentMap[6][0], NOT null. TRAP (no name
# fallback): unit(int) goes through getByID, which
# never consults the legacy-name modContentNameMap
# that getByName (N2554) uses -- only the numeric
# id matters. The `_int` suffix is mandatory:
# unit(String) (ContentLoader.java:352-354)
# delegates into getByName and is BACKUP-D of batch
# C8-13.
static func source_content_loader_unit_int_state(id: int, content_map: Array, temporary_mapper) -> Dictionary:
	return source_content_loader_get_by_id_state(6, id, content_map, temporary_mapper)

# ContentLoader.unit(String) (N2597, ContentLoader.java:352-354):
#     public UnitType unit(String name){
#         return getByName(ContentType.unit, name);
#     }
# A pure delegate into source_content_loader_get_by_name_state
# (N2554) with the type ordinal fixed to 6 (unit --
# ContentType.java declares item=0, block=1,
# mech_UNUSED=2, bullet=3, liquid=4, status=5,
# unit=6, the seventh declared constant). NO logic
# is copied: the null-name guard, the null-map
# guard, the block-only fallback and the map lookup
# all live in the callee. If the callee changes,
# this delegate follows it with no edit of its own
# -- the N2552 precedent
# (Version.isAtLeast(String) delegating into
# N2548). TRAP (inherited name semantics): name ==
# null returns null before anything else; a null
# per-type map returns null; the legacy-name
# fallback applies ONLY when type ==
# ContentType.block -- here the type is always
# unit, so the fallback NEVER applies (unlike
# block(String), where it always applies); a name
# absent from the fallback keeps itself, and a name
# absent from the per-type map returns null. TRAP
# (no fallback): water stays water and resolves
# through the unit map, never remapped to
# shallow-water. TRAP (sibling): unit(int)
# (ContentLoader.java:348-350) is a DIFFERENT
# method delegating into getByID (N2563) -- the
# `_string` suffix is mandatory.
static func source_content_loader_unit_string_state(name, name_map, fallback_map: Dictionary) -> Dictionary:
	return source_content_loader_get_by_name_state(6, name, name_map, fallback_map)

# ContentLoader.planets() (N2576, ContentLoader.java:356-358):
#     public Seq<Planet> planets(){
#         return getBy(ContentType.planet);
#     }
# A pure delegate into source_content_loader_get_by_state
# (N2558) with the type ordinal fixed to 13 (planet --
# ContentType.java declares item=0, block=1,
# mech_UNUSED=2, bullet=3, liquid=4, status=5,
# unit=6, weather=7, effect_UNUSED=8, sector=9,
# loadout_UNUSED=10, typeid_UNUSED=11, error=12,
# planet=13, the fourteenth declared constant). NO
# logic is copied: the passthrough of the Seq, the
# absence of any bounds-check and the aliasing all
# live in the callee. If the callee changes, this
# delegate follows it with no edit of its own -- the
# N2552 precedent (Version.isAtLeast(String)
# delegating into N2548). TRAP (fixed ordinal):
# planets() always returns the planet Seq, never
# another type's Seq. TRAP (id order): the Seq is
# indexed by content id, so the first element is
# the id-0 planet and the order is the Seq order.
# TRAP (alias): Java returns the Seq itself, not a
# copy -- the returned Array IS the frame entry, so
# mutating it mutates the frame. TRAP (a Seq, not
# one Planet): planets() returns the whole
# Seq<Planet>, unlike planet(String) (N2573) which
# returns one Planet by name. TRAP (no overload):
# planets has NO other overload -- only one
# `planets(` appears in ContentLoader.java -- so NO
# suffix is needed.
static func source_content_loader_planets_state(content_map: Array) -> Dictionary:
	return source_content_loader_get_by_state(13, content_map)

# ContentLoader.planet(String) (N2573, ContentLoader.java:360-362):
#     public Planet planet(String name){
#         return getByName(ContentType.planet, name);
#     }
# A pure delegate into source_content_loader_get_by_name_state
# (N2554) with the type ordinal fixed to 13 (planet --
# ContentType.java declares item=0, block=1,
# mech_UNUSED=2, bullet=3, liquid=4, status=5,
# unit=6, weather=7, effect_UNUSED=8, sector=9,
# loadout_UNUSED=10, typeid_UNUSED=11, error=12,
# planet=13, the fourteenth declared constant). NO
# logic is copied: the null-name guard, the null-map
# guard, the block-only fallback and the map lookup
# all live in the callee. If the callee changes, this
# delegate follows it with no edit of its own -- the
# N2552 precedent (Version.isAtLeast(String)
# delegating into N2548). TRAP (inherited name
# semantics): name == null returns null before
# anything else; a null per-type map returns null;
# the legacy-name fallback applies ONLY when
# type == ContentType.block -- here the type is
# always planet, so the fallback NEVER applies
# (unlike block(String), where it always applies); a
# name absent from the fallback keeps itself, and a
# name absent from the per-type map returns null.
# TRAP (no overload): planet has NO other overload
# -- only one `planet(` appears in
# ContentLoader.java -- so NO `_string` suffix is
# needed, unlike item/unit/block/liquid. TRAP (one
# content, not a Seq): planet(String) returns a
# single Planet (a MappableContent), unlike
# planets() (ContentLoader.java:356-358) which
# returns the whole Seq<Planet>.
static func source_content_loader_planet_state(name, name_map, fallback_map: Dictionary) -> Dictionary:
	return source_content_loader_get_by_name_state(13, name, name_map, fallback_map)

# ContentLoader.weathers() (N2596, ContentLoader.java:364-366):
#     public Seq<Weather> weathers(){
#         return getBy(ContentType.weather);
#     }
# A pure delegate into source_content_loader_get_by_state
# (N2558) with the type ordinal fixed to 7 (weather --
# ContentType.java declares item=0, block=1,
# mech_UNUSED=2, bullet=3, liquid=4, status=5,
# unit=6, weather=7, the eighth declared
# constant). NO logic is copied: the passthrough of
# the Seq reference, the lack of a bounds-check on
# the ordinal and the id order of the elements all
# live in the callee. If the callee changes, this
# delegate follows it with no edit of its own -- the
# N2552 precedent (Version.isAtLeast(String)
# delegating into N2548). TRAP (fixed ordinal): the
# delegate fixes the ordinal to 7 -- weathers()
# always returns the weather Seq, never another
# type's Seq. TRAP (id order): the Seq is indexed
# by content id, so the first element is the id-0
# weather ("rain", Weathers.java:34). TRAP
# (alias): the returned Seq IS the frame entry --
# mutating it mutates the frame. TRAP (Seq, not a
# Weather): weathers() returns the whole
# Seq<Weather>, unlike weather(String)
# (ContentLoader.java:368-370) which returns one
# Weather. TRAP (real content names): the snow
# weather is named "snowing", NOT "snow"
# (Weathers.java:22 `snow = new
# ParticleWeather("snowing")`). No overload exists,
# so no `_int`/`_string` suffix is needed.
static func source_content_loader_weathers_state(content_map: Array) -> Dictionary:
	return source_content_loader_get_by_state(7, content_map)

# ContentLoader.weather(String) (N2577, ContentLoader.java:368-370):
#     public Weather weather(String name){
#         return getByName(ContentType.weather, name);
#     }
# A pure delegate into source_content_loader_get_by_name_state
# (N2554) with the type ordinal fixed to 7 (weather --
# ContentType.java declares item=0, block=1,
# mech_UNUSED=2, bullet=3, liquid=4, status=5,
# unit=6, weather=7, the eighth declared
# constant). NO logic is copied: the null-name
# guard, the null-map guard, the block-only
# fallback and the map lookup all live in the
# callee. If the callee changes, this delegate
# follows it with no edit of its own -- the
# N2552 precedent (Version.isAtLeast(String)
# delegating into N2548). TRAP (inherited name
# semantics): name == null returns null before
# anything else; a null per-type map returns null;
# the legacy-name fallback applies ONLY when
# type == ContentType.block -- here the type is
# always weather, so the fallback NEVER applies
# (unlike block(String), where it always applies); a
# name absent from the fallback keeps itself, and a
# name absent from the per-type map returns null.
# TRAP (real content names): the snow weather is
# named "snowing", NOT "snow" (Weathers.java:22
# `snow = new ParticleWeather("snowing")`) -- the
# other real names are "rain", "sandstorm",
# "sporestorm", "fog" and "suspend-particles"
# (Weathers.java:34/42/62/84/105). TRAP (no
# overload): weather has NO other overload -- only
# one `weather(` appears in ContentLoader.java --
# so NO `_string` suffix is needed, unlike
# item/unit/block/liquid. TRAP (one content, not a
# Seq): weather(String) returns a single Weather (a
# MappableContent), unlike weathers()
# (ContentLoader.java:364-366) which returns the
# whole Seq<Weather>.
static func source_content_loader_weather_state(name, name_map, fallback_map: Dictionary) -> Dictionary:
	return source_content_loader_get_by_name_state(7, name, name_map, fallback_map)

# ContentLoader.unitStances() (N2596, ContentLoader.java:372-374):
#     public Seq<UnitStance> unitStances(){
#         return getBy(ContentType.unitStance);
#     }
# A pure delegate into source_content_loader_get_by_state
# (N2558) with the type ordinal fixed to 17
# (unitStance -- ContentType.java declares item=0,
# block=1, mech_UNUSED=2, bullet=3, liquid=4,
# status=5, unit=6, weather=7, effect_UNUSED=8,
# sector=9, loadout_UNUSED=10, typeid_UNUSED=11,
# error=12, planet=13, ammo_UNUSED=14, team=15,
# unitCommand=16, unitStance=17, the eighteenth
# declared constant). NO logic is copied: the
# passthrough of the Seq reference, the lack of a
# bounds-check on the ordinal and the id order of
# the elements all live in the callee. If the
# callee changes, this delegate follows it with no
# edit of its own -- the N2552 precedent
# (Version.isAtLeast(String) delegating into
# N2548). TRAP (fixed ordinal): the delegate fixes
# the ordinal to 17 -- unitStances() always returns
# the unit-stance Seq, never another type's Seq.
# TRAP (id order): the Seq is indexed by content
# id, so the first element is the id-0 stance
# ("stop", UnitStance.java:84). TRAP (alias): the
# returned Seq IS the frame entry -- mutating it
# mutates the frame. TRAP (Seq, not a UnitStance):
# unitStances() returns the whole Seq<UnitStance>,
# unlike unitStance(int) (ContentLoader.java:376-378)
# which returns one UnitStance. No overload exists,
# so no `_int`/`_string` suffix is needed.
static func source_content_loader_unit_stances_state(content_map: Array) -> Dictionary:
	return source_content_loader_get_by_state(17, content_map)

# ContentLoader.unitStance(int) (N2568, ContentLoader.java:376-378):
#     public UnitStance unitStance(int id){
#         return getByID(ContentType.unitStance, id);
#     }
# A pure delegate into source_content_loader_get_by_id_state
# (N2551) with the type ordinal fixed to 17
# (unitStance -- ContentType.java declares item=0,
# block=1, mech_UNUSED=2, bullet=3, liquid=4,
# status=5, unit=6, weather=7, effect_UNUSED=8,
# sector=9, loadout_UNUSED=10, typeid_UNUSED=11,
# error=12, planet=13, ammo_UNUSED=14, team=15,
# unitCommand=16, unitStance=17, the eighteenth
# declared constant). NO logic is copied: the
# mapper activation triple-condition, the fallback
# to contentMap[17][0] (default ID 0) and the
# negative-id null all live in the callee. If the
# callee changes, this delegate follows it with no
# edit of its own -- the N2552 precedent
# (Version.isAtLeast(String) delegating into
# N2548). TRAP (inherited id semantics): normal
# branch -- id < 0 or id >= size returns null;
# mapper branch -- id < 0 returns null, an id past
# the mapped length OR a null mapped element returns
# contentMap[17][0], NOT null. TRAP (no name
# fallback): unitStance(int) goes through getByID,
# which never consults the legacy-name
# modContentNameMap that getByName (N2554) uses --
# only the numeric id matters. TRAP (one stance,
# not a Seq): unitStance(int) returns a single
# UnitStance (a MappableContent), unlike
# unitStances() (ContentLoader.java:372-374) which
# returns the whole Seq<UnitStance>. The `_int`
# suffix is mandatory: unitStance(String)
# (ContentLoader.java:380-382) delegates into
# getByName and is a spare of batch C8-14 §7.
static func source_content_loader_unit_stance_int_state(id: int, content_map: Array, temporary_mapper) -> Dictionary:
	return source_content_loader_get_by_id_state(17, id, content_map, temporary_mapper)

# ContentLoader.unitStance(String) (N2597, ContentLoader.java:380-382):
#     public UnitStance unitStance(String name){
#         return getByName(ContentType.unitStance, name);
#     }
# A pure delegate into source_content_loader_get_by_name_state
# (N2554) with the type ordinal fixed to 17
# (unitStance -- ContentType.java declares item=0,
# block=1, mech_UNUSED=2, bullet=3, liquid=4,
# status=5, unit=6, weather=7, effect_UNUSED=8,
# sector=9, error=12, planet=13, team=15,
# unitCommand=16, unitStance=17, the last declared
# constant). NO logic is copied: the null-name
# guard, the null-map guard, the block-only
# fallback and the map lookup all live in the
# callee. If the callee changes, this delegate
# follows it with no edit of its own -- the N2552
# precedent (Version.isAtLeast(String) delegating
# into N2548). TRAP (inherited name semantics):
# name == null returns null before anything else;
# a null per-type map returns null; the legacy-name
# fallback applies ONLY when type ==
# ContentType.block -- here the type is always
# unitStance, so the fallback NEVER applies (unlike
# block(String), where it always applies); a name
# absent from the fallback keeps itself, and a name
# absent from the per-type map returns null. TRAP
# (no fallback): water stays water and resolves
# through the unitStance map, never remapped to
# shallow-water. TRAP (sibling): unitStance(int)
# (ContentLoader.java:376-378) is a DIFFERENT
# method delegating into getByID (N2568) -- the
# `_string` suffix is mandatory.
static func source_content_loader_unit_stance_string_state(name, name_map, fallback_map: Dictionary) -> Dictionary:
	return source_content_loader_get_by_name_state(17, name, name_map, fallback_map)

# ContentLoader.unitCommands() (N2596, ContentLoader.java:384-386):
#     public Seq<UnitCommand> unitCommands(){
#         return getBy(ContentType.unitCommand);
#     }
# A pure delegate into source_content_loader_get_by_state
# (N2558) with the type ordinal fixed to 16
# (unitCommand -- ContentType.java declares item=0,
# block=1, mech_UNUSED=2, bullet=3, liquid=4,
# status=5, unit=6, weather=7, effect_UNUSED=8,
# sector=9, loadout_UNUSED=10, typeid_UNUSED=11,
# error=12, planet=13, ammo_UNUSED=14, team=15,
# unitCommand=16, the seventeenth declared
# constant). NO logic is copied: the passthrough of
# the Seq reference, the lack of a bounds-check on
# the ordinal and the id order of the elements all
# live in the callee. If the callee changes, this
# delegate follows it with no edit of its own -- the
# N2552 precedent (Version.isAtLeast(String)
# delegating into N2548). TRAP (fixed ordinal): the
# delegate fixes the ordinal to 16 -- unitCommands()
# always returns the unit-command Seq, never another
# type's Seq. TRAP (id order): the Seq is indexed
# by content id, so the first element is the id-0
# command ("move", UnitCommand.java:76). TRAP
# (alias): the returned Seq IS the frame entry --
# mutating it mutates the frame. TRAP (Seq, not a
# UnitCommand): unitCommands() returns the whole
# Seq<UnitCommand>, unlike unitCommand(int)
# (ContentLoader.java:388-390) which returns one
# UnitCommand. No overload exists, so no
# `_int`/`_string` suffix is needed. This closes
# the plural-getBy family: after this slice, the
# only plural getBy delegate left unported is
# items() (twin-pending via N1468, NOT a slot).
static func source_content_loader_unit_commands_state(content_map: Array) -> Dictionary:
	return source_content_loader_get_by_state(16, content_map)

# ContentLoader.unitCommand(int) (N2571, ContentLoader.java:388-390):
#     public UnitCommand unitCommand(int id){
#         return getByID(ContentType.unitCommand, id);
#     }
# A pure delegate into source_content_loader_get_by_id_state
# (N2551) with the type ordinal fixed to 16
# (unitCommand -- ContentType.java declares item=0,
# block=1, mech_UNUSED=2, bullet=3, liquid=4,
# status=5, unit=6, weather=7, effect_UNUSED=8,
# sector=9, loadout_UNUSED=10, typeid_UNUSED=11,
# error=12, planet=13, ammo_UNUSED=14, team=15,
# unitCommand=16, unitStance=17, the seventeenth
# declared constant). NO logic is copied: the
# mapper activation triple-condition, the fallback
# to contentMap[16][0] (default ID 0) and the
# negative-id null all live in the callee. If the
# callee changes, this delegate follows it with no
# edit of its own -- the N2552 precedent
# (Version.isAtLeast(String) delegating into
# N2548). TRAP (inherited id semantics): normal
# branch -- id < 0 or id >= size returns null;
# mapper branch -- id < 0 returns null, an id past
# the mapped length OR a null mapped element returns
# contentMap[16][0], NOT null. TRAP (no name
# fallback): unitCommand(int) goes through getByID,
# which never consults the legacy-name
# modContentNameMap that getByName (N2554) uses --
# only the numeric id matters. TRAP (one command,
# not a Seq): unitCommand(int) returns a single
# UnitCommand (a MappableContent), unlike
# unitCommands() (ContentLoader.java:384-386) which
# returns the whole Seq<UnitCommand>. The `_int`
# suffix is mandatory: unitCommand(String)
# (ContentLoader.java:392-394) delegates into
# getByName and is a spare of batch C8-15 §7. This
# is the LAST remaining int-getByID utility
# delegate.
static func source_content_loader_unit_command_int_state(id: int, content_map: Array, temporary_mapper) -> Dictionary:
	return source_content_loader_get_by_id_state(16, id, content_map, temporary_mapper)

# ContentLoader.unitCommand(String) (N2597, ContentLoader.java:392-394):
#     public UnitCommand unitCommand(String name){
#         return getByName(ContentType.unitCommand, name);
#     }
# A pure delegate into source_content_loader_get_by_name_state
# (N2554) with the type ordinal fixed to 16
# (unitCommand -- ContentType.java declares item=0,
# block=1, mech_UNUSED=2, bullet=3, liquid=4,
# status=5, unit=6, weather=7, effect_UNUSED=8,
# sector=9, error=12, planet=13, team=15,
# unitCommand=16, unitStance=17, the second-to-last
# declared constant). NO logic is copied: the
# null-name guard, the null-map guard, the
# block-only fallback and the map lookup all live in
# the callee. If the callee changes, this delegate
# follows it with no edit of its own -- the N2552
# precedent (Version.isAtLeast(String) delegating
# into N2548). TRAP (inherited name semantics):
# name == null returns null before anything else; a
# null per-type map returns null; the legacy-name
# fallback applies ONLY when type ==
# ContentType.block -- here the type is always
# unitCommand, so the fallback NEVER applies (unlike
# block(String), where it always applies); a name
# absent from the fallback keeps itself, and a name
# absent from the per-type map returns null. TRAP
# (no fallback): water stays water and resolves
# through the unitCommand map, never remapped to
# shallow-water. TRAP (sibling): unitCommand(int)
# (ContentLoader.java:388-390) is a DIFFERENT
# method delegating into getByID (N2571) -- the
# `_string` suffix is mandatory. This is the LAST
# ContentLoader state function in the file: the
# class ends at ContentLoader.java:395, and with
# this slice the getByName String family is closed
# (item/planet/sector/statusEffect/weather were
# already ported; liquid(String) lives in N1999).
static func source_content_loader_unit_command_string_state(name, name_map, fallback_map: Dictionary) -> Dictionary:
	return source_content_loader_get_by_name_state(16, name, name_map, fallback_map)

const source_content_registry_source_text_state := preload("res://src/game/SourceContentRegistrySourceTextState.gd")
const CONTENT_CATALOG_SCRIPT := source_content_registry_source_text_state.CONTENT_CATALOG_SCRIPT
const CONTENT_REGISTRY := source_content_registry_source_text_state.CONTENT_REGISTRY
const GENERATED_CLASS_REGISTRY := source_content_registry_source_text_state.GENERATED_CLASS_REGISTRY
static var content_catalog_script := load(CONTENT_CATALOG_SCRIPT)
static var ContentRegistry := load(CONTENT_REGISTRY)
static var generated_class_registry := load(GENERATED_CLASS_REGISTRY)
const source_generated_class_runtime := preload("res://src/game/SourceGeneratedClassRuntime.gd")
const source_playable_scenario_defaults := preload("res://src/game/SourcePlayableScenarioDefaults.gd")

static func load_content_registry(game: Object) -> void:
	var loaded_content_catalog = content_catalog_script.new()
	var content_counts: Dictionary = loaded_content_catalog.counts()
	game.set("content_catalog", loaded_content_catalog)
	game.set("content_counts", content_counts)
	game.set("generated_class_count", generated_class_registry.count())
	load_all_generated_scripts(game)
	load_selected_generated_scripts(game)
	if content_counts != ContentRegistry.counts():
		push_error("Generated registry counts do not match loaded content catalog")

static func load_all_generated_scripts(game: Object) -> void:
	var generated_state := source_generated_class_runtime.load_all_classes(generated_class_registry.all_classes())
	game.set("all_generated_scripts", generated_state.get("scripts", {}))
	game.set("all_generated_instances", generated_state.get("instances", {}))
	var all_generated_load_failures: Array = game.get("all_generated_load_failures")
	all_generated_load_failures.clear()
	all_generated_load_failures.assign(generated_state.get("load_failures", []))
	var all_generated_instance_failures: Array = game.get("all_generated_instance_failures")
	all_generated_instance_failures.clear()
	all_generated_instance_failures.assign(generated_state.get("instance_failures", []))

static func load_selected_generated_scripts(game: Object) -> void:
	var selected_state := source_generated_class_runtime.load_selected_classes(source_playable_scenario_defaults.selected_generated_class_names(), generated_class_registry.all_classes())
	game.set("loaded_generated_scripts", selected_state.get("scripts", {}))
	var loaded_generated_class_names: Array = game.get("loaded_generated_class_names")
	loaded_generated_class_names.clear()
	loaded_generated_class_names.assign(selected_state.get("class_names", []))
	game.set("loaded_generated_instances", selected_state.get("instances", {}))
	var loaded_generated_instance_names: Array = game.get("loaded_generated_instance_names")
	loaded_generated_instance_names.clear()
	loaded_generated_instance_names.assign(selected_state.get("instance_names", []))
	for java_name in selected_state.get("missing_classes", []):
		push_error("Generated class missing from registry: " + str(java_name))
	for java_name in selected_state.get("load_failures", []):
		push_error("Generated class script failed to load: " + str(java_name))
	for java_name in selected_state.get("instance_failures", []):
		push_error("Generated class script failed to instantiate: " + str(java_name))

# Bullets.load() (content/Bullets.java:15-52, N2843): assign-list
# descriptor in exact Java order; a throw at one leg skips
# every later leg, completed counts legs before it. Lambda
# bodies are descriptor results only, never ported.
static func source_bullets_load_state(throw_at: int, error: Variant) -> Dictionary:
	var assignments: Array = ["placeholder", "damageLightning", "damageLightningGround", "damageLightningAir", "fireball", "spaceLiquid"]
	var content_names: Array = ["ohno", null, null, null, null, null]
	var done: Array = []
	var done_names: Array = []
	for i in range(assignments.size()):
		done.append(assignments[i])
		done_names.append(content_names[i])
		if i == throw_at:
			return {"assignments": done, "content_names": done_names, "types": [], "throws": true, "error": error, "completed": i}
	return {"assignments": done, "content_names": done_names, "types": ["BasicBulletType", "BulletType", "copy:damageLightning", "copy:damageLightning", "FireBulletType", "SpaceLiquidBulletType"], "throws": false, "error": null, "completed": assignments.size()}


# Items.load() (content/Items.java:15-150, N2843): assign-list
# descriptor in exact Java order; a throw at one leg skips
# every later leg, completed counts legs before it. Lambda
# bodies are descriptor results only, never ported.
static func source_items_load_state(throw_at: int, error: Variant) -> Dictionary:
	var assignments: Array = ["copper", "lead", "metaglass", "graphite", "sand", "coal", "titanium", "thorium", "scrap", "silicon", "plastanium", "phaseFabric", "surgeAlloy", "sporePod", "blastCompound", "pyratite", "beryllium", "tungsten", "oxide", "carbide", "fissileMatter", "dormantCyst"]
	var content_names: Array = ["copper", "lead", "metaglass", "graphite", "sand", "coal", "titanium", "thorium", "scrap", "silicon", "plastanium", "phase-fabric", "surge-alloy", "spore-pod", "blast-compound", "pyratite", "beryllium", "tungsten", "oxide", "carbide", "fissile-matter", "dormant-cyst"]
	var done: Array = []
	var done_names: Array = []
	for i in range(assignments.size()):
		done.append(assignments[i])
		done_names.append(content_names[i])
		if i == throw_at:
			return {"assignments": done, "content_names": done_names, "serpulo_items": [], "throws": true, "error": error, "completed": i}
	return {"assignments": done, "content_names": done_names, "serpulo_items": ["scrap", "copper", "lead", "graphite", "coal", "titanium", "thorium", "silicon", "plastanium", "phaseFabric", "surgeAlloy", "sporePod", "sand", "blastCompound", "pyratite", "metaglass"], "throws": false, "error": null, "completed": assignments.size()}


# Liquids.load() (content/Liquids.java:11-96, N2843): assign-list
# descriptor in exact Java order; a throw at one leg skips
# every later leg, completed counts legs before it. Lambda
# bodies are descriptor results only, never ported.
static func source_liquids_load_state(throw_at: int, error: Variant) -> Dictionary:
	var assignments: Array = ["water", "slag", "oil", "cryofluid", "neoplasm", "arkycite", "gallium", "ozone", "hydrogen", "nitrogen", "cyanogen"]
	var content_names: Array = ["water", "slag", "oil", "cryofluid", "neoplasm", "arkycite", "gallium", "ozone", "hydrogen", "nitrogen", "cyanogen"]
	var done: Array = []
	var done_names: Array = []
	for i in range(assignments.size()):
		done.append(assignments[i])
		done_names.append(content_names[i])
		if i == throw_at:
			return {"assignments": done, "content_names": done_names, "can_stay_on": {}, "throws": true, "error": error, "completed": i}
	return {"assignments": done, "content_names": done_names, "can_stay_on": {"oil": ["water"], "neoplasm": ["water", "oil", "cryofluid", "arkycite"]}, "throws": false, "error": null, "completed": assignments.size()}


# Weathers.load() (content/Weathers.java:19-118, N2843): assign-list
# descriptor in exact Java order; a throw at one leg skips
# every later leg, completed counts legs before it. Lambda
# bodies are descriptor results only, never ported.
static func source_weathers_load_state(throw_at: int, error: Variant) -> Dictionary:
	var assignments: Array = ["snow", "rain", "sandstorm", "sporestorm", "fog", "suspendParticles"]
	var content_names: Array = ["snowing", "rain", "sandstorm", "sporestorm", "fog", "suspend-particles"]
	var done: Array = []
	var done_names: Array = []
	for i in range(assignments.size()):
		done.append(assignments[i])
		done_names.append(content_names[i])
		if i == throw_at:
			return {"assignments": done, "content_names": done_names, "overwrites": [], "throws": true, "error": error, "completed": i}
	return {"assignments": done, "content_names": done_names, "overwrites": [["fog", "noiseLayerSclM", 0.8, 0.6]], "throws": false, "error": null, "completed": assignments.size()}


# StatusEffects.load() (content/StatusEffects.java:16-220, N2843): assign-list
# descriptor in exact Java order; a throw at one leg skips
# every later leg, completed counts legs before it. Lambda
# bodies are descriptor results only, never ported.
static func source_status_effects_load_state(throw_at: int, error: Variant) -> Dictionary:
	var assignments: Array = ["none", "burning", "freezing", "unmoving", "slow", "fast", "wet", "muddy", "melting", "sapped", "electrified", "sporeSlowed", "tarred", "overdrive", "overclock", "shielded", "boss", "shocked", "blasted", "corroded", "disarmed", "invincible", "dynamic"]
	var content_names: Array = ["none", "burning", "freezing", "unmoving", "slow", "fast", "wet", "muddy", "melting", "sapped", "electrified", "spore-slowed", "tarred", "overdrive", "overclock", "shielded", "boss", "shocked", "blasted", "corroded", "disarmed", "invincible", "dynamic"]
	var done: Array = []
	var done_names: Array = []
	for i in range(assignments.size()):
		done.append(assignments[i])
		done_names.append(content_names[i])
		if i == throw_at:
			return {"assignments": done, "content_names": done_names, "init_pairs": [], "throws": true, "error": error, "completed": i}
	return {"assignments": done, "content_names": done_names, "init_pairs": [["burning", "opposite", ["wet", "freezing"]], ["burning", "affinity", ["tarred"]], ["freezing", "opposite", ["melting", "burning"]], ["freezing", "affinity", ["blasted"]], ["slow", "opposite", ["fast"]], ["fast", "opposite", ["slow"]], ["wet", "affinity", ["shocked"]], ["wet", "opposite", ["burning", "melting"]], ["melting", "opposite", ["wet", "freezing"]], ["melting", "affinity", ["tarred"]], ["tarred", "affinity", ["melting", "burning"]]], "throws": false, "error": null, "completed": assignments.size()}


# Planets.load() (content/Planets.java:28-170, N2843): assign-list
# descriptor in exact Java order; a throw at one leg skips
# every later leg, completed counts legs before it. Lambda
# bodies are descriptor results only, never ported.
static func source_planets_load_state(throw_at: int, error: Variant) -> Dictionary:
	var assignments: Array = ["sun", "erekir", "gier", "notva", "tantros", "serpulo", "verilus"]
	var content_names: Array = ["sun", "erekir", "gier", "notva", "tantros", "serpulo", "verilus"]
	var done: Array = []
	var done_names: Array = []
	for i in range(assignments.size()):
		done.append(assignments[i])
		done_names.append(content_names[i])
		if i == throw_at:
			return {"assignments": done, "content_names": done_names, "parents": [], "throws": true, "error": error, "completed": i}
	return {"assignments": done, "content_names": done_names, "parents": [null, "sun", "erekir", "sun", "sun", "sun", "sun"], "throws": false, "error": null, "completed": assignments.size()}


# SectorPresets.load() (content/SectorPresets.java:19-242, N2844):
# assign-list descriptor in exact Java order (46 presets, serpulo
# block then erekir block); a throw at one leg skips every later
# leg, completed counts legs before it. The submissions call
# between the two blocks is a descriptor flag only.
static func source_sector_presets_load_state(throw_at: int, error: Variant) -> Dictionary:
	var assignments: Array = ["groundZero", "saltFlats", "testingGrounds", "frozenForest", "biomassFacility", "taintedWoods", "crateredBattleground", "ruinousShores", "perilousHarbor", "facility32m", "windsweptIslands", "stainedMountains", "extractionOutpost", "coastline", "weatheredChannels", "navalFortress", "frontier", "fungalPass", "infestedCanyons", "atolls", "sunkenPier", "mycelialBastion", "overgrowth", "tarFields", "impact0078", "desolateRift", "nuclearComplex", "littoralShipyard", "planetaryTerminal", "onset", "aegis", "lake", "intersect", "atlas", "split", "basin", "marsh", "peaks", "ravine", "caldera", "stronghold", "crevice", "siege", "crossroads", "karst", "origin"]
	var content_names: Array = ["groundZero", "saltFlats", "testingGrounds", "frozenForest", "biomassFacility", "taintedWoods", "crateredBattleground", "ruinousShores", "perilousHarbor", "facility32m", "windsweptIslands", "stainedMountains", "extractionOutpost", "coastline", "weatheredChannels", "navalFortress", "frontier", "fungalPass", "infestedCanyons", "atolls", "sunkenPier", "mycelialBastion", "overgrowth", "tarFields", "impact0078", "desolateRift", "nuclearComplex", "littoralShipyard", "planetaryTerminal", "onset", "aegis", "lake", "intersect", "atlas", "split", "basin", "marsh", "peaks", "ravine", "caldera-erekir", "stronghold", "crevice", "siege", "crossroads", "karst", "origin"]
	var done: Array = []
	var done_names: Array = []
	for i in range(assignments.size()):
		done.append(assignments[i])
		done_names.append(content_names[i])
		if i == throw_at:
			return {"assignments": done, "content_names": done_names, "planets": [], "sector_ids": [], "difficulties": [], "capture_waves": [], "special_fields": [], "register_sectors_after": 28, "register_sectors_called": i > 28, "throws": true, "error": error, "completed": i}
	return {"assignments": done, "content_names": done_names, "planets": ["serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "serpulo", "erekir", "erekir", "erekir", "erekir", "erekir", "erekir", "erekir", "erekir", "erekir", "erekir", "erekir", "erekir", "erekir", "erekir", "erekir", "erekir", "erekir"], "sector_ids": [15, 101, 3, 86, 81, 221, 18, 213, 47, 64, 246, 20, 165, 108, 39, 216, 50, 21, 210, 1, -1, 260, 134, 23, 227, 123, 130, 204, 93, 10, 88, 41, 36, 14, 19, 29, 25, 30, 39, 43, 18, 3, 58, 37, 5, 12], "difficulties": [1, 5, 7, 2, 3, 5, 2, 3, 4, 4, 4, 3, 5, 5, 9, 8, 4, 2, 4, 7, 8, 8, 5, 5, 7, 8, 7, 9, 10, 1, 3, 4, 5, 5, 2, 6, 4, 3, 4, 4, 7, 6, 8, 7, 9, 10], "capture_waves": [10, 0, 33, 15, 20, 33, 20, 30, 0, 25, 30, 30, 0, 30, 40, 0, 0, 0, 0, 0, 50, 0, 0, 40, 45, 18, 50, 0, 0, 0, 0, 0, 9, 0, 0, 0, 0, 0, 24, 0, 0, 46, 0, 0, 10, 0], "special_fields": [["groundZero", "alwaysUnlocked", true], ["groundZero", "addStartingItems", true], ["groundZero", "overrideLaunchDefaults", true], ["groundZero", "noLighting", true], ["groundZero", "startWaveTimeMultiplier", 3.0], ["planetaryTerminal", "isLastSector", true], ["onset", "alwaysUnlocked", true], ["intersect", "attackAfterWaves", true], ["origin", "isLastSector", true]], "register_sectors_after": 28, "register_sectors_called": true, "throws": false, "error": null, "completed": assignments.size()}


# UnitTypes.load() (content/UnitTypes.java:96-4622, N2847):
# assign-list descriptor in exact Java order (61 unit types,
# 14 regions); a throw at one leg skips every later leg,
# completed counts legs before it. Anonymous subclass bodies
# are descriptor results only, never ported.
static func source_unit_types_load_state(throw_at: int, error: Variant) -> Dictionary:
	var assignments: Array = ["dagger", "mace", "fortress", "scepter", "reign", "nova", "pulsar", "quasar", "vela", "corvus", "crawler", "atrax", "spiroct", "arkyid", "toxopid", "flare", "horizon", "zenith", "antumbra", "eclipse", "mono", "poly", "mega", "quad", "oct", "risso", "minke", "bryde", "sei", "omura", "retusa", "oxynoe", "cyerce", "aegires", "navanax", "alpha", "beta", "gamma", "stell", "locus", "precept", "vanquish", "conquer", "merui", "cleroi", "anthicus", "tecta", "collaris", "elude", "avert", "obviate", "quell", "disrupt", "renale", "latum", "evoke", "incite", "emanate", "block", "manifold", "assemblyDrone"]
	var content_names: Array = ["dagger", "mace", "fortress", "scepter", "reign", "nova", "pulsar", "quasar", "vela", "corvus", "crawler", "atrax", "spiroct", "arkyid", "toxopid", "flare", "horizon", "zenith", "antumbra", "eclipse", "mono", "poly", "mega", "quad", "oct", "risso", "minke", "bryde", "sei", "omura", "retusa", "oxynoe", "cyerce", "aegires", "navanax", "alpha", "beta", "gamma", "stell", "locus", "precept", "vanquish", "conquer", "merui", "cleroi", "anthicus", "tecta", "collaris", "elude", "avert", "obviate", "quell", "disrupt", "renale", "latum", "evoke", "incite", "emanate", "block", "manifold", "assembly-drone"]
	var types: Array = ["UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "UnitType", "TankUnitType", "TankUnitType", "TankUnitType", "TankUnitType", "TankUnitType", "ErekirUnitType", "ErekirUnitType", "ErekirUnitType", "ErekirUnitType", "ErekirUnitType", "ErekirUnitType", "ErekirUnitType", "ErekirUnitType", "ErekirUnitType", "ErekirUnitType", "NeoplasmUnitType", "NeoplasmUnitType", "ErekirUnitType", "ErekirUnitType", "ErekirUnitType", "UnitType", "ErekirUnitType", "ErekirUnitType"]
	var regions: Array = ["ground attack", "ground attack", "ground attack", "ground attack", "ground attack", "ground support", "ground support", "ground support", "ground support", "ground support", "ground legs", "ground legs", "ground legs", "ground legs", "ground legs", "air attack", "air attack", "air attack", "air attack", "air attack", "air support", "air support", "air support", "air support", "air support", "naval attack", "naval attack", "naval attack", "naval attack", "naval attack", "naval support", "naval support", "naval support", "naval support", "naval support", "core", "core", "core", "erekir - tank", "erekir - tank", "erekir - tank", "erekir - tank", "erekir - tank", "erekir - mech", "erekir - mech", "erekir - mech", "erekir - mech", "erekir - mech", "erekir - flying", "erekir - flying", "erekir - flying", "erekir - flying", "erekir - flying", "erekir - neoplasm", "erekir - neoplasm", "erekir - core", "erekir - core", "erekir - core", "internal + special", "internal + special", "internal + special"]
	var done: Array = []
	var done_names: Array = []
	var done_types: Array = []
	var done_regions: Array = []
	for i in range(assignments.size()):
		done.append(assignments[i])
		done_names.append(content_names[i])
		done_types.append(types[i])
		done_regions.append(regions[i])
		if i == throw_at:
			return {"assignments": done, "content_names": done_names, "types": done_types, "regions": done_regions, "throws": true, "error": error, "completed": i}
	return {"assignments": done, "content_names": done_names, "types": done_types, "regions": done_regions, "throws": false, "error": null, "completed": assignments.size()}


# TeamEntries.load() (content/TeamEntries.java:5-13, N2885):
# Descriptor no-op: the Java body is only comments (a TODO
# and four commented-out constructions), so nothing is
# created, registered or fired, on every call.
static func source_team_entries_load_state() -> Dictionary:
	return {"ops": [], "entries": [], "error": null}


# Blocks.load() (content/Blocks.java:188-6985, N2886):
# assign-list descriptor in exact Java order (425 assignments,
# 17 regions, 5 unassigned legacy constructions, ConstructBlock
# loop leg after the first 5 assignments); a throw at one leg
# skips every later leg, completed counts legs before it.
# Anonymous subclass bodies are descriptor results only.
static func source_blocks_load_state(throw_at: int, error: Variant, max_block_size: int) -> Dictionary:
	var assignments: Array = ["air", "spawn", "removeWall", "removeOre", "cliff", "deepwater", "water", "taintedWater", "deepTaintedWater", "darksandTaintedWater", "sandWater", "darksandWater", "tar", "cryofluid", "slag", "space", "empty", "stone", "craters", "charr", "basalt", "hotrock", "magmarock", "sand", "darksand", "dirt", "mud", "dacite", "rhyolite", "rhyoliteCrater", "roughRhyolite", "regolith", "yellowStone", "carbonStone", "ferricStone", "ferricCraters", "beryllicStone", "crystallineStone", "crystalFloor", "yellowStonePlates", "redStone", "denseRedStone", "redIce", "arkyciteFloor", "arkyicStone", "rhyoliteVent", "carbonVent", "arkyicVent", "yellowStoneVent", "redStoneVent", "crystallineVent", "stoneVent", "basaltVent", "redmat", "bluemat", "grass", "salt", "snow", "ice", "iceSnow", "shale", "moss", "coreZone", "sporeMoss", "stoneWall", "sporeWall", "dirtWall", "daciteWall", "iceWall", "snowWall", "duneWall", "regolithWall", "yellowStoneWall", "rhyoliteWall", "carbonWall", "ferricStoneWall", "beryllicStoneWall", "arkyicWall", "crystallineStoneWall", "redIceWall", "redStoneWall", "redDiamondWall", "sandWall", "saltWall", "shrubs", "shaleWall", "sporePine", "snowPine", "pine", "whiteTreeDead", "whiteTree", "sporeCluster", "redweed", "purbush", "yellowCoral", "boulder", "snowBoulder", "shaleBoulder", "sandBoulder", "daciteBoulder", "basaltBoulder", "carbonBoulder", "ferricBoulder", "beryllicBoulder", "yellowStoneBoulder", "arkyicBoulder", "crystalCluster", "vibrantCrystalCluster", "crystalBlocks", "crystalOrbs", "crystallineBoulder", "redIceBoulder", "rhyoliteBoulder", "redStoneBoulder", "metalFloor", "metalFloorDamaged", "metalFloor2", "metalFloor3", "metalFloor4", "metalFloor5", "darkPanel1", "darkPanel2", "darkPanel3", "darkPanel4", "darkPanel5", "darkPanel6", "darkMetal", "metalTiles1", "metalTiles2", "metalTiles3", "metalTiles4", "metalTiles5", "metalTiles6", "metalTiles7", "metalTiles8", "metalTiles9", "metalTiles10", "metalTiles11", "metalTiles12", "metalTiles13", "metalWall1", "metalWall2", "metalWall3", "coloredFloor", "coloredWall", "characterOverlayGray", "characterOverlayWhite", "runeOverlay", "cruxRuneOverlay", "pebbles", "tendrils", "oreCopper", "oreLead", "oreScrap", "oreCoal", "oreTitanium", "oreThorium", "oreBeryllium", "oreTungsten", "oreCrystalThorium", "wallOreThorium", "wallOreBeryllium", "graphiticWall", "wallOreGraphite", "wallOreTungsten", "graphitePress", "multiPress", "siliconSmelter", "siliconCrucible", "kiln", "plastaniumCompressor", "phaseWeaver", "surgeSmelter", "cryofluidMixer", "pyratiteMixer", "blastMixer", "melter", "separator", "disassembler", "sporePress", "pulverizer", "coalCentrifuge", "incinerator", "siliconArcFurnace", "electrolyzer", "atmosphericConcentrator", "oxidationChamber", "electricHeater", "slagHeater", "phaseHeater", "heatRedirector", "smallHeatRedirector", "heatRouter", "slagIncinerator", "carbideCrucible", "slagCentrifuge", "surgeCrucible", "cyanogenSynthesizer", "phaseSynthesizer", "heatReactor", "copperWall", "copperWallLarge", "titaniumWall", "titaniumWallLarge", "plastaniumWall", "plastaniumWallLarge", "thoriumWall", "thoriumWallLarge", "phaseWall", "phaseWallLarge", "surgeWall", "surgeWallLarge", "door", "doorLarge", "scrapWall", "scrapWallLarge", "scrapWallHuge", "scrapWallGigantic", "thruster", "berylliumWall", "berylliumWallLarge", "tungstenWall", "tungstenWallLarge", "blastDoor", "reinforcedSurgeWall", "reinforcedSurgeWallLarge", "carbideWall", "carbideWallLarge", "shieldedWall", "mender", "mendProjector", "overdriveProjector", "overdriveDome", "forceProjector", "shockMine", "radar", "buildTower", "regenProjector", "shockwaveTower", "shieldProjector", "largeShieldProjector", "conveyor", "titaniumConveyor", "plastaniumConveyor", "armoredConveyor", "junction", "itemBridge", "phaseConveyor", "sorter", "invertedSorter", "router", "distributor", "overflowGate", "underflowGate", "unloader", "massDriver", "duct", "armoredDuct", "ductRouter", "overflowDuct", "underflowDuct", "ductBridge", "ductUnloader", "surgeConveyor", "surgeRouter", "unitCargoLoader", "unitCargoUnloadPoint", "mechanicalPump", "rotaryPump", "impulsePump", "conduit", "pulseConduit", "platedConduit", "liquidRouter", "liquidContainer", "liquidTank", "liquidJunction", "bridgeConduit", "phaseConduit", "reinforcedPump", "reinforcedConduit", "reinforcedLiquidJunction", "reinforcedBridgeConduit", "reinforcedLiquidRouter", "reinforcedLiquidContainer", "reinforcedLiquidTank", "powerNode", "powerNodeLarge", "surgeTower", "diode", "battery", "batteryLarge", "combustionGenerator", "thermalGenerator", "steamGenerator", "differentialGenerator", "rtgGenerator", "solarPanel", "largeSolarPanel", "thoriumReactor", "impactReactor", "beamNode", "beamTower", "beamLink", "turbineCondenser", "chemicalCombustionChamber", "pyrolysisGenerator", "fluxReactor", "neoplasiaReactor", "mechanicalDrill", "pneumaticDrill", "laserDrill", "blastDrill", "waterExtractor", "cultivator", "oilExtractor", "ventCondenser", "cliffCrusher", "largeCliffCrusher", "plasmaBore", "largePlasmaBore", "impactDrill", "eruptionDrill", "coreShard", "coreFoundation", "coreNucleus", "coreBastion", "coreCitadel", "coreAcropolis", "container", "vault", "reinforcedContainer", "reinforcedVault", "duo", "scatter", "scorch", "hail", "wave", "lancer", "arc", "parallax", "swarmer", "salvo", "segment", "tsunami", "fuse", "ripple", "cyclone", "foreshadow", "spectre", "meltdown", "breach", "diffuse", "sublimate", "titan", "disperse", "afflict", "lustre", "scathe", "smite", "malign", "groundFactory", "airFactory", "navalFactory", "additiveReconstructor", "multiplicativeReconstructor", "exponentialReconstructor", "tetrativeReconstructor", "repairPoint", "repairTurret", "tankFabricator", "shipFabricator", "mechFabricator", "tankRefabricator", "shipRefabricator", "mechRefabricator", "primeRefabricator", "tankAssembler", "shipAssembler", "mechAssembler", "basicAssemblerModule", "unitRepairTower", "payloadConveyor", "payloadRouter", "reinforcedPayloadConveyor", "reinforcedPayloadRouter", "payloadMassDriver", "largePayloadMassDriver", "smallDeconstructor", "deconstructor", "constructor", "largeConstructor", "payloadLoader", "payloadUnloader", "powerSource", "powerVoid", "itemSource", "itemVoid", "liquidSource", "liquidVoid", "payloadSource", "payloadVoid", "heatSource", "illuminator", "launchPad", "advancedLaunchPad", "landingPad", "interplanetaryAccelerator", "message", "switchBlock", "microProcessor", "logicProcessor", "hyperProcessor", "memoryCell", "memoryBank", "logicDisplay", "largeLogicDisplay", "tileLogicDisplay", "canvas", "largeCanvas", "reinforcedMessage", "worldProcessor", "worldCell", "worldMessage", "worldSwitch"]
	var content_names: Array = ["air", "spawn", "remove-wall", "remove-ore", "cliff", "deep-water", "shallow-water", "tainted-water", "deep-tainted-water", "darksand-tainted-water", "sand-water", "darksand-water", "tar", "pooled-cryofluid", "molten-slag", "space", "empty", "stone", "crater-stone", "char", "basalt", "hotrock", "magmarock", "sand-floor", "darksand", "dirt", "mud", "dacite", "rhyolite", "rhyolite-crater", "rough-rhyolite", "regolith", "yellow-stone", "carbon-stone", "ferric-stone", "ferric-craters", "beryllic-stone", "crystalline-stone", "crystal-floor", "yellow-stone-plates", "red-stone", "dense-red-stone", "red-ice", "arkycite-floor", "arkyic-stone", "rhyolite-vent", "carbon-vent", "arkyic-vent", "yellow-stone-vent", "red-stone-vent", "crystalline-vent", "stone-vent", "basalt-vent", "redmat", "bluemat", "grass", "salt", "snow", "ice", "ice-snow", "shale", "moss", "core-zone", "spore-moss", "stone-wall", "spore-wall", "dirt-wall", "dacite-wall", "ice-wall", "snow-wall", "dune-wall", "regolith-wall", "yellow-stone-wall", "rhyolite-wall", "carbon-wall", "ferric-stone-wall", "beryllic-stone-wall", "arkyic-wall", "crystalline-stone-wall", "red-ice-wall", "red-stone-wall", "red-diamond-wall", "sand-wall", "salt-wall", "shrubs", "shale-wall", "spore-pine", "snow-pine", "pine", "white-tree-dead", "white-tree", "spore-cluster", "redweed", "pur-bush", "yellowcoral", "boulder", "snow-boulder", "shale-boulder", "sand-boulder", "dacite-boulder", "basalt-boulder", "carbon-boulder", "ferric-boulder", "beryllic-boulder", "yellow-stone-boulder", "arkyic-boulder", "crystal-cluster", "vibrant-crystal-cluster", "crystal-blocks", "crystal-orbs", "crystalline-boulder", "red-ice-boulder", "rhyolite-boulder", "red-stone-boulder", "metal-floor", "metal-floor-damaged", "metal-floor-2", "metal-floor-3", "metal-floor-4", "metal-floor-5", "dark-panel-1", "dark-panel-2", "dark-panel-3", "dark-panel-4", "dark-panel-5", "dark-panel-6", "dark-metal", "metal-tiles-1", "metal-tiles-2", "metal-tiles-3", "metal-tiles-4", "metal-tiles-5", "metal-tiles-6", "metal-tiles-7", "metal-tiles-8", "metal-tiles-9", "metal-tiles-10", "metal-tiles-11", "metal-tiles-12", "metal-tiles-13", "metal-wall-1", "metal-wall-2", "metal-wall-3", "colored-floor", "colored-wall", "character-overlay", "character-overlay-white", "rune-overlay", "rune-overlay-crux", "pebbles", "tendrils", "ore-copper", "ore-lead", "ore-scrap", "ore-coal", "ore-titanium", "ore-thorium", "ore-beryllium", "ore-tungsten", "ore-crystal-thorium", "ore-wall-thorium", "ore-wall-beryllium", "graphitic-wall", "ore-wall-graphite", "ore-wall-tungsten", "graphite-press", "multi-press", "silicon-smelter", "silicon-crucible", "kiln", "plastanium-compressor", "phase-weaver", "surge-smelter", "cryofluid-mixer", "pyratite-mixer", "blast-mixer", "melter", "separator", "disassembler", "spore-press", "pulverizer", "coal-centrifuge", "incinerator", "silicon-arc-furnace", "electrolyzer", "atmospheric-concentrator", "oxidation-chamber", "electric-heater", "slag-heater", "phase-heater", "heat-redirector", "small-heat-redirector", "heat-router", "slag-incinerator", "carbide-crucible", "slag-centrifuge", "surge-crucible", "cyanogen-synthesizer", "phase-synthesizer", "heat-reactor", "copper-wall", "copper-wall-large", "titanium-wall", "titanium-wall-large", "plastanium-wall", "plastanium-wall-large", "thorium-wall", "thorium-wall-large", "phase-wall", "phase-wall-large", "surge-wall", "surge-wall-large", "door", "door-large", "scrap-wall", "scrap-wall-large", "scrap-wall-huge", "scrap-wall-gigantic", "thruster", "beryllium-wall", "beryllium-wall-large", "tungsten-wall", "tungsten-wall-large", "blast-door", "reinforced-surge-wall", "reinforced-surge-wall-large", "carbide-wall", "carbide-wall-large", "shielded-wall", "mender", "mend-projector", "overdrive-projector", "overdrive-dome", "force-projector", "shock-mine", "radar", "build-tower", "regen-projector", "shockwave-tower", "shield-projector", "large-shield-projector", "conveyor", "titanium-conveyor", "plastanium-conveyor", "armored-conveyor", "junction", "bridge-conveyor", "phase-conveyor", "sorter", "inverted-sorter", "router", "distributor", "overflow-gate", "underflow-gate", "unloader", "mass-driver", "duct", "armored-duct", "duct-router", "overflow-duct", "underflow-duct", "duct-bridge", "duct-unloader", "surge-conveyor", "surge-router", "unit-cargo-loader", "unit-cargo-unload-point", "mechanical-pump", "rotary-pump", "impulse-pump", "conduit", "pulse-conduit", "plated-conduit", "liquid-router", "liquid-container", "liquid-tank", "liquid-junction", "bridge-conduit", "phase-conduit", "reinforced-pump", "reinforced-conduit", "reinforced-liquid-junction", "reinforced-bridge-conduit", "reinforced-liquid-router", "reinforced-liquid-container", "reinforced-liquid-tank", "power-node", "power-node-large", "surge-tower", "diode", "battery", "battery-large", "combustion-generator", "thermal-generator", "steam-generator", "differential-generator", "rtg-generator", "solar-panel", "solar-panel-large", "thorium-reactor", "impact-reactor", "beam-node", "beam-tower", "beam-link", "turbine-condenser", "chemical-combustion-chamber", "pyrolysis-generator", "flux-reactor", "neoplasia-reactor", "mechanical-drill", "pneumatic-drill", "laser-drill", "blast-drill", "water-extractor", "cultivator", "oil-extractor", "vent-condenser", "cliff-crusher", "large-cliff-crusher", "plasma-bore", "large-plasma-bore", "impact-drill", "eruption-drill", "core-shard", "core-foundation", "core-nucleus", "core-bastion", "core-citadel", "core-acropolis", "container", "vault", "reinforced-container", "reinforced-vault", "duo", "scatter", "scorch", "hail", "wave", "lancer", "arc", "parallax", "swarmer", "salvo", "segment", "tsunami", "fuse", "ripple", "cyclone", "foreshadow", "spectre", "meltdown", "breach", "diffuse", "sublimate", "titan", "disperse", "afflict", "lustre", "scathe", "smite", "malign", "ground-factory", "air-factory", "naval-factory", "additive-reconstructor", "multiplicative-reconstructor", "exponential-reconstructor", "tetrative-reconstructor", "repair-point", "repair-turret", "tank-fabricator", "ship-fabricator", "mech-fabricator", "tank-refabricator", "ship-refabricator", "mech-refabricator", "prime-refabricator", "tank-assembler", "ship-assembler", "mech-assembler", "basic-assembler-module", "unit-repair-tower", "payload-conveyor", "payload-router", "reinforced-payload-conveyor", "reinforced-payload-router", "payload-mass-driver", "large-payload-mass-driver", "small-deconstructor", "deconstructor", "constructor", "large-constructor", "payload-loader", "payload-unloader", "power-source", "power-void", "item-source", "item-void", "liquid-source", "liquid-void", "payload-source", "payload-void", "heat-source", "illuminator", "launch-pad", "advanced-launch-pad", "landing-pad", "interplanetary-accelerator", "message", "switch", "micro-processor", "logic-processor", "hyper-processor", "memory-cell", "memory-bank", "logic-display", "large-logic-display", "tile-logic-display", "canvas", "large-canvas", "reinforced-message", "world-processor", "world-cell", "world-message", "world-switch"]
	var types: Array = ["AirBlock", "SpawnBlock", "RemoveWall", "RemoveOre", "Cliff", "Floor", "Floor", "Floor", "Floor", "ShallowLiquid", "ShallowLiquid", "ShallowLiquid", "Floor", "Floor", "Floor", "Floor", "EmptyFloor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "SteamVent", "SteamVent", "SteamVent", "SteamVent", "SteamVent", "SteamVent", "SteamVent", "SteamVent", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "StaticWall", "StaticWall", "StaticWall", "StaticWall", "StaticWall", "StaticWall", "StaticWall", "StaticWall", "StaticWall", "StaticWall", "StaticWall", "StaticWall", "StaticWall", "StaticWall", "StaticWall", "StaticWall", "StaticWall", "StaticTree", "StaticWall", "StaticWall", "StaticWall", "StaticWall", "StaticTree", "StaticTree", "StaticTree", "TreeBlock", "TreeBlock", "Prop", "Seaweed", "SeaBush", "SeaBush", "StaticProp", "StaticProp", "StaticProp", "StaticProp", "StaticProp", "StaticProp", "StaticProp", "StaticProp", "StaticProp", "StaticProp", "Prop", "TallBlock", "TallBlock", "TallBlock", "TallBlock", "StaticProp", "StaticProp", "StaticProp", "StaticProp", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "StaticWall", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "Floor", "StaticWall", "StaticWall", "StaticWall", "ColoredFloor", "ColoredWall", "CharacterOverlay", "CharacterOverlay", "RuneOverlay", "RuneOverlay", "OverlayFloor", "OverlayFloor", "OreBlock", "OreBlock", "OreBlock", "OreBlock", "OreBlock", "OreBlock", "OreBlock", "OreBlock", "OreBlock", "OreBlock", "OreBlock", "StaticWall", "OreBlock", "OreBlock", "GenericCrafter", "GenericCrafter", "GenericCrafter", "AttributeCrafter", "GenericCrafter", "GenericCrafter", "GenericCrafter", "GenericCrafter", "GenericCrafter", "GenericCrafter", "GenericCrafter", "GenericCrafter", "Separator", "Separator", "GenericCrafter", "GenericCrafter", "GenericCrafter", "Incinerator", "GenericCrafter", "GenericCrafter", "HeatCrafter", "HeatProducer", "HeatProducer", "HeatProducer", "HeatProducer", "HeatConductor", "HeatConductor", "HeatConductor", "ItemIncinerator", "HeatCrafter", "GenericCrafter", "HeatCrafter", "HeatCrafter", "HeatCrafter", "HeatProducer", "Wall", "Wall", "Wall", "Wall", "Wall", "Wall", "Wall", "Wall", "Wall", "Wall", "Wall", "Wall", "Door", "Door", "Wall", "Wall", "Wall", "Wall", "Thruster", "Wall", "Wall", "Wall", "Wall", "AutoDoor", "Wall", "Wall", "Wall", "Wall", "ShieldWall", "MendProjector", "MendProjector", "OverdriveProjector", "OverdriveProjector", "ForceProjector", "ShockMine", "Radar", "BuildTurret", "RegenProjector", "ShockwaveTower", "BaseShield", "BaseShield", "Conveyor", "Conveyor", "StackConveyor", "ArmoredConveyor", "Junction", "BufferedItemBridge", "ItemBridge", "Sorter", "Sorter", "Router", "Router", "OverflowGate", "OverflowGate", "Unloader", "MassDriver", "Duct", "Duct", "DuctRouter", "OverflowDuct", "OverflowDuct", "DuctBridge", "DirectionalUnloader", "StackConveyor", "StackRouter", "UnitCargoLoader", "UnitCargoUnloadPoint", "Pump", "Pump", "Pump", "Conduit", "Conduit", "ArmoredConduit", "LiquidRouter", "LiquidRouter", "LiquidRouter", "LiquidJunction", "LiquidBridge", "LiquidBridge", "Pump", "ArmoredConduit", "LiquidJunction", "DirectionLiquidBridge", "LiquidRouter", "LiquidRouter", "LiquidRouter", "PowerNode", "PowerNode", "PowerNode", "PowerDiode", "Battery", "Battery", "ConsumeGenerator", "ThermalGenerator", "ConsumeGenerator", "ConsumeGenerator", "ConsumeGenerator", "SolarGenerator", "SolarGenerator", "NuclearReactor", "ImpactReactor", "BeamNode", "BeamNode", "LongPowerNode", "ThermalGenerator", "ConsumeGenerator", "ConsumeGenerator", "VariableReactor", "HeaterGenerator", "Drill", "Drill", "Drill", "Drill", "SolidPump", "AttributeCrafter", "Fracker", "AttributeCrafter", "WallCrafter", "WallCrafter", "BeamDrill", "BeamDrill", "BurstDrill", "BurstDrill", "CoreBlock", "CoreBlock", "CoreBlock", "CoreBlock", "CoreBlock", "CoreBlock", "StorageBlock", "StorageBlock", "StorageBlock", "StorageBlock", "ItemTurret", "ItemTurret", "ItemTurret", "ItemTurret", "LiquidTurret", "PowerTurret", "PowerTurret", "TractorBeamTurret", "ItemTurret", "ItemTurret", "PointDefenseTurret", "LiquidTurret", "ItemTurret", "ItemTurret", "ItemTurret", "ItemTurret", "ItemTurret", "LaserTurret", "ItemTurret", "ItemTurret", "ContinuousLiquidTurret", "ItemTurret", "ItemTurret", "PowerTurret", "ContinuousTurret", "ItemTurret", "ItemTurret", "PowerTurret", "UnitFactory", "UnitFactory", "UnitFactory", "Reconstructor", "Reconstructor", "Reconstructor", "Reconstructor", "RepairTurret", "RepairTurret", "UnitFactory", "UnitFactory", "UnitFactory", "Reconstructor", "Reconstructor", "Reconstructor", "Reconstructor", "UnitAssembler", "UnitAssembler", "UnitAssembler", "UnitAssemblerModule", "RepairTower", "PayloadConveyor", "PayloadRouter", "PayloadConveyor", "PayloadRouter", "PayloadMassDriver", "PayloadMassDriver", "PayloadDeconstructor", "PayloadDeconstructor", "Constructor", "Constructor", "PayloadLoader", "PayloadUnloader", "PowerSource", "PowerVoid", "ItemSource", "ItemVoid", "LiquidSource", "LiquidVoid", "PayloadSource", "PayloadVoid", "HeatProducer", "LightBlock", "LaunchPad", "LaunchPad", "LandingPad", "Accelerator", "MessageBlock", "SwitchBlock", "LogicBlock", "LogicBlock", "LogicBlock", "MemoryBlock", "MemoryBlock", "LogicDisplay", "LogicDisplay", "TileableLogicDisplay", "CanvasBlock", "CanvasBlock", "MessageBlock", "LogicBlock", "MemoryBlock", "MessageBlock", "SwitchBlock"]
	var regions: Array = ["environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "environment", "ore", "ore", "ore", "ore", "ore", "ore", "ore", "ore", "ore", "ore", "ore", "ore", "ore", "ore", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "crafting", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "defense", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "distribution", "liquid", "liquid", "liquid", "liquid", "liquid", "liquid", "liquid", "liquid", "liquid", "liquid", "liquid", "liquid", "liquid", "liquid", "liquid", "liquid", "liquid", "liquid", "liquid", "power", "power", "power", "power", "power", "power", "power", "power", "power", "power", "power", "power", "power", "power", "power", "power", "power", "power", "power", "power", "power", "power", "power", "production", "production", "production", "production", "production", "production", "production", "production", "production", "production", "production", "production", "production", "production", "storage", "storage", "storage", "storage", "storage", "storage", "storage", "storage", "storage", "storage", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "turrets", "units", "units", "units", "units", "units", "units", "units", "units", "units", "units - erekir", "units - erekir", "units - erekir", "units - erekir", "units - erekir", "units - erekir", "units - erekir", "units - erekir", "units - erekir", "units - erekir", "units - erekir", "units - erekir", "payloads", "payloads", "payloads", "payloads", "payloads", "payloads", "payloads", "payloads", "payloads", "payloads", "payloads", "payloads", "sandbox", "sandbox", "sandbox", "sandbox", "sandbox", "sandbox", "sandbox", "sandbox", "sandbox", "sandbox", "campaign", "campaign", "campaign", "campaign", "logic", "logic", "logic", "logic", "logic", "logic", "logic", "logic", "logic", "logic", "logic", "logic", "logic", "logic", "logic", "logic", "logic"]
	var legacy: Array = ["legacy-mech-pad", "legacy-unit-factory", "legacy-unit-factory-air", "legacy-unit-factory-ground", "command-center"]
	var done: Array = []
	var done_names: Array = []
	var done_types: Array = []
	var done_regions: Array = []
	var construct_blocks: Array = []
	var legacy_done: Array = []
	for i in range(assignments.size()):
		if i == 5:
			for size in range(1, max_block_size + 1):
				construct_blocks.append(size)
		if i == 404:
			legacy_done = legacy.duplicate()
		done.append(assignments[i])
		done_names.append(content_names[i])
		done_types.append(types[i])
		done_regions.append(regions[i])
		if i == throw_at:
			return {"assignments": done, "content_names": done_names, "types": done_types, "regions": done_regions, "construct_blocks": construct_blocks, "legacy": legacy_done, "throws": true, "error": error, "completed": i}
	return {"assignments": done, "content_names": done_names, "types": done_types, "regions": done_regions, "construct_blocks": construct_blocks, "legacy": legacy_done, "throws": false, "error": null, "completed": assignments.size()}
