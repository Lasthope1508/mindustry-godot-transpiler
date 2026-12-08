extends RefCounted
class_name SourceNetState

# Net packet family (N2602, batch C8-25 SLOT-B --
# the first slice of the net cluster). Packet
# first (the base class), then Streamable (the
# subclass); within each class the functions
# follow Java order. Only the pure accessors are
# ported here: Packet.read/write/handle* and
# Streamable.read/add/close/finish are live IO
# and stay unported, as does the inner
# StreamBuilder class.

# Packet.allow(boolean) (Packet.java:25-27):
#     public boolean allow(boolean server){
#         return true;
#     }
# The body never reads the server parameter --
# a base packet is always allowed -- so the GD
# function takes no params (the N2583 zero-param
# constant precedent).
static func source_packet_allow_state() -> Dictionary:
	return {"allow": true}

# Packet.getPriority() (Packet.java:35-37):
#     public int getPriority(){
#         return priorityNormal;
#     }
# priorityNormal is a public static final int
# constant with value 1 (Packet.java:18). The
# result is a real int.
static func source_packet_get_priority_state() -> Dictionary:
	return {"priority": 1}

# Streamable.getPriority() (Streamable.java:
# 13-15), an override of the Packet method:
#     public int getPriority(){
#         return priorityHigh;
#     }
# priorityHigh is a public static final int
# constant with value 2 (Packet.java:20) -- a
# streamable is handled immediately, unlike the
# base packet. The result is a real int.
static func source_streamable_get_priority_state() -> Dictionary:
	return {"priority": 2}

# Streamable.allow(boolean) (Streamable.java:
# 18-20), an override of the Packet method:
#     public boolean allow(boolean server){
#         return !server;
#     }
# Unlike the base, this body reads the
# parameter: only the client side may receive
# a stream. The result is a real bool.
static func source_streamable_allow_state(server: bool) -> Dictionary:
	return {"allow": not server}

# Streamable.incremental() (Streamable.java:
# 23-25):
#     public boolean incremental(){
#         return false;
#     }
# A trivial default: a stream is handled all at
# once when received, not incrementally.
static func source_streamable_incremental_state() -> Dictionary:
	return {"incremental": false}

# NetClient + NetServer field reads (N2612,
# batch C8-27 SLOT-A2 -- Tier A), appended
# after the N2602 packet family above.
# NetClient first, then NetServer; within
# each class the functions follow Java
# order. Both classes are live objects,
# but these seven methods only read fields
# or delegate to a strategy -- the frame
# supplies the field values, the player
# count, the removed-id set contents and
# the assigned team already resolved.

# NetClient.isConnecting() (NetClient.java:675-676):
#    public boolean isConnecting(){
#        return connecting;
#     }
# The connecting field, flipped by the live connection
# lifecycle (not ported); this is only the field read.
static func source_net_client_is_connecting_state(connecting: bool) -> Dictionary:
	return {"is_connecting": connecting}

# NetClient.getPing() (NetClient.java:679-680):
#    public int getPing(){
#        return (int)ping;
#     }
# The Java body casts the float ping field to int,
# truncating toward zero (123.9 -> 123, -45.9 -> -45); GD
# int() truncates the same way.
static func source_net_client_get_ping_state(ping: float) -> Dictionary:
	return {"ping": int(ping)}

# NetClient.isEntityUsed(int) (NetClient.java:738-739):
#    public boolean isEntityUsed(int id){
#        return removed.contains(id);
#     }
# Despite the name, this tests the REMOVED id set: true
# means the id was removed this session. The frame
# supplies the set contents as removed_ids; the mutators
# addRemovedEntity/clearRemovedEntity are not ported.
static func source_net_client_is_entity_used_state(removed_ids: Array, id: int) -> Dictionary:
	return {"is_used": removed_ids.has(id)}

# NetServer.votesRequired() (NetServer.java:515-516):
#    public int votesRequired(){
#        return 2 + (Groups.player.size() > 4 ? 1 : 0);
#     }
# Two votes, plus one more once the player count exceeds
# 4. The frame supplies Groups.player.size() as
# player_count; the threshold is strict (4 players still
# need 2).
static func source_net_server_votes_required_state(player_count: int) -> Dictionary:
	return {"votes_required": 2 + (1 if player_count > 4 else 0)}

# NetServer.assignTeam(Player) (NetServer.java:519-520):
#    public Team assignTeam(Player current){
#        return assigner.assign(current, Groups.player);
#     }
# A pure delegate to the TeamAssigner strategy over
# Groups.player. The frame supplies the team the strategy
# assigned (by id); GD does not call the strategy.
static func source_net_server_assign_team_state(assigned_team: int) -> Dictionary:
	return {"team": assigned_team}

# NetServer.assignTeam(Player, Iterable) (NetServer.java:523-524):
#    public Team assignTeam(Player current, Iterable<Player> players){
#        return assigner.assign(current, players);
#     }
# The Iterable overload of the same delegate: the frame
# supplies the team the strategy assigned for the
# explicit player iterable (by id).
static func source_net_server_assign_team_iterable_state(assigned_team: int) -> Dictionary:
	return {"team": assigned_team}

# NetServer.invalid(float) (NetServer.java:667-668):
#    private static boolean invalid(float f){
#        return Float.isInfinite(f) || Float.isNaN(f);
#     }
# Private static in Java, ported as a GD helper (the
# validClientPlanConfig precedent): true for +/-infinity
# and NaN.
static func source_net_server_invalid_state(f: float) -> Dictionary:
	return {"invalid": is_inf(f) or is_nan(f)}
