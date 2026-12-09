extends RefCounted
class_name SourceGameState


# Difficulty/Gamemode/AttackIndicators family (N2634, batch C8-31
# SLOT-A16 -- Tier A). Seven accessors of
# mindustry.game.Difficulty (Difficulty.java),
# mindustry.game.Gamemode (Gamemode.java) and
# mindustry.game.AttackIndicators (AttackIndicators.java):
# localized (32), percentStat (36), percentStatNeg (40),
# valid (74), description (78), toString (83), list (16).
# All inputs are precomputed frame values -- no live
# game object is read. Function order follows
# the draft order within the family.
# (N2646, batch C8-34 SLOT-B13 -- Tier B, adds
# Difficulty.info (23) ahead of localized (32),
# in Java order.)


# Difficulty.info() (Difficulty.java:23-30):
#     public String info(){
#         String res =
#         (enemyHealthMultiplier == 1f ? "" : Core.bundle.format("difficulty.enemyHealthMultiplier", percentStat(enemyHealthMultiplier)) + "\n") +
#         (enemySpawnMultiplier == 1f ? "" : Core.bundle.format("difficulty.enemySpawnMultiplier", percentStat(enemySpawnMultiplier)) + "\n") +
#         (waveTimeMultiplier == 1f ? "" : Core.bundle.format("difficulty.waveTimeMultiplier", percentStatNeg(waveTimeMultiplier)) + "\n");
#
#         return res.isEmpty() ? Core.bundle.get("difficulty.nomodifiers") : res;
# Frame: The frame hands the three multipliers plus the precomputed bundle.format line texts (one per multiplier) and the precomputed "difficulty.nomodifiers" text; GD includes a line only when its multiplier differs from 1.0, appends a trailing newline per line, and falls back to the nomodifiers text when no line applies.
static func source_difficulty_info_state(enemy_health_multiplier: float, enemy_spawn_multiplier: float, wave_time_multiplier: float, health_line: String, spawn_line: String, wave_line: String, nomodifiers_text: String) -> Dictionary:
	var res := ""
	if enemy_health_multiplier != 1.0:
		res += health_line + "\n"
	if enemy_spawn_multiplier != 1.0:
		res += spawn_line + "\n"
	if wave_time_multiplier != 1.0:
		res += wave_line + "\n"
	return {"info": res if not res.is_empty() else nomodifiers_text}


# Difficulty.localized() (Difficulty.java:32-34):
#     public String localized(){
#         return Core.bundle.get("difficulty." + name());
# Frame: Bundle lookup is precomputed; the frame hands the localized string.
static func source_difficulty_localized_state(difficulty_name: String, localized: String) -> Dictionary:
	return {"localized": localized}


# Difficulty.percentStat(float) (Difficulty.java:36-38):
#     static String percentStat(float val){
#         return ((int)(val * 100 - 100) > 0 ? "[negstat]+" : "[stat]") + (int)(val * 100 - 100) + "%[]";
# Frame: Java (int) truncates toward zero; GD int() does the same.
static func source_difficulty_percent_stat_state(val: float) -> Dictionary:
	return {"stat": ("[negstat]+" if int(val * 100 - 100) > 0 else "[stat]") + str(int(val * 100 - 100)) + "%[]"}


# Difficulty.percentStatNeg(float) (Difficulty.java:40-42):
#     static String percentStatNeg(float val){
#         return ((int)(val * 100 - 100) > 0 ? "[stat]+" : "[negstat]") + (int)(val * 100 - 100) + "%[]";
# Frame: Java (int) truncates toward zero; GD int() does the same.
static func source_difficulty_percent_stat_neg_state(val: float) -> Dictionary:
	return {"stat": ("[stat]+" if int(val * 100 - 100) > 0 else "[negstat]") + str(int(val * 100 - 100)) + "%[]"}


# Gamemode.valid(Map) (Gamemode.java:74-76):
#     public boolean valid(Map map){
#         return validator.get(map);
# Frame: The validator is resolved by the frame; GD only echoes the precomputed bool.
static func source_gamemode_valid_state(valid: bool) -> Dictionary:
	return {"valid": valid}


# Gamemode.description() (Gamemode.java:78-80):
#     public String description(){
#         return Core.bundle.get("mode." + name() + ".description");
# Frame: Bundle lookup is precomputed; the frame hands the description string.
static func source_gamemode_description_state(mode_name: String, description: String) -> Dictionary:
	return {"description": description}


# Gamemode.toString() (Gamemode.java:83-85):
#     public String toString(){
#         return Core.bundle.get("mode." + name() + ".name");
# Frame: Bundle lookup is precomputed; the frame hands the display name.
static func source_gamemode_to_string_state(mode_name: String, display_name: String) -> Dictionary:
	return {"to_string": display_name}


# AttackIndicators.list() (AttackIndicators.java:16-18):
#     public LongSeq list(){
#         return indicators;
# Frame: LongSeq maps to Array of int; the frame hands a snapshot Array.
static func source_attack_indicators_list_state(indicators: Array) -> Dictionary:
	return {"indicators": indicators}
