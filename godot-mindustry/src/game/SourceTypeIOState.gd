extends RefCounted
class_name SourceTypeIOState

# TypeIO read-decode family (N2611, batch C8-27
# SLOT-A1 -- Tier A). The thirteen read*
# delegates of TypeIO.java:909-1222. Frame: the
# GD functions receive the values the Java
# Reads stream would have produced, already
# read (precomputed) -- there is no stream in
# GD. Helper callees inside the Java bodies
# (readItem, readString, readStrings,
# content.getByID, Team.get, Effect.get,
# Sounds.getSound) are NOT ported; the frame
# supplies their resolved values. Function
# order follows the Java order (909 -> 1221).

# TypeIO.readVec2(Reads, Vec2) (TypeIO.java:909-910):
#     public static Vec2 readVec2(Reads read, Vec2 base){
#         return base.set(read.f(), read.f());
#     }
# Vec2.set replaces both components with the
# read values, so the base components are
# carried for frame fidelity and the result is
# exactly the two read floats.
static func source_type_io_read_vec2_vec2_state(base_x: float, base_y: float, fx: float, fy: float) -> Dictionary:
	return {"x": fx, "y": fy}

# TypeIO.readVec2(Reads) (TypeIO.java:913-914):
#     public static Vec2 readVec2(Reads read){
#         return new Vec2(read.f(), read.f());
#     }
static func source_type_io_read_vec2_state(fx: float, fy: float) -> Dictionary:
	return {"x": fx, "y": fy}

# TypeIO.readItems(Reads, ItemStack) (TypeIO.java:971-972):
#     public static ItemStack readItems(Reads read, ItemStack stack){
#         return stack.set(readItem(read), read.i());
#     }
# ItemStack.set replaces item and amount, so
# the target stack contents are carried for
# frame fidelity and never reach the result.
# The item is the content name the frame
# resolved from readItem(read).
static func source_type_io_read_items_item_stack_state(item: String, amount: int, stack_item: String, stack_amount: int) -> Dictionary:
	return {"item": item, "amount": amount}

# TypeIO.readItems(Reads) (TypeIO.java:975-976):
#     public static ItemStack readItems(Reads read){
#         return new ItemStack(readItem(read), read.i());
#     }
static func source_type_io_read_items_state(item: String, amount: int) -> Dictionary:
	return {"item": item, "amount": amount}

# TypeIO.readTeam(Reads) (TypeIO.java:1016-1017):
#     public static Team readTeam(Reads read){
#         return Team.get(read.b());
#     }
# Team.get(id) is the team with that id; this
# frame carries a team by its id.
static func source_type_io_read_team_state(team_id: int) -> Dictionary:
	return {"team": team_id}

# TypeIO.readAction(Reads) (TypeIO.java:1024-1025):
#     public static AdminAction readAction(Reads read){
#         return AdminAction.all[read.b()];
#     }
# AdminAction.all is the enum values array;
# this frame carries the constant by its
# ordinal.
static func source_type_io_read_action_state(action_index: int) -> Dictionary:
	return {"action": action_index}

# TypeIO.readUnitType(Reads) (TypeIO.java:1032-1033):
#     public static UnitType readUnitType(Reads read){
#         return content.getByID(ContentType.unit, read.s());
#     }
# This frame carries content by its id; the
# getByID mapper/fallback semantics belong to
# the callee slice (N2551) and are not copied.
static func source_type_io_read_unit_type_state(unit_id: int) -> Dictionary:
	return {"unit_type": unit_id}

# TypeIO.readEffect(Reads) (TypeIO.java:1040-1041):
#     public static Effect readEffect(Reads read){
#         return Effect.get(read.us());
#     }
# Effect.get(id) is the effect with that id;
# this frame carries an effect by its id.
static func source_type_io_read_effect_state(effect_id: int) -> Dictionary:
	return {"effect": effect_id}

# TypeIO.readColor(Reads) (TypeIO.java:1048-1049):
#     public static Color readColor(Reads read){
#         return new Color(read.i());
#     }
# The arc Color(int) constructor decodes the
# packed rgba8888 int (arc Color.rgba8888):
# r from bits 24-31, g from bits 16-23, b from
# bits 8-15, a from bits 0-7, each divided by
# 255. Masking after the shift is bit-identical
# for the low 32 bits.
static func source_type_io_read_color_state(rgba: int) -> Dictionary:
	return {"r": float((rgba >> 24) & 0xff) / 255.0, "g": float((rgba >> 16) & 0xff) / 255.0, "b": float((rgba >> 8) & 0xff) / 255.0, "a": float(rgba & 0xff) / 255.0}

# TypeIO.readColor(Reads, Color) (TypeIO.java:1052-1053):
#     public static Color readColor(Reads read, Color color){
#         return color.set(read.i());
#     }
# Color.set(int) delegates to rgba8888(int), so
# the decode is identical to the plain overload
# and the target color channels are carried
# for frame fidelity only.
static func source_type_io_read_color_color_state(rgba: int, cr: float, cg: float, cb: float, ca: float) -> Dictionary:
	return {"r": float((rgba >> 24) & 0xff) / 255.0, "g": float((rgba >> 16) & 0xff) / 255.0, "b": float((rgba >> 8) & 0xff) / 255.0, "a": float(rgba & 0xff) / 255.0}

# TypeIO.readBulletType(Reads) (TypeIO.java:1096-1097):
#     public static BulletType readBulletType(Reads read){
#         return content.getByID(ContentType.bullet, read.s());
#     }
# Same delegate shape as readUnitType with the
# type fixed to ContentType.bullet (ordinal 3).
static func source_type_io_read_bullet_type_state(bullet_id: int) -> Dictionary:
	return {"bullet_type": bullet_id}

# TypeIO.readSound(Reads) (TypeIO.java:1114-1115):
#     public static Sound readSound(Reads read){
#         return Sounds.getSound(read.s());
#     }
# A pure lookup -- nothing is played. This
# frame carries the sound by the name the
# frame resolved from Sounds.getSound.
static func source_type_io_read_sound_state(sound_name: String) -> Dictionary:
	return {"sound": sound_name}

# TypeIO.readTraceInfo(Reads) (TypeIO.java:1221-1222):
#     public static TraceInfo readTraceInfo(Reads read){
#         return new TraceInfo(readString(read), readString(read), readString(read), read.b() == 1, read.b() == 1, read.i(), read.i(), readStrings(read), readStrings(read));
#     }
# Field names and order follow the real
# TraceInfo class (Administration.java:657-672):
# ip, uuid, locale, modded, mobile,
# timesJoined, timesKicked, ips, names. The
# two byte == 1 comparisons are precomputed
# into real bools by the frame.
static func source_type_io_read_trace_info_state(ip: String, uuid: String, locale: String, modded: bool, mobile: bool, times_joined: int, times_kicked: int, ips: Array, names: Array) -> Dictionary:
	return {"ip": ip, "uuid": uuid, "locale": locale, "modded": modded, "mobile": mobile, "times_joined": times_joined, "times_kicked": times_kicked, "ips": ips, "names": names}
