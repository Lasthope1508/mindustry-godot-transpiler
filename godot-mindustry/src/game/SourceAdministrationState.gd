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
