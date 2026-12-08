extends RefCounted
class_name SourceAdministrationState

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
