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
