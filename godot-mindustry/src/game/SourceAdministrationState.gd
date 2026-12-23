extends RefCounted
class_name SourceAdministrationState

# Administration.blacklistDos(String) (N2684, Administration.java):
#     public synchronized void blacklistDos(String address){
#         dosBlacklist.add(address);
# Frame: dos_blacklist is the precomputed ObjectSet as an Array; address is the argument. GD duplicates and adds with set semantics; the synchronized qualifier is not modeled.
static func source_administration_blacklist_dos_state(dos_blacklist: Array, address: String) -> Dictionary:
	var updated: Array = dos_blacklist.duplicate()
	if not updated.has(address):
		updated.append(address)
	return {"dos_blacklist": updated}

# Administration.unBlacklistDos(String) (N2684, Administration.java):
#     public synchronized void unBlacklistDos(String address){
#         dosBlacklist.remove(address);
# Frame: dos_blacklist is the precomputed ObjectSet as an Array; address is the argument. GD duplicates and erases; the synchronized qualifier is not modeled.
static func source_administration_un_blacklist_dos_state(dos_blacklist: Array, address: String) -> Dictionary:
	var updated: Array = dos_blacklist.duplicate()
	updated.erase(address)
	return {"dos_blacklist": updated}

# Administration queries (N2614, batch C8-27
# SLOT-A4 -- Tier A). One select query over
# the playerInfo map in Administration.java:
# 455-456. Frame: playerInfo is live server
# state; the frame supplies a snapshot of its
# values as player_infos, each entry already
# carrying the whitelisted flag that
# isWhitelisted(id, adminUsid) would compute
# (isWhitelisted itself is not ported) --
# the GD function only applies the select.

# Administration.isDosBlacklisted(String) (Administration.java:103-105):
#     public synchronized boolean isDosBlacklisted(String address){
#         return dosBlacklist.contains(address);
#     }
# The ObjectSet contains check is precomputed by the frame as
# dos_blacklisted; the GD function only wraps it in the envelope.
static func source_administration_is_dos_blacklisted_state(dos_blacklisted: bool) -> Dictionary:
	return {"is_dos_blacklisted": dos_blacklisted}

# Administration.getKickTime(String, String) (Administration.java:108-110):
#     public long getKickTime(String uuid, String ip){
#         return Math.max(getInfo(uuid).lastKicked, kickedIPs.get(ip, 0L));
#     }
# getInfo(uuid).lastKicked is precomputed as last_kicked and
# kickedIPs.get(ip, 0L) as kicked_ip_time (the ObjectMap.get
# default 0 is already included); the GD function only applies
# Math.max via maxi().
static func source_administration_get_kick_time_state(last_kicked: int, kicked_ip_time: int) -> Dictionary:
	return {"kick_time": maxi(last_kicked, kicked_ip_time)}

# Administration.getSubnetBans() (Administration.java:121-123):
#     public Seq<String> getSubnetBans(){
#         return subnetBans;
#     }
# Passthrough alias (the getBy precedent): the frame supplies
# the subnetBans Seq as an Array; the GD function returns it
# unchanged in the envelope.
static func source_administration_get_subnet_bans_state(subnet_bans: Array) -> Dictionary:
	return {"subnet_bans": subnet_bans}

# Administration.isSubnetBanned(String) (Administration.java:135-137):
#     public boolean isSubnetBanned(String ip){
#         return subnetBans.contains(ip::startsWith);
#     }
# The subnetBans.contains(ip::startsWith) predicate is
# precomputed by the frame as any_subnet_prefix_matches; no
# Seq or method reference is modeled in GD.
static func source_administration_is_subnet_banned_state(any_subnet_prefix_matches: bool) -> Dictionary:
	return {"is_subnet_banned": any_subnet_prefix_matches}

# Administration.addChatFilter(ChatFilter) (N2684, Administration.java):
#     public void addChatFilter(ChatFilter filter){
#         chatFilters.add(filter);
# Frame: chat_filters is the filter sequence as descriptors; filter is the descriptor. GD duplicates and appends; the filter is only registered, never invoked.
static func source_administration_add_chat_filter_state(chat_filters: Array, filter: Variant) -> Dictionary:
	var updated: Array = chat_filters.duplicate()
	updated.append(filter)
	return {"chat_filters": updated}

# Administration.filterMessage(Player, String) (N2751, Administration.java:152-159):
#     public @Nullable String filterMessage(Player player, String message){
#         String current = message;
#         for(ChatFilter f : chatFilters){
#             current = f.filter(player, current);
#             if(current == null) return null;
#         }
#         return current;
#     }
# Frame: filter_results holds each ChatFilter result precomputed in
# chatFilters order; GD walks it in order and a null result suppresses
# the message immediately (later filters not evaluated). No filters
# returns the message unchanged; an empty string is not suppression.
static func source_administration_filter_message_state(player: Variant, message: Variant, filter_results: Array) -> Dictionary:
	var current: Variant = message
	var evaluated := 0
	for result in filter_results:
		evaluated += 1
		current = result
		if current == null:
			return {"message": null, "filters_evaluated": evaluated, "player": player}
	return {"message": current, "filters_evaluated": evaluated, "player": player}

# Administration.addActionFilter(ActionFilter) (N2684, Administration.java):
#     public void addActionFilter(ActionFilter filter){
#         actionFilters.add(filter);
# Frame: action_filters is the filter sequence as descriptors; filter is the descriptor. GD duplicates and appends; the filter is only registered, never invoked.
static func source_administration_add_action_filter_state(action_filters: Array, filter: Variant) -> Dictionary:
	var updated: Array = action_filters.duplicate()
	updated.append(filter)
	return {"action_filters": updated}

# Administration.allowAction(Player, ActionType, Tile, Cons<PlayerAction>) (N2751, Administration.java:167-169):
#     public boolean allowAction(Player player, ActionType type, Tile tile, Cons<PlayerAction> setter){
#         return allowAction(player, type, action -> setter.get(action.set(player, type, tile)));
#     }
# Frame: delegates the sibling allowAction/3 of this slice; tile is set
# on the action before the outer setter runs (Java order), so the outer
# setter fields merge over {tile} and may overwrite it.
static func source_administration_allow_action_state(player: Variant, action_type: Variant, tile: Variant, setter_action: Dictionary, filter_results: Array) -> Dictionary:
	var merged: Dictionary = {"tile": tile}
	for field in setter_action:
		merged[field] = setter_action[field]
	return source_administration_allow_action_setter_state(player, action_type, merged, filter_results)

# Administration.allowAction(Player, ActionType, Cons<PlayerAction>) (N2751, Administration.java:172-188):
#     public boolean allowAction(Player player, ActionType type, Cons<PlayerAction> setter){
#         if(player == null) return true;
#         PlayerAction act = Pools.obtain(PlayerAction.class, PlayerAction::new);
#         act.player = player;
#         act.type = type;
#         setter.get(act);
#         for(ActionFilter filter : actionFilters){
#             if(!filter.allow(act)){
#                 Pools.free(act);
#                 return false;
#             }
#         }
#         Pools.free(act);
#         return true;
#     }
# Frame: null player is always allowed (setter not called, no filter
# evaluated, no pooled action); otherwise GD builds the action
# {player, type}, applies the setter fields over it (the setter may
# overwrite player/type), then walks the precomputed filter results in
# order, short-circuiting on the first false. Pools.free runs on both
# verdict paths.
static func source_administration_allow_action_setter_state(player: Variant, action_type: Variant, setter_action: Dictionary, filter_results: Array) -> Dictionary:
	if player == null:
		return {"allowed": true, "setter_called": false, "filters_evaluated": 0, "action": null, "action_freed": false}
	var act: Dictionary = {"player": player, "type": action_type}
	for field in setter_action:
		act[field] = setter_action[field]
	var evaluated := 0
	for allowed in filter_results:
		evaluated += 1
		if not allowed:
			return {"allowed": false, "setter_called": true, "filters_evaluated": evaluated, "action": act, "action_freed": true}
	return {"allowed": true, "setter_called": true, "filters_evaluated": evaluated, "action": act, "action_freed": true}

# Administration.getPlayerLimit() (Administration.java:190-192):
#     public int getPlayerLimit(){
#         return Core.settings.getInt("playerlimit", headless ? 30 : 0);
#     }
# Settings frame: the frame supplies whether a "playerlimit"
# value is stored and its value, plus the headless flag; the
# GD function only applies the getInt default (30 headless,
# 0 otherwise).
static func source_administration_get_player_limit_state(stored_present: bool, stored_value: int, headless: bool) -> Dictionary:
	return {"player_limit": stored_value if stored_present else (30 if headless else 0)}

# Administration.setPlayerLimit(int) (N2751, Administration.java:194-196):
#     public void setPlayerLimit(int limit){
#         Core.settings.put("playerlimit", limit);
#     }
# Frame: settings-put descriptor; GD emits the single op
# [put, playerlimit, limit] with the key literal built in GD. No
# clamping: zero and negative limits pass through as Java does.
static func source_administration_set_player_limit_state(limit: int) -> Dictionary:
	return {"ops": [["put", "playerlimit", limit]]}

# Administration.isStrict() (Administration.java:198-200):
#     public boolean isStrict(){
#         return Config.strict.bool();
#     }
# Config.bool() is a settings read; the frame supplies the
# already-resolved bool directly -- this slice does NOT wait
# for the A7 Config port.
static func source_administration_is_strict_state(strict_value: bool) -> Dictionary:
	return {"is_strict": strict_value}

# Administration.allowsCustomClients() (Administration.java:202-204):
#     public boolean allowsCustomClients(){
#         return Config.allowCustomClients.bool();
#     }
# Config.bool() is a settings read; the frame supplies the
# already-resolved bool directly -- this slice does NOT wait
# for the A7 Config port.
static func source_administration_allows_custom_clients_state(allow_custom_clients_value: bool) -> Dictionary:
	return {"allows_custom_clients": allow_custom_clients_value}

# Administration.getAdmins() (Administration.java:294-301):
#     public Seq<PlayerInfo> getAdmins(){
#         Seq<PlayerInfo> result = new Seq<>();
#         for(PlayerInfo info : playerInfo.values()){
#             if(info.admin){
#                 result.add(info);
#             }
#         }
#         return result;
#     }
# The playerInfo.values() snapshot is precomputed by the frame
# as player_infos, each entry carrying its admin flag; the GD
# function only applies the select.
static func source_administration_get_admins_state(player_infos: Array) -> Dictionary:
	var admins: Array = []
	for info in player_infos:
		if info.get("admin", false):
			admins.append(info)
	return {"admins": admins}

# Administration.getBanned() (Administration.java:307-314):
#     public Seq<PlayerInfo> getBanned(){
#         Seq<PlayerInfo> result = new Seq<>();
#         for(PlayerInfo info : playerInfo.values()){
#             if(info.banned){
#                 result.add(info);
#             }
#         }
#         return result;
#     }
# The playerInfo.values() snapshot is precomputed by the frame
# as player_infos, each entry carrying its banned flag; the GD
# function only applies the select.
static func source_administration_get_banned_state(player_infos: Array) -> Dictionary:
	var banned: Array = []
	for info in player_infos:
		if info.get("banned", false):
			banned.append(info)
	return {"banned": banned}

# Administration.getBannedIPs() (Administration.java:320-322):
#     public Seq<String> getBannedIPs(){
#         return bannedIPs;
#     }
# Passthrough alias (the getBy precedent): the frame supplies
# the bannedIPs Seq as an Array; the GD function returns it
# unchanged in the envelope. This does not include the IPs of
# ID-banned players.
static func source_administration_get_banned_ips_state(banned_ips: Array) -> Dictionary:
	return {"banned_ips": banned_ips}

# Administration.isWhitelistEnabled() (Administration.java:355-357):
#     public boolean isWhitelistEnabled(){
#         return Config.whitelist.bool();
#     }
# Config.bool() is a settings read; the frame supplies the
# already-resolved bool directly -- this slice does NOT wait
# for the A7 Config port.
static func source_administration_is_whitelist_enabled_state(whitelist_value: bool) -> Dictionary:
	return {"is_whitelist_enabled": whitelist_value}

# Administration.isWhitelisted(String, String) (Administration.java:359-361):
#     public boolean isWhitelisted(String id, String usid){
#         return !isWhitelistEnabled() || whitelist.contains(usid + id);
#     }
# The whitelist.contains key is usid + id (usid FIRST) and
# its result is precomputed as whitelist_contains;
# isWhitelistEnabled() is precomputed as whitelist_enabled.
static func source_administration_is_whitelisted_state(whitelist_enabled: bool, whitelist_contains: bool) -> Dictionary:
	return {"is_whitelisted": not whitelist_enabled or whitelist_contains}

# Administration.isIPBanned(String) (Administration.java:381-383):
#     public boolean isIPBanned(String ip){
#         return bannedIPs.contains(ip, false) || (findByIP(ip) != null && findByIP(ip).banned) || (steam && ip.startsWith("steam") && SteamAdmin.isBanned(ip));
#     }
# Five bools precomputed: bannedIPs.contains(ip, false),
# findByIP(ip) != null, findByIP(ip).banned, the steam branch
# guard (steam && ip.startsWith("steam")), and
# SteamAdmin.isBanned(ip). SteamAdmin is NOT modeled.
static func source_administration_is_ip_banned_state(banned_ips_contains: bool, found_by_ip: bool, found_banned: bool, steam_branch_applies: bool, steam_banned: bool) -> Dictionary:
	return {"is_ip_banned": banned_ips_contains or (found_by_ip and found_banned) or (steam_branch_applies and steam_banned)}

# Administration.isIDBanned(String) (Administration.java:385-387):
#     public boolean isIDBanned(String uuid){
#         return getCreateInfo(uuid).banned;
#     }
# VALUE-FRAME: getCreateInfo(uuid) has an allocation
# side-effect (it creates a PlayerInfo when absent); the
# frame supplies only the banned field VALUE, the allocation
# is not modeled. getInfo(String) is NOT taken in this
# slice (it calls getCreateInfo -- creating a new
# PlayerInfo is a real side-effect).
static func source_administration_is_id_banned_state(banned: bool) -> Dictionary:
	return {"is_id_banned": banned}

# Administration.isNameBanned(String) (Administration.java:389-391):
#     public boolean isNameBanned(String name){
#         return bannedNames.size > 0 && bannedNames.contains(p -> p.matcher(name).find());
#     }
# The regex match is NOT modeled: the frame supplies only
# the bannedNames size and whether any pattern matches
# the name.
static func source_administration_is_name_banned_state(banned_names_size: int, any_pattern_matches: bool) -> Dictionary:
	return {"is_name_banned": banned_names_size > 0 and any_pattern_matches}

# Administration.isAdmin(String, String) (Administration.java:393-396):
#     public boolean isAdmin(String id, String usid){
#         PlayerInfo info = getCreateInfo(id);
#         return info.admin && usid.equals(info.adminUsid);
#     }
# VALUE-FRAME: the two fields of getCreateInfo(id) are
# precomputed (info.admin as admin, usid.equals(info.adminUsid)
# as usid_matches); the getCreateInfo allocation is not
# modeled.
static func source_administration_is_admin_state(admin: bool, usid_matches: bool) -> Dictionary:
	return {"is_admin": admin and usid_matches}

# Administration.findByName(String) (Administration.java:399-410):
#     public ObjectSet<PlayerInfo> findByName(String name){
#         ObjectSet<PlayerInfo> result = new ObjectSet<>();
#         for(PlayerInfo info : playerInfo.values()){
#             if(info.lastName.equalsIgnoreCase(name) || info.names.contains(name, false)
#             || Strings.stripColors(Strings.stripColors(info.lastName)).equals(name)
#             || info.ips.contains(name, false) || info.id.equals(name)){
#                 result.add(info);
#             }
#         }
#         return result;
#     }
# Frame: each player_infos entry carries id, last_name,
# last_name_stripped (Strings.stripColors applied twice,
# precomputed), names and ips. GD applies the five-way
# match; equalsIgnoreCase is to_lower() on both sides.
# ObjectSet dedupes by id -- GD tracks seen ids.
static func source_administration_find_by_name_state(player_infos: Array, name: String) -> Dictionary:
	var found: Array = []
	var seen: Dictionary = {}
	var name_lower: String = name.to_lower()
	for info in player_infos:
		var info_id: String = str(info.get("id", ""))
		if seen.has(info_id):
			continue
		var last_name: String = str(info.get("last_name", ""))
		var names: Array = info.get("names", [])
		var ips: Array = info.get("ips", [])
		if last_name.to_lower() == name_lower or name in names or str(info.get("last_name_stripped", "")) == name or name in ips or info_id == name:
			seen[info_id] = true
			found.append(info)
	return {"found": found}

# Administration.searchNames(String) (Administration.java:414-423):
#     public ObjectSet<PlayerInfo> searchNames(String name){
#         ObjectSet<PlayerInfo> result = new ObjectSet<>();
#         for(PlayerInfo info : playerInfo.values()){
#             if(info.names.contains(n -> n.toLowerCase().contains(name.toLowerCase()) || Strings.stripColors(n).trim().toLowerCase().contains(name))){
#                 result.add(info);
#             }
#         }
#         return result;
#     }
# Frame: each player_infos entry carries names_lower (each
# name lowercased, precomputed) and names_stripped_lower
# (Strings.stripColors(n).trim().toLowerCase(), precomputed).
# Note the second branch keeps the query as given -- GD does
# NOT lowercase name there. ObjectSet dedupes by id.
static func source_administration_search_names_state(player_infos: Array, name: String) -> Dictionary:
	var found: Array = []
	var seen: Dictionary = {}
	var name_lower: String = name.to_lower()
	for info in player_infos:
		var info_id: String = str(info.get("id", ""))
		if seen.has(info_id):
			continue
		var matched: bool = false
		for n in info.get("names_lower", []):
			if str(n).find(name_lower) != -1:
				matched = true
				break
		if not matched:
			for n in info.get("names_stripped_lower", []):
				if str(n).find(name) != -1:
					matched = true
					break
		if matched:
			seen[info_id] = true
			found.append(info)
	return {"found": found}

# Administration.findByIPs(String) (Administration.java:426-435):
#     public Seq<PlayerInfo> findByIPs(String ip){
#         Seq<PlayerInfo> result = new Seq<>();
#         for(PlayerInfo info : playerInfo.values()){
#             if(info.ips.contains(ip, false)){
#                 result.add(info);
#             }
#         }
#         return result;
#     }
# Frame: each player_infos entry carries its ips Array;
# GD applies the contains check (exact, case-sensitive).
static func source_administration_find_by_ips_state(player_infos: Array, ip: String) -> Dictionary:
	var found: Array = []
	for info in player_infos:
		var ips: Array = info.get("ips", [])
		if ip in ips:
			found.append(info)
	return {"found": found}

# Administration.getInfoOptional(String) (Administration.java:442-444):
#     public PlayerInfo getInfoOptional(String id){
#         return playerInfo.get(id);
#     }
# PlayerInfo is represented by its id String; ObjectMap.get
# absent returns null. Unlike getInfo, this creates nothing.
# getInfo(String) is NOT taken in this slice (it calls
# getCreateInfo -- creating a new PlayerInfo is a real
# side-effect).
static func source_administration_get_info_optional_state(info_present: bool, info_id: String) -> Dictionary:
	return {"info": info_id if info_present else null}

# Administration.findByIP(String) (Administration.java:446-452):
#     public PlayerInfo findByIP(String ip){
#         for(PlayerInfo info : playerInfo.values()){
#             if(info.ips.contains(ip, false)){
#                 return info;
#             }
#         }
#         return null;
#     }
# Frame: each player_infos entry carries its ips Array;
# GD returns the first match, or null in the envelope
# when absent (the N2653 Dictionary-envelope precedent
# for nullable returns).
static func source_administration_find_by_ip_state(player_infos: Array, ip: String) -> Dictionary:
	for info in player_infos:
		var ips: Array = info.get("ips", [])
		if ip in ips:
			return {"player_info": info}
	return {"player_info": null}

# Administration.getWhitelisted() (Administration.java:455-456):
#     public Seq<PlayerInfo> getWhitelisted(){
#         return playerInfo.values().toSeq().select(p -> isWhitelisted(p.id, p.adminUsid));
#     }
# The whitelisted player infos, in snapshot
# order; entries without the flag are
# dropped.
static func source_administration_get_whitelisted_state(player_infos: Array) -> Dictionary:
	var whitelisted: Array = []
	for info in player_infos:
		if info.get("whitelisted", false):
			whitelisted.append(info)
	return {"whitelisted": whitelisted}

# Administration.Config.isNum() (Administration.java:574-576):
#         public boolean isNum(){
#             return defaultValue instanceof Integer;
# Frame (C8-26 SLOT-A7): VALUE-FRAME -- the frame supplies defaultValue;
# GD applies the instanceof check. GD `is int` does NOT match a bool
# (typeof separates the two), so Boolean defaults are correctly not
# numbers.
static func source_administration_config_is_num_state(default_value: Variant) -> Dictionary:
	return {"is_num": default_value is int}

# Administration.Config.isBool() (Administration.java:578-580):
#         public boolean isBool(){
#             return defaultValue instanceof Boolean;
# Frame (C8-26 SLOT-A7): VALUE-FRAME -- the frame supplies defaultValue;
# GD applies the instanceof check (`is bool`).
static func source_administration_config_is_bool_state(default_value: Variant) -> Dictionary:
	return {"is_bool": default_value is bool}

# Administration.Config.isString() (Administration.java:582-584):
#         public boolean isString(){
#             return defaultValue instanceof String;
# Frame (C8-26 SLOT-A7): VALUE-FRAME -- the frame supplies defaultValue;
# GD applies the instanceof check (`is String`).
static func source_administration_config_is_string_state(default_value: Variant) -> Dictionary:
	return {"is_string": default_value is String}

# Administration.Config.get() (Administration.java:586-588):
#         public Object get(){
#             return Core.settings.get(key, defaultValue);
# Frame (C8-26 SLOT-A7): SETTINGS-FRAME -- the frame supplies whether a
# value is stored for key, the stored value, and defaultValue; GD only
# applies the stored-or-default selection. The key itself never crosses
# the frame.
static func source_administration_config_get_state(stored_present: bool, stored_value: Variant, default_value: Variant) -> Dictionary:
	return {"value": stored_value if stored_present else default_value}

# Administration.Config.bool() (Administration.java:590-592):
#         public boolean bool(){
#             return Core.settings.getBool(key, (Boolean)defaultValue);
# Frame (C8-26 SLOT-A7): SETTINGS-FRAME -- the frame supplies whether a
# bool is stored for key, the stored bool, and defaultValue; GD only
# applies the stored-or-default selection. The (Boolean) cast on
# defaultValue is assumed by the frame -- Java would ClassCastException
# on a wrong-typed default; that is out of frame.
static func source_administration_config_bool_state(stored_present: bool, stored_value: bool, default_value: bool) -> Dictionary:
	return {"bool_value": stored_value if stored_present else default_value}

# Administration.Config.num() (Administration.java:594-596):
#         public int num(){
#             return Core.settings.getInt(key, (Integer)defaultValue);
# Frame (C8-26 SLOT-A7): SETTINGS-FRAME -- the frame supplies whether an
# int is stored for key, the stored int, and defaultValue; GD only
# applies the stored-or-default selection. The (Integer) cast on
# defaultValue is assumed by the frame -- Java would ClassCastException
# on a wrong-typed default; that is out of frame.
static func source_administration_config_num_state(stored_present: bool, stored_value: int, default_value: int) -> Dictionary:
	return {"num_value": stored_value if stored_present else default_value}

# Administration.Config.string() (Administration.java:598-600):
#         public String string(){
#             return Core.settings.getString(key, (String)defaultValue);
# Frame (C8-26 SLOT-A7): SETTINGS-FRAME -- the frame supplies whether a
# String is stored for key, the stored String, and defaultValue; GD only
# applies the stored-or-default selection. The (String) cast on
# defaultValue is assumed by the frame -- Java would ClassCastException
# on a wrong-typed default; that is out of frame.
static func source_administration_config_string_state(stored_present: bool, stored_value: String, default_value: String) -> Dictionary:
	return {"string_value": stored_value if stored_present else default_value}

# Administration.Config.set(Object) (N2751, Administration.java:602-605):
#         public void set(Object value){
#             Core.settings.put(key, value);
#             changed.run();
#         }
# Frame: settings-put descriptor + changed-callback flag; GD emits ops
# [put, key, value] then [changed] in Java order (the put runs before
# changed.run()). The value passes by identity, null included.
static func source_administration_config_set_state(key: String, value: Variant) -> Dictionary:
	return {"ops": [["put", key, value], ["changed"]], "changed_called": true}

# Administration.Config.isDefault() (Administration.java:607-609):
#         public boolean isDefault(){
#             return Structs.eq(get(), defaultValue);
# Frame (C8-26 SLOT-A7): VALUE-FRAME -- Structs.eq is a null-safe
# equals; the frame supplies the current resolved value (get() applied
# to the stored settings) and defaultValue. The frame only pins
# scalar/String pairs of the same declared type -- GD == on Dictionaries
# compares by value, and GD == across bool/int differs from Java
# .equals, so those are out of frame.
static func source_administration_config_is_default_state(current_value: Variant, default_value: Variant) -> Dictionary:
	return {"is_default": current_value == default_value}

# Administration.Config.debug() (N2887 twin-register, owner N2630,
# Administration.java:611-613): private static delegate to
# Config.debug.bool(); N2630 already owns both lines and ported the
# body as source_administration_debug_state below -- this registers
# the method under its real Config name, exact-empty, no re-claim.
# Frame supplies the resolved settings bool.
static func source_administration_config_debug_state(debug_value: bool) -> Dictionary:
	return {"debug": debug_value}

# Administration.debug() (Administration.java:611-612):
#     private static boolean debug(){
#         return Config.debug.bool();
#     }
# Private static in Java (the NetServer.invalid
# private precedent of C8-27 A2). Config.bool()
# is a settings read (the A2 Config family,
# N2617); the frame supplies the already
# resolved bool.
static func source_administration_debug_state(debug_value: bool) -> Dictionary:
	return {"debug": debug_value}

# arc Strings.stripColors (N2626, C8-28 SLOT-B5):
# Strings.java:190-213 + parseColorMarkup
# (arc Strings.java:228-256), frame decided in
# C8-25 7.1 -- the same helper as SourceMapState
# (one copy per home, per the C8-28 SLOT-B5
# draft). Scans one char at a time; on "["
# tries to parse a color tag after it: "#"
# + 1-8 hex digits + "]" is stripped; "[["
# is an escape (keeps ONE "[" and re-examines
# the second "[" as a new tag); "[]" (pop) is
# stripped; a known color name + "]" is stripped
# only when the name is in the arc-default
# Colors table (Colors.java:55-103 reset():
# 38 UPPER names plus the lowercase
# no-underscore copy of each); an unknown name
# keeps the whole "[name]" literally; a "["
# at the end of the string is kept.
# Colors.get is an exact map lookup, so the
# match is case-sensitive. LIMIT: color names
# registered by mods at runtime (outside the
# arc-default table) are out of frame (C8-25 7.1).
const _STRIP_COLOR_NAMES := {
	"CLEAR": true, "BLACK": true, "WHITE": true, "LIGHT_GRAY": true, "GRAY": true, "DARK_GRAY": true, "LIGHT_GREY": true, "GREY": true, "DARK_GREY": true, "BLUE": true, "NAVY": true, "ROYAL": true, "SLATE": true, "SKY": true, "CYAN": true, "TEAL": true, "GREEN": true, "ACID": true, "LIME": true, "FOREST": true, "OLIVE": true, "YELLOW": true, "GOLD": true, "GOLDENROD": true, "ORANGE": true, "BROWN": true, "TAN": true, "BRICK": true, "RED": true, "SCARLET": true, "CRIMSON": true, "CORAL": true, "SALMON": true, "PINK": true, "MAGENTA": true, "PURPLE": true, "VIOLET": true, "MAROON": true,
	"clear": true, "black": true, "white": true, "lightgray": true, "gray": true, "darkgray": true, "lightgrey": true, "grey": true, "darkgrey": true, "blue": true, "navy": true, "royal": true, "slate": true, "sky": true, "cyan": true, "teal": true, "green": true, "acid": true, "lime": true, "forest": true, "olive": true, "yellow": true, "gold": true, "goldenrod": true, "orange": true, "brown": true, "tan": true, "brick": true, "red": true, "scarlet": true, "crimson": true, "coral": true, "salmon": true, "pink": true, "magenta": true, "purple": true, "violet": true, "maroon": true,
}


static func _is_hex_digit(ch: String) -> bool:
	return (ch >= "0" and ch <= "9") or (ch >= "a" and ch <= "f") or (ch >= "A" and ch <= "F")


static func _parse_color_markup(text: String, start: int) -> int:
	if start >= text.length():
		return -1
	var first: String = text.substr(start, 1)
	if first == "#":
		var j := start + 1
		while j < text.length():
			var ch: String = text.substr(j, 1)
			if ch == "]":
				if j < start + 2 or j > start + 9:
					break
				return j - start
			if not _is_hex_digit(ch):
				break
			j += 1
		return -1
	if first == "[":
		return -2
	if first == "]":
		return 0
	var j := start + 1
	while j < text.length():
		var ch: String = text.substr(j, 1)
		if ch != "]":
			j += 1
			continue
		if not _STRIP_COLOR_NAMES.has(text.substr(start, j - start)):
			return -1
		return j - start
	return -1


static func _strip_colors(text: String) -> String:
	var out := ""
	var i := 0
	while i < text.length():
		var c: String = text.substr(i, 1)
		if c == "[":
			var length := _parse_color_markup(text, i + 1)
			if length >= 0:
				i += length + 2
			else:
				out += c
				i += 1
		else:
			out += c
			i += 1
	return out

# PlayerInfo.plainLastName() (N2626, Administration.java:640-642):
#         public String plainLastName(){
#             return Strings.stripColors(lastName);
#         }
# A pure delegate into _strip_colors(lastName);
# the lastName field is precomputed by the frame.
# PlayerInfo (Administration.java:616) comes
# after Config (Administration.java:509), so
# this function sits after the Config block.
static func source_player_info_plain_last_name_state(last_name: String) -> Dictionary:
	return {"plain_last_name": _strip_colors(last_name)}

# Administration mutators (N2695, C8-33 SLOT-B8).
# Frame: state Dictionary {subnet_bans: Array,
# banned_names: Array, player_info: Dictionary,
# modified: bool} mutated in place; save() only
# sets the modified flag. The ban/unban IP/ID
# family and forceSave are Windows-line Tier-C
# and are not ported here.

# Administration.removeSubnetBan(String)
# (Administration.java:125-128): ordered Seq.remove
# deletes the first equals match and shifts the
# rest left; a null ip removes the first null
# entry. save() runs even when nothing matched.
static func source_administration_remove_subnet_ban_state(ip: Variant, state: Dictionary) -> Dictionary:
	var bans: Array = state.get("subnet_bans", [])
	for i in bans.size():
		if bans[i] == ip:
			bans.remove_at(i)
			break
	source_administration_save_state(state)
	return {"state": state, "modified": state.get("modified", false)}

# Administration.addSubnetBan(String)
# (Administration.java:130-133): Seq.add appends
# unconditionally, duplicates and null included.
static func source_administration_add_subnet_ban_state(ip: Variant, state: Dictionary) -> Dictionary:
	var bans: Array = state.get("subnet_bans", [])
	bans.append(ip)
	source_administration_save_state(state)
	return {"state": state, "modified": state.get("modified", false)}

# Administration.addNameBan(String)
# (Administration.java:139-142): Pattern.compile
# with CASE_INSENSITIVE (flag 2). A compile
# failure throws before the add and the save, so
# the precomputed compile_error leaves state and
# modified untouched.
static func source_administration_add_name_ban_state(regex: String, compile_error: String, state: Dictionary) -> Dictionary:
	if compile_error != "":
		return {"state": state, "modified": state.get("modified", false), "error": compile_error}
	var names: Array = state.get("banned_names", [])
	names.append({"pattern": regex, "flags": 2})
	source_administration_save_state(state)
	return {"state": state, "modified": state.get("modified", false), "error": ""}

# Administration.getCreateInfo(String)
# (Administration.java:459-468), private callee
# modelled for adminPlayer/unAdminPlayer: an
# absent id creates the info, puts it and saves.
static func _administration_get_create_info(state: Dictionary, id: String) -> Dictionary:
	var player_info: Dictionary = state.get("player_info", {})
	if player_info.has(id):
		return player_info[id]
	var info := {"id": id, "admin": false, "admin_usid": null}
	player_info[id] = info
	source_administration_save_state(state)
	return info

# Administration.adminPlayer(String, String)
# (Administration.java:328-338): wasAdmin is read
# before adminUsid/admin are overwritten.
static func source_administration_admin_player_state(id: String, usid: String, state: Dictionary) -> Dictionary:
	var info := _administration_get_create_info(state, id)
	var was_admin: bool = info.get("admin", false)
	info["admin_usid"] = usid
	info["admin"] = true
	source_administration_save_state(state)
	return {"state": state, "modified": state.get("modified", false), "was_admin": was_admin}

# Administration.unAdminPlayer(String)
# (Administration.java:344-353): getCreateInfo runs
# before the admin check, so an absent id is
# created and saved yet returns false; adminUsid
# is never cleared.
static func source_administration_un_admin_player_state(id: String, state: Dictionary) -> Dictionary:
	var info := _administration_get_create_info(state, id)
	if not info.get("admin", false):
		return {"state": state, "modified": state.get("modified", false), "was_admin": false}
	info["admin"] = false
	source_administration_save_state(state)
	return {"state": state, "modified": state.get("modified", false), "was_admin": true}

# Administration.save() (Administration.java:
# 470-472): only the modified flag is set; the
# settings write lives in forceSave (Windows
# line, not ported).
static func source_administration_save_state(state: Dictionary) -> Dictionary:
	state["modified"] = true
	return {"state": state, "modified": true}

# Administration.forceSave() (Administration.java:474-484): settings are
# written only when both modified and loaded are true, then modified is reset.
# The settings backend is outside this pure state adapter; persisted reports
# that the guarded write branch was taken while preserving the source fields.
static func source_administration_force_save_state(state: Dictionary) -> Dictionary:
	var persisted := bool(state.get("modified", false)) and bool(state.get("loaded", false))
	if persisted:
		state["modified"] = false
	return {"state": state, "modified": bool(state.get("modified", false)), "persisted": persisted}

# Administration.load() (N2888, Administration.java:486-503): loaded is set
# true first, then the five data fields are overwritten wholesale from
# settings JSON with empty supplier defaults, in Java read order. Each
# banned-names regex compiles CASE_INSENSITIVE (flags 2) and appends to the
# existing banned_names list, which is never cleared first; a bad regex is
# swallowed and the loop continues. modified is untouched.
static func source_administration_load_state(state: Dictionary, settings: Dictionary, compile_results: Array) -> Dictionary:
	state["loaded"] = true
	state["player_info"] = settings.get("player-data", {})
	state["kicked_ips"] = settings.get("ip-kicks", {})
	state["banned_ips"] = settings.get("ip-bans", [])
	state["whitelist"] = settings.get("whitelist-ids", [])
	state["subnet_bans"] = settings.get("banned-subnets", [])
	var banned_names: Array = state.get("banned_names", [])
	var regexes: Array = settings.get("banned-names", [])
	for i in regexes.size():
		if i < compile_results.size() and compile_results[i] == true:
			banned_names.append({"pattern": regexes[i], "flags": 2})
	state["banned_names"] = banned_names
	return {"state": state, "loaded": true, "player_info": state["player_info"], "kicked_ips": state["kicked_ips"], "banned_ips": state["banned_ips"], "whitelist": state["whitelist"], "subnet_bans": state["subnet_bans"], "banned_names": banned_names, "ops": [["get_json", "player-data"], ["get_json", "ip-kicks"], ["get_json", "ip-bans"], ["get_json", "whitelist-ids"], ["get_json", "banned-subnets"], ["get_json", "banned-names"]], "modified": state.get("modified", false)}

# Administration.banPlayer(String) (N2887, Administration.java:216-218):
# banPlayerID(uuid) runs first; a true result short-circuits the
# || and getInfo/banPlayerIP never evaluate. On a false ID leg,
# getInfo(uuid).lastIP feeds banPlayerIP; getInfo is getCreateInfo,
# so absent info is created with lastIP "<unknown>" and that literal
# is IP-banned. Frame supplies both callee results precomputed.
static func source_administration_ban_player_state(uuid: String, ban_id_result: bool, info_present: bool, last_ip: Variant, ban_ip_result: bool) -> Dictionary:
	if ban_id_result:
		return {"banned": true, "ops": [["ban_player_id", uuid]], "ip_leg_evaluated": false, "info_created": false}
	var ip: Variant = last_ip if info_present else "<unknown>"
	return {"banned": ban_ip_result, "ops": [["ban_player_id", uuid], ["get_info", uuid], ["ban_player_ip", ip]], "ip_leg_evaluated": true, "info_created": not info_present}

# Administration.banPlayerIP(String) (Administration.java:224-239): an
# already-banned IP returns false without saving; otherwise every PlayerInfo
# that has used the IP is marked banned, the IP is appended, save() marks the
# state modified, and the source ban event is represented by event_fired.
static func source_administration_ban_player_ip_state(ip: String, state: Dictionary) -> Dictionary:
	var banned_ips: Array = state.get("banned_ips", [])
	if banned_ips.has(ip):
		return {"state": state, "modified": bool(state.get("modified", false)), "banned": false, "event_fired": false}
	var player_info: Dictionary = state.get("player_info", {})
	for key in player_info:
		var info: Dictionary = player_info[key]
		var ips: Array = info.get("ips", [])
		if ips.has(ip):
			info["banned"] = true
	banned_ips.append(ip)
	state["banned_ips"] = banned_ips
	source_administration_save_state(state)
	return {"state": state, "modified": true, "banned": true, "event_fired": true}

# Administration.banPlayerID(String) (Administration.java:241-253): an
# already-banned player returns false; otherwise getCreateInfo creates an
# absent PlayerInfo, marks it banned, saves and fires the source ban event.
static func source_administration_ban_player_id_state(id: String, state: Dictionary) -> Dictionary:
	var player_info: Dictionary = state.get("player_info", {})
	if player_info.has(id) and bool(player_info[id].get("banned", false)):
		return {"state": state, "modified": bool(state.get("modified", false)), "banned": false, "event_fired": false}
	var info := _administration_get_create_info(state, id)
	info["banned"] = true
	source_administration_save_state(state)
	return {"state": state, "modified": true, "banned": true, "event_fired": true}

# Administration player-info transforms (N2696,
# C8-33 SLOT-B9). Frame extends the N2695 state
# Dictionary with whitelist: Array and
# kicked_ips: Dictionary; info dicts carry
# admin_usid/times_kicked/last_kicked/last_name/
# last_ip/times_joined/names/ips with PlayerInfo
# defaults when absent. getCreateInfo stays the
# N2695 private helper. The ban/unban IP/ID
# family and forceSave are Windows-line Tier-C
# and are not ported here.

# Administration.handleKicked(String, String,
# long) (Administration.java:113-119): now_millis
# is the precomputed Time.millis(); kickedIPs and
# lastKicked both keep the max of stored and
# now_millis + duration. No save() of its own --
# only getInfo creating an absent info saves.
static func source_administration_handle_kicked_state(uuid: String, ip: String, duration: int, now_millis: int, state: Dictionary) -> Dictionary:
	var kicked_ips: Dictionary = state.get("kicked_ips", {})
	var until := now_millis + duration
	kicked_ips[ip] = maxi(int(kicked_ips.get(ip, 0)), until)
	state["kicked_ips"] = kicked_ips
	var info := _administration_get_create_info(state, uuid)
	var times_kicked := int(info.get("times_kicked", 0)) + 1
	info["times_kicked"] = times_kicked
	var last_kicked := maxi(until, int(info.get("last_kicked", 0)))
	info["last_kicked"] = last_kicked
	return {"state": state, "modified": state.get("modified", false), "times_kicked": times_kicked, "last_kicked": last_kicked}

# Administration.updatePlayerJoined(String,
# String, String) (Administration.java:207-214):
# lastName/lastIP overwritten, timesJoined counts
# every call, names/ips append only when absent
# (contains(name, false) is case sensitive). No
# save() of its own.
static func source_administration_update_player_joined_state(id: String, ip: String, name: String, state: Dictionary) -> Dictionary:
	var info := _administration_get_create_info(state, id)
	info["last_name"] = name
	info["last_ip"] = ip
	var times_joined := int(info.get("times_joined", 0)) + 1
	info["times_joined"] = times_joined
	var names: Array = info.get("names", [])
	if not names.has(name):
		names.append(name)
	info["names"] = names
	var ips: Array = info.get("ips", [])
	if not ips.has(ip):
		ips.append(ip)
	info["ips"] = ips
	return {"state": state, "modified": state.get("modified", false), "times_joined": times_joined}

# Administration.whitelist(String)
# (Administration.java:363-369): the key is
# adminUsid + id; a fresh info has a null
# adminUsid, so Java string concat makes the key
# start with the literal null text. A duplicate
# returns false with no add and no save.
static func source_administration_whitelist_state(id: String, state: Dictionary) -> Dictionary:
	var info := _administration_get_create_info(state, id)
	var admin_usid: Variant = info.get("admin_usid", null)
	var key := ("null" if admin_usid == null else str(admin_usid)) + id
	var whitelist: Array = state.get("whitelist", [])
	if whitelist.has(key):
		return {"state": state, "modified": state.get("modified", false), "whitelisted": false}
	whitelist.append(key)
	state["whitelist"] = whitelist
	source_administration_save_state(state)
	return {"state": state, "modified": state.get("modified", false), "whitelisted": true}

# Administration.unwhitelist(String)
# (Administration.java:371-379): ordered
# Seq.remove deletes only the first equals match
# and saves; an absent key returns false with no
# save, but getCreateInfo may still have created
# and saved a fresh info.
static func source_administration_unwhitelist_state(id: String, state: Dictionary) -> Dictionary:
	var info := _administration_get_create_info(state, id)
	var admin_usid: Variant = info.get("admin_usid", null)
	var key := ("null" if admin_usid == null else str(admin_usid)) + id
	var whitelist: Array = state.get("whitelist", [])
	if whitelist.has(key):
		whitelist.erase(key)
		state["whitelist"] = whitelist
		source_administration_save_state(state)
		return {"state": state, "modified": state.get("modified", false), "unwhitelisted": true}
	return {"state": state, "modified": state.get("modified", false), "unwhitelisted": false}

# Administration.getInfo(String)
# (Administration.java:438-440): plain delegation
# to getCreateInfo -- an absent id is created,
# put and saved; an existing id returns the same
# info untouched.
static func source_administration_get_info_state(id: String, state: Dictionary) -> Dictionary:
	var info := _administration_get_create_info(state, id)
	return {"state": state, "modified": state.get("modified", false), "info": info}

# Administration.getCreateInfo(String) (N2698,
# Administration.java:459-468):
#     private PlayerInfo getCreateInfo(String id){
#         if(playerInfo.containsKey(id)){
#             return playerInfo.get(id);
#         }else{
#             PlayerInfo info = new PlayerInfo(id);
#             playerInfo.put(id, info);
#             save();
#             return info;
#         }
#     }
# Frame: the N2695/N2696 state Dictionary,
# mutated in place. This ports the private
# callee those slices modelled as the
# _administration_get_create_info helper;
# behaviour is unchanged -- a hit returns the
# same info entry untouched, a miss creates
# {id, admin: false, admin_usid: null}, puts
# it and saves. The ban/unban IP/ID family
# and forceSave are Windows-line Tier-C and
# are not ported here.
static func source_administration_get_create_info_state(id: String, state: Dictionary) -> Dictionary:
	var player_info: Dictionary = state.get("player_info", {})
	var created: bool = not player_info.has(id)
	var info := _administration_get_create_info(state, id)
	return {"state": state, "modified": state.get("modified", false), "info": info, "created": created}

# Administration.java:256-276. State projection only: event_fired describes
# PlayerIpUnbanEvent; generated dispatch and live Events.fire remain open.
# Seq.remove(ip, false) removes the first equal occurrence, preserving aliases.
static func source_administration_unban_player_ip_state(ip: String, state: Dictionary) -> Dictionary:
	var banned_ips: Array = state["banned_ips"]
	var found: bool = banned_ips.has(ip)
	var player_info: Dictionary = state["player_info"]
	for info: Dictionary in player_info.values():
		if Array(info["ips"]).has(ip):
			info["banned"] = false
			found = true
	banned_ips.erase(ip)
	if found:
		source_administration_save_state(state)
	return {"state": state, "modified": state["modified"], "unbanned": found, "event_fired": found}

# Administration.java:279-291. getCreateInfo runs before the guard, so a
# missing ID is created/saved even when this method returns false.
# Arc Seq.removeAll removes ONE match for EACH element of info.ips.
# Event player lookup and live dispatch remain open (zero method credit).
static func source_administration_unban_player_id_state(id: String, state: Dictionary) -> Dictionary:
	var info: Dictionary = _administration_get_create_info(state, id)
	if not info.get("banned", false):
		return {"state": state, "modified": state["modified"], "unbanned": false, "event_fired": false}
	info["banned"] = false
	var banned_ips: Array = state["banned_ips"]
	for ip in info["ips"]:
		banned_ips.erase(ip)
	source_administration_save_state(state)
	return {"state": state, "modified": state["modified"], "unbanned": true, "event_fired": true}

# Administration.PlayerAction.set(Player, ActionType, Tile) (N2888,
# Administration.java:714-719): assigns player/type/tile on the pooled
# action and returns it. Unit and every other field keep stale pooled
# values; nothing is cleared.
static func source_administration_player_action_set_tile_state(state: Dictionary, player: Variant, type: Variant, tile: Variant) -> Dictionary:
	state["player"] = player
	state["type"] = type
	state["tile"] = tile
	return {"state": state, "player": player, "type": type, "tile": tile, "unit": state.get("unit", null)}

# Administration.PlayerAction.set(Player, ActionType, Unit) (N2888,
# Administration.java:721-726): assigns player/type/unit on the pooled
# action and returns it. Tile and every other field keep stale pooled
# values; nothing is cleared.
static func source_administration_player_action_set_unit_state(state: Dictionary, player: Variant, type: Variant, unit: Variant) -> Dictionary:
	state["player"] = player
	state["type"] = type
	state["unit"] = unit
	return {"state": state, "player": player, "type": type, "unit": unit, "tile": state.get("tile", null)}

# Administration.PlayerAction.reset() (N2888, Administration.java:728-739):
# Poolable reset clears exactly nine fields. Rotation, payload, unit ids,
# unit command, building positions and ping fields keep stale values.
static func source_administration_player_action_reset_state(state: Dictionary) -> Dictionary:
	state["item"] = null
	state["item_amount"] = 0
	state["config"] = null
	state["player"] = null
	state["type"] = null
	state["tile"] = null
	state["block"] = null
	state["unit"] = null
	state["plans"] = null
	return {"state": state, "item": null, "item_amount": 0, "config": null, "player": null, "type": null, "tile": null, "block": null, "unit": null, "plans": null, "rotation": state.get("rotation", 0), "payload": state.get("payload", null), "unit_ids": state.get("unit_ids", null), "unit_command": state.get("unit_command", null), "building_positions": state.get("building_positions", null), "ping_text": state.get("ping_text", null), "ping_x": state.get("ping_x", 0.0), "ping_y": state.get("ping_y", 0.0)}
