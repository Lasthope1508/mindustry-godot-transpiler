extends RefCounted
class_name SourceNetState

const source_data_asset_state := preload("res://src/game/SourceDataAssetState.gd")

# Net packet family (N2602, batch C8-25 SLOT-B --
# the first slice of the net cluster). Packet
# first (the base class), then Streamable (the
# subclass); within each class the functions
# follow Java order. Only the pure accessors are
# ported here: Packet.read/write/handle* and
# Streamable.read/add/close/finish are live IO
# and stay unported. The inner StreamBuilder
# class keeps only its pure field reads here
# (progress/isDone, N2617); add/build/close
# stay unported.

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

# Streamable.StreamBuilder.progress() (Streamable.java:51-53):
#         public float progress(){
#             return (float)received / total;
# Frame (C8-26 SLOT-A7): VALUE-FRAME -- the frame supplies the received
# and total fields; GD applies the float division. total = 0 gives
# inf/NaN on both sides; proofs pin ordinary values only.
static func source_stream_builder_progress_state(received: int, total: int) -> Dictionary:
	return {"progress": float(received) / total}

# Streamable.StreamBuilder.add(byte[]) (Streamable.java:54-65):
# received grows by bytes.length first, then the bytes go to the
# incremental stream when present, else the plain buffer; an
# IOException is wrapped in RuntimeException with received already
# increased. Frame: fail_write models that IOException.
static func source_streamable_stream_builder_add_state(received: int, bytes: PackedByteArray, incremental_stream: Variant, fail_write: bool) -> Dictionary:
	var new_received: int = received + bytes.size()
	var ops: Array = [["add_received", new_received]]
	if incremental_stream != null:
		ops.append(["incremental_add", bytes])
	else:
		ops.append(["stream_write", bytes])
	if fail_write:
		return {"ops": ops, "received": new_received, "error": "RuntimeException: IOException"}
	return {"ops": ops, "received": new_received, "error": null}

# Streamable.StreamBuilder.build() (Streamable.java:67-71):
# Net.newPacket(type) callee result is the frame packet token; the
# buffer bytes attach as its stream. No isDone check, buffer and
# counters untouched, so a second build is independent.
static func source_streamable_stream_builder_build_state(type: int, stream_bytes: PackedByteArray, new_packet: Variant, received: int, total: int) -> Dictionary:
	var ops: Array = [["new_packet", type], ["attach_stream", stream_bytes]]
	return {"ops": ops, "packet": new_packet, "stream": stream_bytes.duplicate(), "buffer": stream_bytes, "received": received, "total": total}

# Streamable.StreamBuilder.isDone() (Streamable.java:74-76):
#         public boolean isDone(){
#             return received >= total;
# Frame (C8-26 SLOT-A7): VALUE-FRAME -- the frame supplies the received
# and total fields; GD applies the >= comparison.
static func source_stream_builder_is_done_state(received: int, total: int) -> Dictionary:
	return {"is_done": received >= total}

# Streamable.StreamBuilder.close() (Streamable.java:77-81):
# only the incremental stream is closed; the non-incremental
# builder close is a silent no-op.
static func source_streamable_stream_builder_close_state(incremental_stream: Variant) -> Dictionary:
	if incremental_stream != null:
		return {"ops": [["incremental_close"]], "closed": true}
	return {"ops": [], "closed": false}

# Streamable.IncrementalStream.add(byte[]) (Streamable.java:94-99):
# silently dropped when closed, finished, null, or empty (guard
# short-circuits in Java order); otherwise enqueued verbatim.
# The frame queue is never mutated.
static func source_streamable_incremental_stream_add_state(is_closed: bool, is_finished: bool, bytes: Variant, queue: Array) -> Dictionary:
	var result_queue: Array = queue.duplicate()
	if is_closed or is_finished or bytes == null or (bytes is PackedByteArray and bytes.is_empty()):
		return {"queue": result_queue, "added": false, "ops": []}
	result_queue.append(bytes)
	return {"queue": result_queue, "added": true, "ops": [["enqueue", bytes]]}

# Streamable.IncrementalStream.read(byte[],int,int)
# (Streamable.java:102-137): bounds check first (negative off/len
# short-circuits before b.length, null b then throws NPE, len 0
# past the end still throws), len 0 returns 0 even when closed,
# closed throws even with buffer left. Queue take only when the
# current buffer is null or exhausted; the closedSignal token is
# requeued at the tail, then finished returns -1 and unfinished
# throws, so later reads repeat. Copy never crosses a chunk
# boundary. Frame: queue entries are PackedByteArray chunks or
# the "closed_signal" token (same token finish/close enqueue);
# current_buffer is null, a chunk, or that token after a signal
# take. take_interrupted models InterruptedException wrapped in
# IOException with state kept; an empty queue on take would block
# in Java, modeled as blocked with no result. Input b and queue
# are never mutated; the updated copies come back in the result.
static func source_streamable_incremental_stream_read_bytes_state(b: Variant, off: int, len: int, is_closed: bool, is_finished: bool, current_buffer: Variant, current_offset: int, queue: Array, take_interrupted: bool) -> Dictionary:
	var ops: Array = []
	var result_queue: Array = queue.duplicate()
	var evaluated: bool = not (off < 0 or len < 0)
	if off < 0 or len < 0:
		return {"result": null, "error": "IndexOutOfBoundsException", "b": b, "current_buffer": current_buffer, "current_offset": current_offset, "queue": result_queue, "ops": ops, "blocked": false, "b_length_evaluated": evaluated}
	if b == null:
		return {"result": null, "error": "NullPointerException", "b": b, "current_buffer": current_buffer, "current_offset": current_offset, "queue": result_queue, "ops": ops, "blocked": false, "b_length_evaluated": evaluated}
	if len > b.size() - off:
		return {"result": null, "error": "IndexOutOfBoundsException", "b": b, "current_buffer": current_buffer, "current_offset": current_offset, "queue": result_queue, "ops": ops, "blocked": false, "b_length_evaluated": evaluated}
	if len == 0:
		return {"result": 0, "error": null, "b": b, "current_buffer": current_buffer, "current_offset": current_offset, "queue": result_queue, "ops": ops, "blocked": false, "b_length_evaluated": evaluated}
	if is_closed:
		return {"result": null, "error": "ClosedChannelException", "b": b, "current_buffer": current_buffer, "current_offset": current_offset, "queue": result_queue, "ops": ops, "blocked": false, "b_length_evaluated": evaluated}
	var buffer: Variant = current_buffer
	var offset: int = current_offset
	var buffer_length: int = 0
	if buffer is PackedByteArray:
		buffer_length = buffer.size()
	if buffer == null or offset >= buffer_length:
		ops.append(["queue_take"])
		if take_interrupted:
			return {"result": null, "error": "IOException: InterruptedException", "b": b, "current_buffer": current_buffer, "current_offset": current_offset, "queue": result_queue, "ops": ops, "blocked": false, "b_length_evaluated": evaluated}
		if result_queue.is_empty():
			return {"result": null, "error": null, "b": b, "current_buffer": current_buffer, "current_offset": current_offset, "queue": result_queue, "ops": ops, "blocked": true, "b_length_evaluated": evaluated}
		buffer = result_queue.pop_front()
		offset = 0
		if buffer is String and buffer == "closed_signal":
			result_queue.append("closed_signal")
			ops.append(["requeue_closed_signal"])
			if is_finished:
				return {"result": -1, "error": null, "b": b, "current_buffer": buffer, "current_offset": offset, "queue": result_queue, "ops": ops, "blocked": false, "b_length_evaluated": evaluated}
			return {"result": null, "error": "ClosedChannelException", "b": b, "current_buffer": buffer, "current_offset": offset, "queue": result_queue, "ops": ops, "blocked": false, "b_length_evaluated": evaluated}
	var available: int = buffer.size() - offset
	var bytes_to_copy: int = mini(len, available)
	var out_b: PackedByteArray = b.duplicate()
	for i in range(bytes_to_copy):
		out_b[off + i] = buffer[offset + i]
	ops.append(["arraycopy", offset, off, bytes_to_copy])
	return {"result": bytes_to_copy, "error": null, "b": out_b, "current_buffer": buffer, "current_offset": offset + bytes_to_copy, "queue": result_queue, "ops": ops, "blocked": false, "b_length_evaluated": evaluated}

# Streamable.IncrementalStream.read() (Streamable.java:139-143):
# delegates to the byte-array read over the shared singleByte;
# -1 stays -1 (singleByte untouched), otherwise the byte is
# unsigned via & 0xFF and singleByte is overwritten. Exceptions
# and the blocked take propagate from the delegate unchanged.
static func source_streamable_incremental_stream_read_single_state(is_closed: bool, is_finished: bool, current_buffer: Variant, current_offset: int, queue: Array, take_interrupted: bool, single_byte: PackedByteArray) -> Dictionary:
	var inner: Dictionary = source_streamable_incremental_stream_read_bytes_state(single_byte, 0, 1, is_closed, is_finished, current_buffer, current_offset, queue, take_interrupted)
	var mapped: Variant = null
	if inner.get("error") == null and inner.get("blocked") != true:
		mapped = -1 if inner.get("result") == -1 else (inner.get("b")[0] & 0xFF)
	return {"result": mapped, "error": inner.get("error"), "single_byte": inner.get("b"), "current_buffer": inner.get("current_buffer"), "current_offset": inner.get("current_offset"), "queue": inner.get("queue"), "ops": inner.get("ops"), "blocked": inner.get("blocked")}

# Streamable.IncrementalStream.finish() (Streamable.java:145-148):
# isFinished set, then the empty closedSignal enqueued; calling
# again enqueues a second signal. Queue entries stay readable.
static func source_streamable_incremental_stream_finish_state(is_finished: bool, queue: Array) -> Dictionary:
	var result_queue: Array = queue.duplicate()
	result_queue.append("closed_signal")
	return {"is_finished": true, "queue": result_queue, "ops": [["set_finished"], ["enqueue_closed_signal"]]}

# Streamable.IncrementalStream.close() (Streamable.java:151-156):
# isClosed set, queue cleared, then closedSignal enqueued, in
# that order; only the signal remains.
static func source_streamable_incremental_stream_close_state(is_closed: bool, queue: Array) -> Dictionary:
	return {"is_closed": true, "queue": ["closed_signal"], "ops": [["set_closed"], ["clear_queue"], ["enqueue_closed_signal"]], "cleared_count": queue.size()}

# Packets.KickReason bundle reads (N2630,
# batch C8-30 SLOT-A12 -- Tier A), appended
# after the N2602 packet family above.
# KickReason is the inner enum of Packets.java
# (lines 17-40); toString/extraText read the
# "server.kicked.<name>" bundle keys. The frame
# supplies the already-resolved bundle string
# (or null for extraText when the ".text" key
# is absent); GD only wraps it in the envelope.
# The six Packets twin methods
# (getPriority/allow/incremental) were
# ported later as N2867 (twin-register,
# original owner N2602).

# Packets.KickReason.toString() (Packets.java:35-36):
#     public String toString(){
#         return Core.bundle.get("server.kicked." + name());
#     }
# Bundle lookup, precomputed by the frame as
# localized; the enum name itself (reason_name)
# only selects which bundle key was read.
static func source_kick_reason_to_string_state(reason_name: String, localized: String) -> Dictionary:
	return {"to_string": localized}

# Packets.KickReason.extraText() (Packets.java:39-40):
#     public String extraText(){
#         return Core.bundle.getOrNull("server.kicked." + name() + ".text");
#     }
# getOrNull returns null when the ".text" key is
# absent, so the frame value is Variant.
static func source_kick_reason_extra_text_state(reason_name: String, localized_or_null: Variant) -> Dictionary:
	return {"extra_text": localized_or_null}

# Packets.Connect.getPriority() (Packets.java:55-57, N2867
# twin-register, owner N2602): return priorityHigh (= 2).
static func source_packets_connect_get_priority_state() -> Dictionary:
	return {"priority": 2}

# Packets.Disconnect.getPriority() (Packets.java:65-67,
# N2867 twin-register, owner N2602): return priorityHigh.
static func source_packets_disconnect_get_priority_state() -> Dictionary:
	return {"priority": 2}

# Packets.AssetStream.incremental() (Packets.java:81-83,
# N2867 twin-register, owner N2602): return true.
static func source_packets_asset_stream_incremental_state() -> Dictionary:
	return {"incremental": true}

# Packets.StreamBegin.allow(boolean) (Packets.java:98-100,
# N2867 twin-register, owner N2602): return !server.
static func source_packets_stream_begin_allow_state(server: bool) -> Dictionary:
	return {"allow": not server}

# Packets.StreamBegin.write(Writes) (Packets.java:102-107, N2889):
# stream descriptor, i(id) then i(total) then b(type).
static func source_packets_stream_begin_write_state(id: int, total: int, type: int) -> Dictionary:
	var type_byte := wrapi(type, -128, 128)
	return {"ops": [["i", id], ["i", total], ["b", type_byte]], "id": id, "total": total, "type": type_byte}

# Packets.StreamBegin.read(Reads) (Packets.java:109-114, N2889):
# id, total, type read back in the same order.
static func source_packets_stream_begin_read_state(id_value: int, total_value: int, type_value: int) -> Dictionary:
	return {"ops": [["i"], ["i"], ["b"]], "id": id_value, "total": total_value, "type": wrapi(type_value, -128, 128)}

# Packets.StreamChunk.allow(boolean) (Packets.java:122-124,
# N2867 twin-register, owner N2602): return !server.
static func source_packets_stream_chunk_allow_state(server: bool) -> Dictionary:
	return {"allow": not server}

# Packets.StreamChunk.write(Writes) (Packets.java:126-131, N2889):
# i(id), s of the short-narrowed length (wraps past 32767),
# then every data byte regardless of that wrap.
static func source_packets_stream_chunk_write_state(id: int, data: Array) -> Dictionary:
	var short_length := wrapi(data.size(), -32768, 32768)
	return {"ops": [["i", id], ["s", short_length], ["b", data]], "id": id, "data_length": data.size(), "short_length": short_length, "data": data}

# Packets.StreamChunk.read(Reads) (Packets.java:133-137, N2889):
# signed short length feeds the byte-array read; a negative
# length throws before any data is assigned, id already set.
static func source_packets_stream_chunk_read_state(id_value: int, short_length: int, data_bytes: Array) -> Dictionary:
	if short_length < 0:
		return {"ops": [["i"], ["s"], ["b", short_length]], "id": id_value, "data": [], "error": "NegativeArraySizeException"}
	return {"ops": [["i"], ["s"], ["b", short_length]], "id": id_value, "data": data_bytes.slice(0, short_length), "error": null}

# Packets.ConnectPacket.write(Writes) (Packets.java:148-168,
# N2889): build number first (not the version field), four
# strings, decoded uuid bytes, CRC32 long of the uuid decoded
# a second time, mobile byte, color, byte-narrowed mod count,
# then each mod string.
static func source_packets_connect_packet_write_state(version_build: int, version_type: Variant, name: Variant, locale: Variant, usid: Variant, uuid: Variant, uuid_bytes: Array, crc_value: int, mobile: bool, color: int, mods: Array) -> Dictionary:
	var ops: Array = [["i", version_build], ["write_string", version_type], ["write_string", name], ["write_string", locale], ["write_string", usid], ["decode_uuid", uuid], ["b", uuid_bytes], ["crc32", uuid], ["l", crc_value], ["b", 1 if mobile else 0], ["i", color], ["b", wrapi(mods.size(), -128, 128)]]
	for mod_name in mods:
		ops.append(["write_string", mod_name])
	return {"ops": ops, "mods_count_byte": wrapi(mods.size(), -128, 128), "crc_value": crc_value}

# Packets.ConnectPacket.read(Reads) (Packets.java:170-186,
# N2889): mirror reads, but the CRC long is never consumed;
# mobile is true only for byte exactly 1; a negative signed
# mod count throws after the earlier fields are assigned.
static func source_packets_connect_packet_read_state(version_value: int, version_type: Variant, name: Variant, locale: Variant, usid: Variant, id_bytes: Array, mobile_byte: int, color_value: int, total_mods: int, mod_strings: Array) -> Dictionary:
	var ops: Array = [["i"], ["read_string"], ["read_string"], ["read_string"], ["read_string"], ["b", 16], ["b"], ["i"], ["b"]]
	var uuid := Marshalls.raw_to_base64(PackedByteArray(id_bytes)) if not id_bytes.is_empty() else ""
	if total_mods < 0:
		return {"ops": ops, "version": version_value, "version_type": version_type, "name": name, "locale": locale, "usid": usid, "uuid": uuid, "mobile": mobile_byte == 1, "color": color_value, "mods": [], "error": "NegativeArraySizeException"}
	var mods: Array = []
	for i in total_mods:
		ops.append(["read_string"])
		mods.append(mod_strings[i] if i < mod_strings.size() else null)
	return {"ops": ops, "version": version_value, "version_type": version_type, "name": name, "locale": locale, "usid": usid, "uuid": uuid, "mobile": mobile_byte == 1, "color": color_value, "mods": mods, "error": null}

# Packets.ConnectPacket.getPriority() (Packets.java:189-191,
# N2867 twin-register, owner N2602): return priorityHigh.
static func source_packets_connect_packet_get_priority_state() -> Dictionary:
	return {"priority": 2}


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

# NetServer.sendWorldAndAssets(Player) (N2770,
# NetServer.java:319-328): external-assets branch
# verbatim -- determiningAssets=true,
# receivingAssets=false, hasConnected=false, then
# the sendAssetRequirements descriptor; else the
# sendWorldData descriptor with flags untouched
# (null). Player identity.
static func source_net_server_send_world_and_assets_state(player: Variant, has_external_assets: bool) -> Dictionary:
	if has_external_assets:
		return {"branch": "send_asset_requirements", "determining_assets": true, "receiving_assets": false, "has_connected": false, "ops": [["send_asset_requirements", player]], "player": player}
	return {"branch": "send_world_data", "determining_assets": null, "receiving_assets": null, "has_connected": null, "ops": [["send_world_data", player]], "player": player}

# NetServer.init() (NetServer.java:331-333, N2776):
# one register_client_commands descriptor per mod
# in eachClass visited order, duplicates kept.
# After sendWorldAndAssets (319), before
# votesRequired (515), Java order.
static func source_net_server_init_state(mods: Array) -> Dictionary:
	var ops: Array = []
	for mod in mods:
		ops.append(["register_client_commands", mod])
	return {"ops": ops, "registered": mods.duplicate()}


# NetServer.registerCommands (N2837,
# NetServer.java:335-513): entity descriptor.
# Six commands register in Java order with the
# cooldown map created before votekick; the
# optional invocation runs the matching handler
# over descriptor players, with filter/format
# callee results precomputed in context.
static func _net_server_parse_int(s: String) -> int:
	var text := s
	var negative := false
	if text.begins_with("-") or text.begins_with("+"):
		negative = text.begins_with("-")
		text = text.substr(1)
	if text.is_empty():
		return -2147483648
	for i in text.length():
		var c := text.unicode_at(i)
		if c < 48 or c > 57:
			return -2147483648
	var value := text.to_int()
	if negative:
		return -value if value <= 2147483648 else -2147483648
	return value if value <= 2147483647 else -2147483648


static func source_net_server_register_commands_state(command: String, args: Array, player: Dictionary, players: Array, commands: Array, context: Dictionary) -> Dictionary:
	var registrations: Array = [["help", "[page]", "Lists all commands."], ["t", "<message...>", "Send a message only to your teammates."], ["a", "<message...>", "Send a message only to admins."], ["votekick", "[player] [reason...]", "Vote to kick a player with a valid reason."], ["vote", "<y/n/c>", "Vote to kick the current player. Admins can cancel the voting with 'c'."], ["sync", "", "Re-synchronize world state."]]
	var ops: Array = []
	for i in registrations.size():
		if i == 3:
			ops.append(["create_cooldowns"])
		ops.append(["register", registrations[i][0], registrations[i][1], registrations[i][2]])
	var currently_kicking: Variant = context.get("currently_kicking")
	var last_sync_time: int = context.get("last_sync_time", 0)
	var handled := command in ["help", "t", "a", "votekick", "vote", "sync"]
	if command == "help":
		if args.size() > 0 and _net_server_parse_int(str(args[0])) == -2147483648:
			ops.append(["send_message", player.get("name"), "[scarlet]'page' must be a number."])
		else:
			var per_page := 6
			var page: int = _net_server_parse_int(str(args[0])) if args.size() > 0 else 1
			var pages := int(ceil(float(commands.size()) / float(per_page)))
			page -= 1
			if page >= pages or page < 0:
				ops.append(["send_message", player.get("name"), "[scarlet]'page' must be a number between[orange] 1[] and[orange] " + str(pages) + "[scarlet]."])
			else:
				var result := "[orange]-- Commands Page[lightgray] " + str(page + 1) + "[gray]/[lightgray]" + str(pages) + "[orange] --\n\n"
				for i in range(per_page * page, mini(per_page * (page + 1), commands.size())):
					var cmd: Dictionary = commands[i]
					result += "[orange] /" + str(cmd.get("text")) + "[white] " + str(cmd.get("param_text")) + "[lightgray] - " + str(cmd.get("description")) + "\n"
				ops.append(["send_message", player.get("name"), result])
	elif command == "t":
		ops.append(["filter_message", player.get("name"), args[0]])
		var message: Variant = context.get("filtered_message")
		if message != null:
			var raw := "[#" + str(context.get("team_color")) + "]<T> " + str(context.get("formatted"))
			for other in players:
				if other.get("team") == player.get("team"):
					ops.append(["send_message_from", other.get("name"), raw, player.get("name"), message])
	elif command == "a":
		if not player.get("admin", false):
			ops.append(["send_message", player.get("name"), "[scarlet]You must be an admin to use this command."])
		else:
			var raw := "[#" + str(context.get("admin_chat_color")) + "]<A> " + str(context.get("formatted"))
			for other in players:
				if other.get("admin", false):
					ops.append(["send_message_from", other.get("name"), raw, player.get("name"), args[0]])
	elif command == "votekick":
		if not context.get("enable_votekick", false):
			ops.append(["send_message", player.get("name"), "[scarlet]Vote-kick is disabled on this server."])
		elif players.size() < 3:
			ops.append(["send_message", player.get("name"), "[scarlet]At least 3 players are needed to start a votekick."])
		elif player.get("is_local", false):
			ops.append(["send_message", player.get("name"), "[scarlet]Just kick them yourself if you're the host."])
		elif currently_kicking != null:
			ops.append(["send_message", player.get("name"), "[scarlet]A vote is already in progress."])
		elif args.is_empty():
			var builder := "[orange]Players to kick: \n"
			for other in players:
				if not other.get("admin", false) and other.get("con_present", false) and other.get("name") != player.get("name"):
					builder += "[lightgray] " + str(other.get("name")) + "[accent] (#" + str(other.get("id")) + ")\n"
			ops.append(["send_message", player.get("name"), builder])
		elif args.size() == 1:
			ops.append(["send_message", player.get("name"), "[orange]You need a valid reason to kick the player. Add a reason after the player name."])
		else:
			var found: Variant = null
			var arg0 := str(args[0])
			if arg0.length() > 1 and arg0.begins_with("#") and _net_server_parse_int(arg0.substr(1)) != -2147483648:
				var wanted := _net_server_parse_int(arg0.substr(1))
				for other in players:
					if other.get("id") == wanted:
						found = other
						break
			else:
				for other in players:
					if str(other.get("name")).to_lower() == arg0.to_lower():
						found = other
						break
			if found == null:
				ops.append(["send_message", player.get("name"), "[scarlet]No player [orange]'" + arg0 + "'[scarlet] found."])
			elif found.get("name") == player.get("name"):
				ops.append(["send_message", player.get("name"), "[scarlet]You can't vote to kick yourself."])
			elif found.get("admin", false):
				ops.append(["send_message", player.get("name"), "[scarlet]Did you really expect to be able to kick an admin?"])
			elif found.get("is_local", false):
				ops.append(["send_message", player.get("name"), "[scarlet]Local players cannot be kicked."])
			elif found.get("team") != player.get("team"):
				ops.append(["send_message", player.get("name"), "[scarlet]Only players on your team can be kicked."])
			elif not context.get("cooldown_ready", true):
				ops.append(["send_message", player.get("name"), "[scarlet]You must wait " + str(int(context.get("vote_cooldown", 300)) / 60) + " minutes between votekicks."])
			else:
				currently_kicking = {"target": found.get("name")}
				ops.append(["vote_session_vote", found.get("name"), player.get("name"), 1])
				ops.append(["broadcast", "[lightgray]Reason:[orange] " + str(args[1]) + "[lightgray]."])
				ops.append(["cooldown_reset", player.get("uuid")])
	elif command == "vote":
		if currently_kicking == null:
			ops.append(["send_message", player.get("name"), "[scarlet]Nobody is being voted on."])
		elif player.get("admin", false) and str(args[0]).to_lower() == "c":
			ops.append(["broadcast", "[lightgray]Vote canceled by admin[orange] " + str(player.get("name")) + "[lightgray]."])
			ops.append(["task_cancel"])
			currently_kicking = null
		elif player.get("is_local", false):
			ops.append(["send_message", player.get("name"), "[scarlet]Local players can't vote. Kick the player yourself instead."])
		else:
			var lowered := str(args[0]).to_lower()
			var sign := 0
			if lowered == "y" or lowered == "yes":
				sign = 1
			elif lowered == "n" or lowered == "no":
				sign = -1
			var voted: Dictionary = currently_kicking.get("voted", {})
			if int(voted.get(player.get("uuid"), 2)) == sign or int(voted.get(player.get("last_ip"), 2)) == sign:
				ops.append(["send_message", player.get("name"), "[scarlet]You've already voted " + lowered + ". Sit down."])
			elif currently_kicking.get("target") == player.get("name"):
				ops.append(["send_message", player.get("name"), "[scarlet]You can't vote on your own trial."])
			elif currently_kicking.get("target_team") != player.get("team"):
				ops.append(["send_message", player.get("name"), "[scarlet]You can't vote for other teams."])
			elif sign == 0:
				ops.append(["send_message", player.get("name"), "[scarlet]Vote either 'y' (yes) or 'n' (no)."])
			else:
				ops.append(["vote_session_vote", currently_kicking.get("target"), player.get("name"), sign])
	elif command == "sync":
		if player.get("is_local", false):
			ops.append(["send_message", player.get("name"), "[scarlet]Re-synchronizing as the host is pointless."])
		elif int(context.get("now_millis", 0)) - last_sync_time < 1000 * 5:
			ops.append(["send_message", player.get("name"), "[scarlet]You may only /sync every 5 seconds."])
		else:
			last_sync_time = int(context.get("now_millis", 0))
			ops.append(["world_data_begin", player.get("name")])
			ops.append(["send_world_data", player.get("name")])
	return {"ops": ops, "registrations": registrations, "handled": handled, "currently_kicking": currently_kicking, "last_sync_time": last_sync_time}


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

# NetServer.sendAssetRequirements(Player) (N2770,
# NetServer.java:527-534): assets fetched first,
# then the mainExecutor.submit descriptor wrapping
# writeRequiredAssets and sendStreamAsync with an
# AssetRequirementStream, in lambda order. The
# NetworkIO Tier-C body belongs to the Windows
# line -- descriptor-result only, never ported.
# Assets/player identity.
static func source_net_server_send_asset_requirements_state(player: Variant, assets: Array) -> Dictionary:
	return {"ops": [["submit", [["write_required_assets", assets], ["send_stream_async", "asset_requirement_stream"]]]], "assets": assets, "player": player}

# NetServer.sendWorldData(Player) (N2770,
# NetServer.java:536-542): writeWorld descriptor,
# sendStream WorldStream, then debug with the
# verbatim format and formatted size/name/address/
# uuid args. NetworkIO Tier-C is descriptor-only.
# Player identity.
static func source_net_server_send_world_data_state(player: Variant, formatted_size: String, player_name: String, address: String, uuid: String) -> Dictionary:
	return {"ops": [["write_world", player], ["send_stream", "world_stream"], ["debug", "Packed @ of world data to @ (@ / @)", formatted_size, player_name, address, uuid]], "player": player}

# NetServer.invalid(float) (NetServer.java:667-668):
#    private static boolean invalid(float f){
#        return Float.isInfinite(f) || Float.isNaN(f);
#     }
# Private static in Java, ported as a GD helper (the
# validClientPlanConfig precedent): true for +/-infinity
# and NaN.
static func source_net_server_invalid_state(f: float) -> Dictionary:
	return {"invalid": is_inf(f) or is_nan(f)}

# NetServer.isWaitingForPlayers() (N2679,
# NetServer.java:983-994):
#     public boolean isWaitingForPlayers(){
#         if(state.rules.pvp && !state.gameOver){
#             int used = 0;
#             for(TeamData t : state.teams.getActive()){
#                 if(Groups.player.count(p -> p.team() == t.team) > 0){
#                     used++;
#                 }
#             }
#             return used < 2;
#         }
#         return false;
#     }
# Frame: the pvp and gameOver bools plus the player
# count per active team precomputed; GD counts the
# teams with at least one player itself. Between
# invalid (667) and fixName (1145) in Java order.
static func source_net_server_is_waiting_for_players_state(pvp: bool, game_over: bool, active_team_player_counts: Array) -> Dictionary:
	if pvp and not game_over:
		var used := 0
		for count in active_team_player_counts:
			if count > 0:
				used += 1
		return {"is_waiting_for_players": used < 2}
	return {"is_waiting_for_players": false}

# arc Color.valueOf(String) alpha, modelled for checkColor
# (Color.java:114-132): a leading '#' shifts the offset by 1;
# fewer than 6 hex digits after the offset throws
# StringIndexOutOfBounds in Java (null here, and checkColor
# returns the input unchanged); the alpha byte is read only
# for an exactly-8-digit hex, else 255. Non-hex digits do
# NOT throw in Java (Character.digit returns -1) and are
# folded in the same way here, so a garbage alpha can be
# negative and still strip.
static func _net_server_hex_digit_value(ch: String) -> int:
	if ch >= "0" and ch <= "9":
		return ch.unicode_at(0) - 48
	if ch >= "a" and ch <= "f":
		return ch.unicode_at(0) - 87
	if ch >= "A" and ch <= "F":
		return ch.unicode_at(0) - 55
	return -1


static func _net_server_color_value_of_alpha(color: String) -> Variant:
	var offset := 1 if color.begins_with("#") else 0
	if color.length() - offset < 6:
		return null
	if color.length() - offset != 8:
		return 1.0
	var d1 := _net_server_hex_digit_value(color.substr(offset + 6, 1))
	var d2 := _net_server_hex_digit_value(color.substr(offset + 7, 1))
	return (d1 * 16 + d2) / 255.0

# NetServer.fixName(String) (NetServer.java:1145-1166):
#     public String fixName(String name){
#         name = name.trim().replace("\n", "").replace("\t", "");
#         if(name.equals("[") || name.equals("]")){
#             return "";
#         }
#         for(int i = 0; i < name.length(); i++){
#             if(name.charAt(i) == '[' && i != name.length() - 1 && name.charAt(i + 1) != '[' && (i == 0 || name.charAt(i - 1) != '[')){
#                 String prev = name.substring(0, i);
#                 String next = name.substring(i);
#                 String result = checkColor(next);
#                 name = prev + result;
#             }
#         }
#         StringBuilder result = new StringBuilder();
#         int curChar = 0;
#         while(curChar < name.length() && result.toString().getBytes(Strings.utf8).length < maxNameLength){
#             result.append(name.charAt(curChar++));
#         }
#         return result.toString();
#     }
# The frame supplies the arc Colors name -> alpha map
# (colors) and the Vars.maxNameLength limit (40,
# Vars.java:113) already read. The bracket loop calls
# the sibling checkColor of this slice. The truncation
# limit counts UTF-8 BYTES of the result so far, checked
# before each appended char; Java trim() removes chars
# <= U+0020 while GD strip_edges() removes whitespace
# (they agree on ASCII names). Java String.length()
# counts UTF-16 units, GD counts Unicode chars (they
# agree on BMP text).
static func source_net_server_fix_name_state(name: String, colors: Dictionary, max_name_length: int) -> Dictionary:
	name = name.strip_edges().replace("\n", "").replace("\t", "")
	if name == "[" or name == "]":
		return {"result": ""}
	var i := 0
	while i < name.length():
		if name.substr(i, 1) == "[" and i != name.length() - 1 and name.substr(i + 1, 1) != "[" and (i == 0 or name.substr(i - 1, 1) != "["):
			var prev: String = name.substr(0, i)
			var next: String = name.substr(i)
			var checked: Dictionary = source_net_server_check_color_state(next, colors)
			name = prev + String(checked.get("result", ""))
		i += 1
	var result := ""
	var cur_char := 0
	while cur_char < name.length() and result.to_utf8_buffer().size() < max_name_length:
		result += name.substr(cur_char, 1)
		cur_char += 1
	return {"result": result}

# NetServer.checkColor(String) (NetServer.java:1169-1192):
#     public String checkColor(String str){
#         for(int i = 1; i < str.length(); i++){
#             if(str.charAt(i) == ']'){
#                 String color = str.substring(1, i);
#                 if(Colors.get(color.toUpperCase()) != null || Colors.get(color.toLowerCase()) != null){
#                     Color result = (Colors.get(color.toLowerCase()) == null ? Colors.get(color.toUpperCase()) : Colors.get(color.toLowerCase()));
#                     if(result.a < 1f){
#                         return str.substring(i + 1);
#                     }
#                 }else{
#                     try{
#                         Color result = Color.valueOf(color);
#                         if(result.a < 1f){
#                             return str.substring(i + 1);
#                         }
#                     }catch(Exception e){
#                         return str;
#                     }
#                 }
#             }
#         }
#         return str;
#     }
# The frame supplies the arc Colors name -> alpha map
# (colors) already read; only the looked-up color's alpha
# is ever read, so the map carries alpha floats. A named
# color is looked up lowercase first, then uppercase; a
# found color strips the tag only when its alpha is below
# 1, otherwise the scan continues. An unknown name falls
# back to Color.valueOf hex parsing: a too-short hex
# throws in Java and returns the input unchanged, a
# parsed hex strips only when its alpha is below 1.
static func source_net_server_check_color_state(str: String, colors: Dictionary) -> Dictionary:
	var i := 1
	while i < str.length():
		if str.substr(i, 1) == "]":
			var color: String = str.substr(1, i - 1)
			var lower_alpha: Variant = colors.get(color.to_lower(), null)
			var upper_alpha: Variant = colors.get(color.to_upper(), null)
			if lower_alpha != null or upper_alpha != null:
				var alpha: float = lower_alpha if lower_alpha != null else upper_alpha
				if alpha < 1.0:
					return {"result": str.substr(i + 1)}
			else:
				var parsed_alpha: Variant = _net_server_color_value_of_alpha(color)
				if parsed_alpha == null:
					return {"result": str}
				if parsed_alpha < 1.0:
					return {"result": str.substr(i + 1)}
		i += 1
	return {"result": str}

# Net connection / BeControl / ServerGroup
# reads (N2630, batch C8-30 SLOT-A12 -- Tier
# A), appended after the NetClient + NetServer
# section above and before the Net section.
# Each class keeps its own functions in Java
# order; the frame supplies every live value
# already resolved.

# NetConnection.isConnected() (NetConnection.java:95-96):
#     public boolean isConnected(){
#         return true;
#     }
# A trivial default of the abstract base class:
# a base connection is always connected. The
# ArcConnection override (below) delegates to
# the live arc connection instead -- a different
# method, registered separately.
static func source_net_connection_is_connected_state() -> Dictionary:
	return {"is_connected": true}

# ArcNetProvider.ArcConnection.isConnected() (ArcNetProvider.java:365-366):
#     public boolean isConnected(){
#         return connection.isConnected();
#     }
# An override of the NetConnection base method:
# the frame supplies the arc connection's
# already-read connected flag.
static func source_arc_connection_is_connected_state(connected: bool) -> Dictionary:
	return {"is_connected": connected}

# BeControl.active() (BeControl.java:33-34):
#     public boolean active(){
#         return Version.type.equals("bleeding-edge") && !steam;
#     }
# True only for a bleeding-edge build that is
# not on Steam. The frame supplies the version
# type string and the steam flag already read.
static func source_be_control_active_state(version_type: String, steam: bool) -> Dictionary:
	return {"active": version_type == "bleeding-edge" and not steam}

# BeControl.init() (BeControl.java:41-62, N2909):
# descriptor frame. The timer is scheduled only
# when the active() callee result is true, with
# delay and interval both the 60 second constant;
# the fire-time inputs are read when the callback
# fires, not at schedule time, and its done
# callback ignores the result. The becopy branch
# is independent of active(): every parent file
# except self is deleted in findAll order (the
# delete boolean is ignored), then self is copied
# to the dest (into dest/name when dest is a
# directory). Any throw in setup, delete or copy
# is swallowed with a stack trace print; a delete
# throw leaves earlier deletions in place and the
# copy never runs.
static func source_be_control_init_state(active: bool, client_loaded: bool, headless: bool, check_updates: bool, mobile: bool, has_becopy: bool, becopy_dest: Variant, dest_is_directory: bool, self_path: Variant, parent_files: Array, becopy_setup_stage: String, becopy_setup_error: Variant, delete_throw_index: int, delete_throw_error: Variant, delete_false_indexes: Array, copy_error: Variant) -> Dictionary:
	var ops: Array = []
	var timer_scheduled := active
	var fire_condition_met: Variant = null
	var fire_check_update_called := false
	var fire_done_callback: Variant = null
	if timer_scheduled:
		ops.append(["timer_schedule", 60, 60])
		fire_condition_met = (client_loaded or headless) and check_updates and not mobile
		fire_check_update_called = fire_condition_met
		if fire_check_update_called:
			fire_done_callback = "noop"
	var delete_attempted: Array = []
	var deleted_files: Array = []
	var copy_attempted := false
	var copy_target: Variant = null
	var copy_done := false
	var swallowed_error: Variant = null
	if has_becopy:
		if becopy_setup_error != null:
			swallowed_error = becopy_setup_error
			ops.append(["becopy_setup_throw", becopy_setup_stage, becopy_setup_error])
		else:
			var targets: Array = []
			for file in parent_files:
				if file != self_path:
					targets.append(file)
			var thrown := false
			for i in range(targets.size()):
				delete_attempted.append(targets[i])
				ops.append(["delete", targets[i]])
				if i == delete_throw_index:
					swallowed_error = delete_throw_error
					ops.append(["print_stack_trace", delete_throw_error])
					thrown = true
					break
				if not delete_false_indexes.has(i):
					deleted_files.append(targets[i])
			if not thrown:
				copy_attempted = true
				copy_target = becopy_dest
				if dest_is_directory:
					var self_name := str(self_path).get_slice("/", str(self_path).get_slice_count("/") - 1)
					copy_target = str(becopy_dest).trim_suffix("/") + "/" + self_name
				ops.append(["copy_to", self_path, copy_target])
				if copy_error != null:
					swallowed_error = copy_error
					ops.append(["print_stack_trace", copy_error])
				else:
					copy_done = true
	var remaining_files: Array = []
	for file in parent_files:
		if not deleted_files.has(file):
			remaining_files.append(file)
	return {"timer_scheduled": timer_scheduled, "timer_delay": 60 if timer_scheduled else null, "timer_interval": 60 if timer_scheduled else null, "fire_condition_met": fire_condition_met, "fire_check_update_called": fire_check_update_called, "fire_done_callback": fire_done_callback, "ops": ops, "delete_attempted": delete_attempted, "deleted_files": deleted_files, "remaining_files": remaining_files, "copy_attempted": copy_attempted, "copy_target": copy_target, "copy_done": copy_done, "swallowed_error": swallowed_error, "print_stack_trace": swallowed_error != null}

# Arc Strings.parseInt(String) leg used by
# checkUpdate: invalid, empty, sign-only or
# overflowing text yields Integer.MIN_VALUE
# instead of throwing. ASCII digits only here.
static func _be_control_parse_int_value(text: String) -> int:
	if text.is_empty():
		return -2147483648
	var i := 0
	var negative := false
	var first := text.unicode_at(0)
	if first == 45:
		negative = true
		i = 1
	elif first == 43:
		i = 1
	if i >= text.length():
		return -2147483648
	var limit := 2147483648 if negative else 2147483647
	var magnitude := 0
	while i < text.length():
		var c := text.unicode_at(i)
		if c < 48 or c > 57:
			return -2147483648
		magnitude = magnitude * 10 + (c - 48)
		if magnitude > limit:
			return -2147483648
		i += 1
	return -magnitude if negative else magnitude

# Arc Jval.getString(name, default) leg: an absent
# or JSON-null value yields the default, a string
# or number yields its string form, anything else
# throws UnsupportedOperationException.
static func _be_control_jval_string(value: Variant, default_value: String) -> Dictionary:
	if value == null:
		return {"ok": true, "value": default_value}
	if value is String:
		return {"ok": true, "value": value}
	if value is bool:
		return {"ok": false, "error": "UnsupportedOperationException"}
	if value is int:
		return {"ok": true, "value": str(value)}
	if value is float:
		var s := str(value)
		if not s.contains(".") and not s.contains("e") and not s.contains("E"):
			s += ".0"
		return {"ok": true, "value": s}
	return {"ok": false, "error": "UnsupportedOperationException"}

# BeControl.checkUpdate(Boolc) (BeControl.java:
# 65-88, N2909): descriptor frame. The http error
# leg calls done(false) directly -- no log, no
# app post. The submit leg reads the tag with a
# "0" default and parses it with the arc
# parseInt above, so a non-numeric tag becomes
# Integer.MIN_VALUE and takes the not-newer leg
# instead of throwing. Only a newer build looks
# up the first asset whose name starts with the
# headless/desktop prefix; a missing assets array
# or unmatched asset throws before done is ever
# called. The three update fields are assigned
# before the post, so a dialog throw inside the
# post keeps the new values and done(true) never
# runs. The not-newer leg posts done(false) and
# leaves stale update fields untouched.
static func source_be_control_check_update_state(outcome: String, http_error: Variant, result_text: String, parse_error: Variant, val_is_object: bool, tag_name: Variant, version_build: int, headless: bool, assets: Variant, update_available: bool, update_build: int, update_url: Variant, show_dialog_error: Variant, done_present: bool, done_throw_error: Variant) -> Dictionary:
	var result := {"ops": [["http_get", "https://api.github.com/repos/Anuken/MindustryBuilds/releases/latest"]], "done_called": false, "done_value": null, "done_via": null, "post_scheduled": false, "show_dialog_called": false, "error": null, "new_build": null, "tag_string": null, "asset_prefix": null, "matched_asset_name": null, "update_available": update_available, "update_build": update_build, "update_url": update_url, "http_error": null}
	if outcome == "error":
		result["http_error"] = http_error
		if not done_present:
			result["error"] = "NullPointerException"
			return result
		result["ops"].append(["done", false])
		result["done_called"] = true
		result["done_value"] = false
		result["done_via"] = "error_callback"
		if done_throw_error != null:
			result["error"] = done_throw_error
		return result
	result["ops"].append(["jval_read", result_text])
	if parse_error != null:
		result["error"] = parse_error
		return result
	if not val_is_object:
		result["error"] = "UnsupportedOperationException"
		return result
	var tag_result := _be_control_jval_string(tag_name, "0")
	if not tag_result["ok"]:
		result["error"] = tag_result["error"]
		return result
	result["tag_string"] = tag_result["value"]
	var new_build := _be_control_parse_int_value(tag_result["value"])
	result["new_build"] = new_build
	if new_build > version_build:
		var prefix := "Mindustry-BE-Server" if headless else "Mindustry-BE-Desktop"
		result["asset_prefix"] = prefix
		if assets == null:
			result["error"] = "NullPointerException"
			return result
		if not assets is Array:
			result["error"] = "UnsupportedOperationException"
			return result
		var matched: Variant = null
		var matched_name: Variant = null
		for asset in assets:
			if not asset is Dictionary:
				result["error"] = "UnsupportedOperationException"
				return result
			var name_result := _be_control_jval_string(asset.get("name"), "")
			if not name_result["ok"]:
				result["error"] = name_result["error"]
				return result
			if name_result["value"].begins_with(prefix):
				matched = asset
				matched_name = name_result["value"]
				break
		if matched == null:
			result["error"] = "NullPointerException"
			return result
		result["matched_asset_name"] = matched_name
		var url_result := _be_control_jval_string(matched.get("browser_download_url"), "")
		if not url_result["ok"]:
			result["error"] = url_result["error"]
			return result
		result["update_available"] = true
		result["update_build"] = new_build
		result["update_url"] = url_result["value"]
		result["ops"].append(["core_app_post"])
		result["post_scheduled"] = true
		result["ops"].append(["show_update_dialog"])
		result["show_dialog_called"] = true
		if show_dialog_error != null:
			result["error"] = show_dialog_error
			return result
		if not done_present:
			result["error"] = "NullPointerException"
			return result
		result["ops"].append(["done", true])
		result["done_called"] = true
		result["done_value"] = true
		result["done_via"] = "post"
		if done_throw_error != null:
			result["error"] = done_throw_error
		return result
	result["ops"].append(["core_app_post"])
	result["post_scheduled"] = true
	if not done_present:
		result["error"] = "NullPointerException"
		return result
	result["ops"].append(["done", false])
	result["done_called"] = true
	result["done_value"] = false
	result["done_via"] = "post"
	if done_throw_error != null:
		result["error"] = done_throw_error
	return result

# BeControl.isUpdateAvailable() (BeControl.java:91-92):
#     public boolean isUpdateAvailable(){
#         return updateAvailable;
#     }
# A plain field read; the update check itself
# is live and not ported.
static func source_be_control_is_update_available_state(update_available: bool) -> Dictionary:
	return {"is_update_available": update_available}

# Float32 rounding leg for the BeControl update
# dialog bar math and download progress: Java
# float arithmetic rounds every step to 32 bits.
static func _be_control_f32(value: float) -> float:
	return PackedFloat32Array([value])[0]

# Java integer division truncates toward zero,
# unlike a floor division on negative operands.
static func _be_control_int_div(a: int, b: int) -> int:
	var q := absi(a) / absi(b)
	return -q if (a < 0) != (b < 0) else q

# Arc Strings.fixed(value, 2) leg: truncates
# toward zero after a tiny epsilon instead of
# rounding half up, and a negative tiny value
# keeps its sign in front of a zero result.
static func _be_control_fixed_2(value: float) -> String:
	var negative := value < 0.0
	var scaled := int(_be_control_f32(absf(value) * 100.0 + 0.0001))
	var dec := str(scaled)
	var decimal_position := dec.length() - 2
	var result := "-" if negative else ""
	if decimal_position > 0:
		result += dec.substr(0, decimal_position) + "." + dec.substr(decimal_position)
	else:
		result += "0."
		var pos := decimal_position
		while pos < 0:
			result += "0"
			pos += 1
		result += dec
	return result

# Fi sibling leg: the named file next to the
# source path, in the same parent directory.
static func _be_control_sibling_path(source_path: Variant, name: String) -> Variant:
	if source_path == null:
		return null
	var path := str(source_path)
	var slash := path.rfind("/")
	if slash < 0:
		return name
	return path.substr(0, slash + 1) + name

# BeControl.showUpdateDialog() (BeControl.java:
# 96-173, N2910): presentation-descriptor
# frame. No update returns at once with the
# check flag untouched. Non-headless clears
# the check flag before the bundle format and
# confirm call, so either throw propagates
# with the flag already false; ignore only
# clears it again. The ok callback builds the
# client jar path and restart dest, creates
# the dialog, submits the download, and only
# then adds the bar and cancel button, clears
# fill-parent and shows -- a setup throw is
# caught as Exception and shown, with the
# download already submitted when the throw
# lands after its call. The bar text uses
# truncating integer MB math on unclamped
# progress. Done execs the restart command
# (Mac inserts its flag second) and exits 0;
# an IOException is shown with no exit, while
# any other exec throw routes through the
# download error callback, hiding the dialog
# first. Headless logs, optionally downloads
# to the server sibling jar, and clears the
# check flag synchronously after submission
# or a swallowed setup throw; its done post
# saves, kicks, sleeps, copies over the
# source, deletes the download and exits 2,
# in that order, with Saving and Autosaved
# logs around the save.
static func source_be_control_show_update_dialog_state(update_available: bool, check_updates: bool, headless: bool, update_build: int, update_url: Variant, bundle_be_update_text: String, bundle_be_updating_text: String, bundle_format_error: Variant, confirm_throw_error: Variant, confirm_outcome: String, bebuild_directory: String, becopy_present: bool, becopy_path: Variant, code_source_path: Variant, ok_setup_error_stage: String, ok_setup_error: Variant, download_outcome: String, download_error: Variant, download_length_value: Variant, progress_value: float, cancel_clicked: bool, is_mac: bool, java_path: String, version_build: int, exec_error: Variant, exec_error_is_io: bool, auto_update: bool, source_path: Variant, save_directory: String, save_extension: String, headless_setup_error: Variant, headless_done_error_stage: String, headless_done_error: Variant) -> Dictionary:
	var result := {"ops": [], "early_return": false, "check_updates": check_updates, "confirm_shown": false, "confirm_text": null, "confirm_title": null, "confirm_ok_text": null, "confirm_ignore_text": null, "file_path": null, "file_dest": null, "dialog_created": false, "download_submitted": false, "download_url": null, "download_dest": null, "bar_text": null, "bar_color": null, "bar_width": null, "bar_height": null, "bar_progress": null, "cancel_button_text": null, "cancel_button_size": null, "dialog_fill_parent": null, "dialog_shown": false, "dialog_hidden": false, "cancel_flag": false, "length_value": int(download_length_value) if download_length_value != null else 0, "progress_value": progress_value, "exec_args": null, "exit_code": null, "show_exception_error": null, "print_stack_trace_error": null, "headless_dest": null, "size_log_text": null, "save_path": null, "error": null}
	if not update_available:
		result["early_return"] = true
		return result
	if not headless:
		result["check_updates"] = false
		result["ops"].append(["check_updates_false"])
		result["ops"].append(["bundle_format", "be.update", ""])
		if bundle_format_error != null:
			result["error"] = bundle_format_error
			return result
		var confirm_text := bundle_be_update_text + " " + str(update_build)
		result["confirm_text"] = confirm_text
		result["confirm_title"] = "@be.update.confirm"
		result["confirm_ok_text"] = "@ok"
		result["confirm_ignore_text"] = "@be.ignore"
		result["ops"].append(["show_custom_confirm", confirm_text, "@be.update.confirm", "@ok", "@be.ignore"])
		if confirm_throw_error != null:
			result["error"] = confirm_throw_error
			return result
		result["confirm_shown"] = true
		if confirm_outcome == "ignore":
			result["ops"].append(["ignore_callback"])
			result["check_updates"] = false
			return result
		if confirm_outcome != "ok":
			return result
		result["ops"].append(["ok_callback"])
		var file_path := bebuild_directory.trim_suffix("/") + "/client-be-" + str(update_build) + ".jar"
		result["file_path"] = file_path
		if ok_setup_error_stage == "file_dest" and ok_setup_error != null:
			result["ops"].append(["show_exception", ok_setup_error])
			result["show_exception_error"] = ok_setup_error
			return result
		var file_dest: Variant = becopy_path if becopy_present else code_source_path
		result["file_dest"] = file_dest
		if ok_setup_error_stage == "dialog_create" and ok_setup_error != null:
			result["ops"].append(["show_exception", ok_setup_error])
			result["show_exception_error"] = ok_setup_error
			return result
		result["dialog_created"] = true
		result["ops"].append(["dialog_create", "@be.updating"])
		if ok_setup_error_stage == "download_call" and ok_setup_error != null:
			result["ops"].append(["show_exception", ok_setup_error])
			result["show_exception_error"] = ok_setup_error
			return result
		result["download_submitted"] = true
		result["download_url"] = update_url
		result["download_dest"] = file_path
		result["ops"].append(["download_submit", update_url, file_path])
		if ok_setup_error_stage == "after_download" and ok_setup_error != null:
			result["ops"].append(["show_exception", ok_setup_error])
			result["show_exception_error"] = ok_setup_error
			return result
		var length_value := int(result["length_value"])
		var bar_text := bundle_be_updating_text
		if length_value != 0:
			var scaled := int(clampf(_be_control_f32(_be_control_f32(progress_value) * float(length_value)), -2147483648.0, 2147483647.0))
			bar_text = str(_be_control_int_div(_be_control_int_div(scaled, 1024), 1024)) + "/" + str(_be_control_int_div(_be_control_int_div(length_value, 1024), 1024)) + " MB"
		result["bar_text"] = bar_text
		result["bar_color"] = "Pal.accent"
		result["bar_width"] = 400.0
		result["bar_height"] = 70.0
		result["bar_progress"] = progress_value
		result["ops"].append(["bar_add", bar_text, "Pal.accent", progress_value, 400.0, 70.0])
		result["cancel_button_text"] = "@cancel"
		result["cancel_button_size"] = [210.0, 64.0]
		result["ops"].append(["cancel_button_add", "@cancel", 210.0, 64.0])
		result["dialog_fill_parent"] = false
		result["ops"].append(["set_fill_parent", false])
		result["dialog_shown"] = true
		result["ops"].append(["dialog_show"])
		if cancel_clicked:
			result["cancel_flag"] = true
			result["dialog_hidden"] = true
			result["ops"].append(["cancel_click"])
			result["ops"].append(["dialog_hide"])
		if download_outcome == "error":
			result["ops"].append(["download_error_callback", download_error])
			result["dialog_hidden"] = true
			result["ops"].append(["dialog_hide"])
			result["ops"].append(["show_exception", download_error])
			result["show_exception_error"] = download_error
		elif download_outcome == "done":
			result["ops"].append(["download_done_callback"])
			var exec_args: Array = [java_path]
			if is_mac:
				exec_args.append("-XstartOnFirstThread")
			exec_args.append("-DlastBuild=" + str(version_build))
			exec_args.append("-Dberestart")
			exec_args.append("-Dbecopy=" + str(file_dest))
			exec_args.append("-jar")
			exec_args.append(file_path)
			result["exec_args"] = exec_args
			result["ops"].append(["exec", exec_args])
			if exec_error == null:
				result["exit_code"] = 0
				result["ops"].append(["system_exit", 0])
			elif exec_error_is_io:
				result["ops"].append(["show_exception", exec_error])
				result["show_exception_error"] = exec_error
			else:
				result["ops"].append(["download_error_callback", exec_error])
				result["dialog_hidden"] = true
				result["ops"].append(["dialog_hide"])
				result["ops"].append(["show_exception", exec_error])
				result["show_exception_error"] = exec_error
		return result
	result["ops"].append(["log_info", "&lcA new update is available: &lyBleeding Edge build @", update_build])
	if auto_update:
		result["ops"].append(["log_info", "&lcAuto-downloading next version..."])
		var dest: Variant = _be_control_sibling_path(source_path, "server-be-" + str(update_build) + ".jar")
		result["headless_dest"] = dest
		if headless_setup_error != null:
			result["ops"].append(["print_stack_trace", headless_setup_error])
			result["print_stack_trace_error"] = headless_setup_error
		else:
			result["download_submitted"] = true
			result["download_url"] = update_url
			result["download_dest"] = dest
			result["ops"].append(["download_submit", update_url, dest])
		result["check_updates"] = false
		result["ops"].append(["check_updates_false"])
		if headless_setup_error != null:
			return result
		if download_length_value != null:
			var size_text := _be_control_fixed_2(_be_control_f32(_be_control_f32(float(int(download_length_value)) / 1024.0) / 1024.0))
			result["size_log_text"] = size_text
			result["ops"].append(["core_app_post_log_size", size_text])
		if download_outcome == "error":
			result["ops"].append(["print_stack_trace", download_error])
			result["print_stack_trace_error"] = download_error
		elif download_outcome == "done":
			result["ops"].append(["core_app_post_done"])
			result["ops"].append(["log_info", "&lcSaving..."])
			var save_path := save_directory.trim_suffix("/") + "/autosavebe." + save_extension
			result["save_path"] = save_path
			result["ops"].append(["save", save_path])
			if headless_done_error_stage == "save":
				result["error"] = headless_done_error
				return result
			result["ops"].append(["log_info", "&lcAutosaved."])
			result["ops"].append(["kick_all", "serverRestarting"])
			if headless_done_error_stage == "kick":
				result["error"] = headless_done_error
				return result
			result["ops"].append(["sleep", 500])
			result["ops"].append(["log_info", "&lcVersion downloaded, exiting. Note that if you are not using a auto-restart script, the server will not restart automatically."])
			result["ops"].append(["copy_to", dest, source_path])
			if headless_done_error_stage == "copy":
				result["error"] = headless_done_error
				return result
			result["ops"].append(["delete", dest])
			result["exit_code"] = 2
			result["ops"].append(["system_exit", 2])
		return result
	result["check_updates"] = false
	result["ops"].append(["check_updates_false"])
	return result

# Download error-callback leg: the caught
# throwable is delivered to the error
# callback, whose own throw (or a null
# callback) propagates out of the runnable.
static func _be_control_download_fail(result: Dictionary, thrown: Variant, error_present: bool, error_callback_throw_error: Variant) -> Dictionary:
	result["error"] = thrown
	if not error_present:
		result["error_callback_error"] = "NullPointerException"
		return result
	result["error_called"] = true
	result["ops"].append(["error_callback", thrown])
	if error_callback_throw_error != null:
		result["error_callback_error"] = error_callback_throw_error
	return result

# BeControl.download(...) (BeControl.java:
# 175-199, N2910): descriptor frame. The body
# submits to the main executor, opens the
# connection stream then the dest writer, and
# reports the int content length (widened to
# long, so -1 unknown and no overflow) before
# the loop. Each iteration reads first and
# only then checks canceled, so a chunk read
# as cancel lands is dropped unwritten and
# uncounted, while EOF short-circuits its
# cancel check. Counter increments before
# the float32 progress report, which runs
# before the write; size 0 gives Inf or NaN
# progress and size -1 gives negatives. There
# is no finally: any throw before the closes
# leaves both streams open, an out-close
# throw skips the in-close, and only a false
# final cancel check (evaluated again after
# the closes) runs done. Every throwable,
# including a done throw, routes to the
# error callback.
static func source_be_control_download_state(furl: Variant, dest_path: String, open_error_stage: String, open_error: Variant, content_length: int, length_present: bool, length_throw_error: Variant, read_results: Array, read_error_index: int, read_error: Variant, canceled_present: bool, canceled_values: Array, canceled_throw_check_index: int, canceled_throw_error: Variant, progressor_present: bool, progressor_throw_index: int, progressor_throw_error: Variant, write_throw_index: int, write_throw_error: Variant, out_close_error: Variant, in_close_error: Variant, done_present: bool, done_throw_error: Variant, error_present: bool, error_callback_throw_error: Variant) -> Dictionary:
	var result := {"ops": [["main_executor_submit"]], "submitted": true, "size": null, "length_value": null, "counter": 0, "progress_values": [], "written_chunks": [], "total_written": 0, "reads_consumed": 0, "canceled_checks": 0, "out_closed": false, "in_closed": false, "done_called": false, "error_called": false, "error": null, "error_callback_error": null, "blocked": false}
	result["ops"].append(["new_url", furl])
	if open_error_stage == "url" and open_error != null:
		return _be_control_download_fail(result, open_error, error_present, error_callback_throw_error)
	result["ops"].append(["open_connection"])
	if open_error_stage == "open_connection" and open_error != null:
		return _be_control_download_fail(result, open_error, error_present, error_callback_throw_error)
	result["ops"].append(["cast_http_url_connection"])
	if open_error_stage == "cast" and open_error != null:
		return _be_control_download_fail(result, open_error, error_present, error_callback_throw_error)
	result["ops"].append(["get_input_stream"])
	if open_error_stage == "input_stream" and open_error != null:
		return _be_control_download_fail(result, open_error, error_present, error_callback_throw_error)
	result["ops"].append(["dest_write", dest_path, false, 4096])
	if open_error_stage == "dest_write" and open_error != null:
		return _be_control_download_fail(result, open_error, error_present, error_callback_throw_error)
	var size := content_length
	result["size"] = size
	result["ops"].append(["get_content_length", size])
	result["length_value"] = size
	if not length_present:
		return _be_control_download_fail(result, "NullPointerException", error_present, error_callback_throw_error)
	result["ops"].append(["length_callback", size])
	if length_throw_error != null:
		return _be_control_download_fail(result, length_throw_error, error_present, error_callback_throw_error)
	var counter := 0
	var iteration := 0
	while true:
		if iteration == read_error_index and read_error != null:
			result["ops"].append(["read_error", iteration, read_error])
			result["counter"] = counter
			return _be_control_download_fail(result, read_error, error_present, error_callback_throw_error)
		if iteration >= read_results.size():
			result["counter"] = counter
			result["blocked"] = true
			return result
		var x := int(read_results[iteration])
		result["reads_consumed"] = int(result["reads_consumed"]) + 1
		result["ops"].append(["read", x])
		if x < 0:
			break
		var check_index := int(result["canceled_checks"])
		result["canceled_checks"] = check_index + 1
		if not canceled_present:
			result["counter"] = counter
			return _be_control_download_fail(result, "NullPointerException", error_present, error_callback_throw_error)
		if check_index == canceled_throw_check_index and canceled_throw_error != null:
			result["counter"] = counter
			return _be_control_download_fail(result, canceled_throw_error, error_present, error_callback_throw_error)
		var canceled := bool(canceled_values[check_index]) if check_index < canceled_values.size() else false
		result["ops"].append(["canceled_check", canceled])
		if canceled:
			break
		counter += x
		result["counter"] = counter
		var progress := _be_control_f32(_be_control_f32(float(counter)) / _be_control_f32(float(size)))
		if not progressor_present:
			return _be_control_download_fail(result, "NullPointerException", error_present, error_callback_throw_error)
		result["progress_values"].append(progress)
		result["ops"].append(["progressor", progress])
		if iteration == progressor_throw_index and progressor_throw_error != null:
			return _be_control_download_fail(result, progressor_throw_error, error_present, error_callback_throw_error)
		result["ops"].append(["write", x])
		if iteration == write_throw_index and write_throw_error != null:
			return _be_control_download_fail(result, write_throw_error, error_present, error_callback_throw_error)
		result["written_chunks"].append(x)
		result["total_written"] = int(result["total_written"]) + x
		iteration += 1
	result["counter"] = counter
	result["ops"].append(["out_close"])
	if out_close_error != null:
		return _be_control_download_fail(result, out_close_error, error_present, error_callback_throw_error)
	result["out_closed"] = true
	result["ops"].append(["in_close"])
	if in_close_error != null:
		return _be_control_download_fail(result, in_close_error, error_present, error_callback_throw_error)
	result["in_closed"] = true
	var final_check_index := int(result["canceled_checks"])
	result["canceled_checks"] = final_check_index + 1
	if not canceled_present:
		return _be_control_download_fail(result, "NullPointerException", error_present, error_callback_throw_error)
	if final_check_index == canceled_throw_check_index and canceled_throw_error != null:
		return _be_control_download_fail(result, canceled_throw_error, error_present, error_callback_throw_error)
	var final_canceled := bool(canceled_values[final_check_index]) if final_check_index < canceled_values.size() else false
	result["ops"].append(["canceled_check", final_canceled])
	if not final_canceled:
		if not done_present:
			return _be_control_download_fail(result, "NullPointerException", error_present, error_callback_throw_error)
		result["done_called"] = true
		result["ops"].append(["done"])
		if done_throw_error != null:
			return _be_control_download_fail(result, done_throw_error, error_present, error_callback_throw_error)
	return result

# ServerGroup.hidden() (ServerGroup.java:23-24):
#     public boolean hidden(){
#         return Core.settings.getBool(key() + "-hidden", false);
#     }
# Settings frame: the frame supplies whether a
# "<key>-hidden" value is stored and its value;
# GD only applies the getBool default (false).
# key() is A12.10 in the same slice.
static func source_server_group_hidden_state(stored_present: bool, stored_value: bool) -> Dictionary:
	return {"hidden": stored_value if stored_present else false}

# ServerGroup.favorite() (ServerGroup.java:27-28):
#     public boolean favorite(){
#         return Core.settings.getBool(key() + "-favorite", false);
#     }
# As hidden(), with the "-favorite" suffix.
static func source_server_group_favorite_state(stored_present: bool, stored_value: bool) -> Dictionary:
	return {"favorite": stored_value if stored_present else false}

# ServerGroup.setHidden(boolean) (ServerGroup.java:31-33, N2736):
# Frame: name/first_address/addresses_size feed the
# ported key() sibling below; the settings write is
# one put descriptor. After favorite (27), before
# setFavorite (35) in Java order.
static func source_server_group_set_hidden_state(name: String, first_address: String, addresses_size: int, hidden: bool) -> Dictionary:
	var key: String = source_server_group_key_state(name, first_address, addresses_size).get("key")
	return {"settings_ops": [{"op": "put", "key": key + "-hidden", "value": hidden}]}

# ServerGroup.setFavorite(boolean) (ServerGroup.java:35-37, N2736):
# As setHidden, with the favorite suffix. After
# setHidden (31), before key (39) in Java order.
static func source_server_group_set_favorite_state(name: String, first_address: String, addresses_size: int, favorite: bool) -> Dictionary:
	var key: String = source_server_group_key_state(name, first_address, addresses_size).get("key")
	return {"settings_ops": [{"op": "put", "key": key + "-favorite", "value": favorite}]}

# ServerGroup.key() (ServerGroup.java:39-41):
#     String key(){
#         return "server-" + (name.isEmpty() ? addresses.length == 0 ? "" : addresses[0] : name);
#     }
# Package-private in Java. The nested ternary is
# applied lazily, layer by layer: a non-empty
# name wins; otherwise the first address, or
# "" when there is none.
static func source_server_group_key_state(name: String, first_address: String, addresses_size: int) -> Dictionary:
	var suffix: String = name
	if name == "":
		if addresses_size == 0:
			suffix = ""
		else:
			suffix = first_address
	return {"key": "server-" + suffix}


# Net class packet registry delegates and
# field reads (N2614, batch C8-27 SLOT-A4 --
# Tier A), appended after the NetClient +
# NetServer section above. The four methods
# of Net.java follow Java order:
# getPacketClassId (68), newPacket (78),
# active (390), server (397). Net is a live
# object, but these methods only read the
# packet registry maps and the active/server
# fields -- the frame supplies the map
# contents and the field values already read.

# Net.registerPacket(Prov<T>) (N2698,
# Net.java:59-66):
#     public static <T extends Packet> int registerPacket(Prov<T> cons){
#         int id = packetProvs.size;
#         packetProvs.add(cons);
#         var t = cons.get();
#         packetClasses.add(t.getClass());
#         packetToId.put(t.getClass(), id);
#         return id;
#     }
# Frame: the three registry collections are
# mutated in place like the Java statics;
# cons_token is registered, never invoked,
# and packet_class is the precomputed
# cons.get().getClass() name. A duplicate
# class still appends and overwrites
# packet_to_id, exactly like Java. Before
# getPacketClassId (68) in Java order.
static func source_net_register_packet_state(packet_provs: Array, packet_classes: Array, packet_to_id: Dictionary, cons_token: Variant, packet_class: String) -> Dictionary:
	var id: int = packet_provs.size()
	packet_provs.append(cons_token)
	packet_classes.append(packet_class)
	packet_to_id[packet_class] = id
	return {"id": id, "packet_provs": packet_provs, "packet_classes": packet_classes, "packet_to_id": packet_to_id}


# Net.getPacketClassId(Class) (Net.java:68-69):
#     public static byte getPacketClassId(Class<?> c){
#         return (byte)packetToId.get(c, -1);
#     }
# packetToId maps a packet class to the id it
# was registered with; an unregistered class
# defaults to -1. The frame supplies the class
# name and the map value (or -1) already
# looked up; GD applies the Java byte cast,
# which wraps values outside -128..127.
static func source_net_get_packet_class_id_state(packet_class: String, id: int) -> Dictionary:
	var byte_id: int = id & 0xff
	if byte_id >= 128:
		byte_id -= 256
	return {"packet_class_id": byte_id}

# Net.getPacketId(Packet) (N2651, Net.java:72-76):
#     public static byte getPacketId(Packet packet){
#         int id = packetToId.get(packet.getClass(), -1);
#         if(id == -1) throw new ArcRuntimeException("Unknown packet type: " + packet.getClass());
#         return (byte)id;
#     }
# Frame: the packet class name and the packetToId
# map are precomputed; GD returns the mapped id,
# or -1 when unknown (the Java throw is NOT
# modeled -- the caller checks the -1 sentinel).
# Tenth of the thirteen N2651 bundled methods
# (Net.java:72), between getPacketClassId
# (Net.java:68) and newPacket (Net.java:78) in
# Java order. NOT getPacketClassId (N2614).
static func source_net_get_packet_id_state(packet_class_name: String, packet_to_id: Dictionary) -> Dictionary:
	return {"packet_id": packet_to_id.get(packet_class_name, -1)}

# Net.newPacket(byte) (Net.java:78-79):
#     public static <T extends Packet> T newPacket(byte id){
#         return ((Prov<T>)packetProvs.get(id & 0xff)).get();
#     }
# packetProvs holds one provider per packet
# id; the byte id is masked with 0xff before
# indexing, so 257 reads index 1 and -254
# reads index 2. No live packet is created in
# GD: the frame supplies the provider type
# names by index (packet_types) and GD
# applies the mask and the lookup, returning
# the packet-dict frame for that type.
static func source_net_new_packet_state(packet_id: int, packet_types: Array) -> Dictionary:
	return {"packet": {"type": packet_types[packet_id & 0xff]}}

# Net.handleException(Throwable) (N2892, Net.java:86-94):
# descriptor dispatch -- the instanceof legs are precomputed
# booleans, checked in Java order (ArcNetException first, so
# it wins if both were somehow set); the wrapped IOException
# carries the literal message plus the original exception as
# cause, and showError itself is a later presentation slice,
# only a callee-result op inside the app post. A null
# exception matches neither instanceof and passes through.
static func source_net_handle_exception_state(is_arc_net_exception: bool, is_closed_channel_exception: bool, exception: Variant) -> Dictionary:
	if is_arc_net_exception:
		return {"branch": "mismatch", "ops": [["app_post", ["show_error", ["io_exception", "mismatch", exception]]]]}
	if is_closed_channel_exception:
		return {"branch": "alreadyconnected", "ops": [["app_post", ["show_error", ["io_exception", "alreadyconnected", exception]]]]}
	return {"branch": "passthrough", "ops": [["app_post", ["show_error", exception]]]}

# Net.showError(Throwable) (N2911, Net.java:97-142):
# presentation-descriptor frame: the exception is a
# node chain (class name, message, instanceof names,
# stack frames, cause) and bundle texts are callee
# results keyed by bundle key, a missing key reading
# as the arc placeholder. Headless only logs at the
# end; non-headless walks to the deepest cause for
# the type, takes the last non-null chain message
# lowercased as the error, classifies in Java branch
# order (the neat-error string is only built when
# the earlier invalid-address legs all miss, and the
# stack top is only read for an index error that is
# not already a mismatch), shows the exception only
# for the any leg and formatted text otherwise,
# hides the load fragment, disconnects only as a
# client, and logs last. A null exception
# non-headless throws before any of that, log
# included. Between handleException (86) and
# setClientLoaded (147) in Java order.
static func source_net_show_error_state(headless: bool, exception: Variant, bundle_texts: Dictionary, client: bool) -> Dictionary:
	var ops: Array = []
	if headless:
		ops.append(["log_err", exception])
		return {"ops": ops, "branch": "headless", "error_key": null, "base_error": null, "initial_error": null, "error": null, "type": null, "is_error": false, "deepest_class_name": null, "neat_error": null, "neat_error_evaluated": false, "stack_trace_checked": false, "shown": null, "show_exception_title": null, "show_text_title": null, "show_text_body": null, "loadfrag_hidden": false, "disconnected": false, "log_err": true, "thrown_error": null}
	if exception == null:
		return {"ops": ops, "branch": "none", "error_key": null, "base_error": null, "initial_error": null, "error": null, "type": null, "is_error": false, "deepest_class_name": null, "neat_error": null, "neat_error_evaluated": false, "stack_trace_checked": false, "shown": null, "show_exception_title": null, "show_text_title": null, "show_text_body": null, "loadfrag_hidden": false, "disconnected": false, "log_err": false, "thrown_error": "NullPointerException"}
	var nodes: Array = []
	var node: Variant = exception
	while node != null:
		nodes.append(node)
		node = node.get("cause")
	var deepest: Dictionary = nodes[nodes.size() - 1]
	var base_error: Variant = exception.get("message")
	for i in range(1, nodes.size()):
		if nodes[i].get("message") != null:
			base_error = nodes[i].get("message")
	var initial_error: String = "" if base_error == null else str(base_error).to_lower()
	var type: String = ("class " + str(deepest.get("class_name"))).to_lower()
	var e_inst: Array = exception.get("instanceof", [])
	var direct_cause: Variant = exception.get("cause")
	var branch := "none"
	var error_key: Variant = null
	var is_error := false
	var neat_error: Variant = null
	var neat_error_evaluated := false
	var stack_trace_checked := false
	if e_inst.has("java.nio.BufferUnderflowException") or e_inst.has("java.nio.BufferOverflowException") or (direct_cause != null and direct_cause.get("instanceof", []).has("java.io.EOFException")):
		branch = "io"
		error_key = "error.io"
	else:
		var mismatch: bool = initial_error == "mismatch" or e_inst.has("net.jpountz.lz4.LZ4Exception")
		if not mismatch and e_inst.has("java.lang.IndexOutOfBoundsException"):
			stack_trace_checked = true
			var stack: Array = exception.get("stack_trace", [])
			if stack.size() > 0 and str(stack[0][0]).contains("java.nio"):
				mismatch = true
		if mismatch:
			branch = "mismatch"
			error_key = "error.mismatch"
		elif initial_error.contains("port out of range") or initial_error.contains("invalid argument") or (initial_error.contains("invalid") and initial_error.contains("address")):
			branch = "invalidaddress"
			error_key = "error.invalidaddress"
		else:
			neat_error_evaluated = true
			var neat := ""
			for n in nodes:
				var full: String = str(n.get("class_name")).replace("Exception", "")
				neat += "> " + full.substr(full.rfind(".") + 1)
				if n.get("message") != null:
					neat += ": '" + str(n.get("message")) + "'"
				for frame in n.get("stack_trace", []):
					var frame_class: String = str(frame[0])
					var frame_simple: String = frame_class.substr(frame_class.rfind(".") + 1)
					if frame_class.contains("MethodAccessor") or frame_simple == "Method":
						continue
					neat += "\n" + frame_simple + "." + str(frame[1]) + ": " + str(frame[2])
				neat += "\n"
			neat_error = neat
			if neat.contains("address associated"):
				branch = "invalidaddress"
				error_key = "error.invalidaddress"
			elif initial_error.contains("connection refused") or initial_error.contains("route to host") or type.contains("unknownhost"):
				branch = "unreachable"
				error_key = "error.unreachable"
			elif type.contains("timeout"):
				branch = "timedout"
				error_key = "error.timedout"
			elif initial_error == "alreadyconnected" or initial_error.contains("connection is closed"):
				branch = "alreadyconnected"
				error_key = "error.alreadyconnected"
			elif initial_error != "":
				branch = "any"
				error_key = "error.any"
				is_error = true
	var error: String = initial_error
	if error_key != null:
		error = str(bundle_texts.get(error_key, "???" + str(error_key) + "???"))
		ops.append(["bundle_get", error_key])
	var shown: Variant = null
	var show_exception_title: Variant = null
	var show_text_title: Variant = null
	var show_text_body: Variant = null
	if is_error:
		shown = "exception"
		show_exception_title = "@error.any"
		ops.append(["show_exception", "@error.any", exception])
	else:
		shown = "text"
		show_text_title = ""
		var pattern: String = str(bundle_texts.get("connectfail", "???connectfail???"))
		var formatted := ""
		var pi := 0
		while pi < pattern.length():
			if pattern.substr(pi, 2) == "{{":
				formatted += "{"
				pi += 2
			elif pattern.substr(pi, 3) == "{0}":
				formatted += error
				pi += 3
			else:
				formatted += pattern[pi]
				pi += 1
		show_text_body = formatted
		ops.append(["bundle_format", "connectfail", error])
		ops.append(["show_text", "", show_text_body])
	ops.append(["loadfrag_hide"])
	var disconnected := false
	if client:
		disconnected = true
		ops.append(["disconnect_quietly"])
	ops.append(["log_err", exception])
	return {"ops": ops, "branch": branch, "error_key": error_key, "base_error": base_error, "initial_error": initial_error, "error": error, "type": type, "is_error": is_error, "deepest_class_name": deepest.get("class_name"), "neat_error": neat_error, "neat_error_evaluated": neat_error_evaluated, "stack_trace_checked": stack_trace_checked, "shown": shown, "show_exception_title": show_exception_title, "show_text_title": show_text_title, "show_text_body": show_text_body, "loadfrag_hidden": true, "disconnected": disconnected, "log_err": true, "thrown_error": null}

# Net.setClientLoaded(boolean) (N2892, Net.java:147-158):
# the flag is assigned first; queued packets are handled in
# queue order only when loading finished, but the queue is
# cleared unconditionally -- setClientLoaded(false) drops
# every queued packet unhandled. The queue snapshot is the
# frame input; handleClientReceived is a callee-result op.
static func source_net_set_client_loaded_state(loaded: bool, packet_queue: Array) -> Dictionary:
	var ops: Array = []
	var handled := 0
	if loaded:
		for packet in packet_queue:
			ops.append(["handle_client_received", packet])
			handled += 1
	ops.append(["packet_queue_clear"])
	return {"client_loaded": loaded, "ops": ops, "packet_queue": [], "handled_count": handled}

# Net.setClientConnected() (N2684, Net.java):
#     public void setClientConnected(){
#         active = true;
#         server = false;
# Frame: Zero-param field setter: both fields are overwritten unconditionally, so the frame carries nothing and GD returns the fixed post-call state.
static func source_net_set_client_connected_state() -> Dictionary:
	return {"active": true, "server": false}

# Net.connect(String,int,Runnable) (N2897, Net.java:168-184):
# stream state cleared before the try, so even the
# already-active leg clears it; that leg throws and the
# catch routes to the error display callee-result op.
# Provider failure likewise leaves both fields untouched.
static func source_net_connect_state(ip: String, port: int, success: Variant, active: bool, provider_throws: bool) -> Dictionary:
	var ops: Array = [["streams_clear"], ["current_stream_null"]]
	if active:
		ops.append(["show_error", "alreadyconnected"])
		return {"ops": ops, "active": true, "server": null, "error": "alreadyconnected"}
	ops.append(["fire_client_server_connect_event", ip, port])
	ops.append(["provider_connect_client", ip, port, success])
	if provider_throws:
		ops.append(["show_error", "io_exception"])
		return {"ops": ops, "active": false, "server": null, "error": "io_exception"}
	return {"ops": ops, "active": true, "server": false, "error": null}

# Net.host(int) (N2892, Net.java:189-195): provider delegate
# first -- if hostServer throws IOException the active/server
# fields are never set and no RPC task is scheduled, so the
# throw leg returns null fields (prior state unknown to the
# frame). On success the 60f delayed platform RPC update is
# the last op; the port passes through unvalidated.
static func source_net_host_state(port: int, provider_throws: bool) -> Dictionary:
	if provider_throws:
		return {"ops": [["provider_host_server", port]], "active": null, "server": null, "error": "io_exception"}
	return {"ops": [["provider_host_server", port], ["run_task", 60.0, "platform_update_rpc"]], "active": true, "server": true, "error": null}

# Net.closeServer() (N2897, Net.java:200-208): kick every
# connection with the server-close reason first, then the
# provider close; both fields cleared even when empty.
static func source_net_close_server_state(connections: Array) -> Dictionary:
	var ops: Array = []
	for con in connections:
		ops.append(["call_kick", con, "server_close"])
	ops.append(["provider_close_server"])
	return {"ops": ops, "server": false, "active": false, "kicked_count": connections.size()}

# Net.reset() (N2892, Net.java:210-213): close the server
# first, then disconnect the client without a further reset;
# both callees are descriptor ops in Java order.
static func source_net_reset_state() -> Dictionary:
	return {"ops": [["close_server"], ["net_client_disconnect_no_reset"]]}

# Net.disconnect() (N2897, Net.java:215-226): log only for
# an active client; provider disconnect and stream builder
# closes run unconditionally, map entries themselves kept.
static func source_net_disconnect_state(active: bool, server: bool, streams: Array) -> Dictionary:
	var ops: Array = []
	if active and not server:
		ops.append(["log_info", "Disconnecting."])
	ops.append(["provider_disconnect_client"])
	for stream in streams:
		ops.append(["stream_close", stream])
	return {"ops": ops, "server": false, "active": false, "current_stream": null, "stream_count": streams.size()}

# Net.discoverServers(Cons<Host>, Runnable) (N2887, Net.java:232-234):
# one-line provider delegate; both callbacks pass through uninvoked
# and no discovery thread starts in GD. Null descriptors pass
# through (Java would only fail inside the provider).
static func source_net_discover_servers_state(cons: Variant, done: Variant) -> Dictionary:
	return {"ops": [["provider_discover_servers", cons, done]]}

# Net.getConnections() (N2671, Net.java:239-241):
#     public Iterable<NetConnection> getConnections(){
#         return (Iterable<NetConnection>)provider.getConnections();
#     }
# One-line provider delegate. Frame: the provider connection
# list precomputed as an Array of connection ids; GD returns
# it as-is. The unchecked cast has no GD counterpart.
# Between newPacket and getConnectFilter (375) here, before
# active (390) in Java order.
static func source_net_get_connections_state(connections: Array) -> Dictionary:
	return {"connections": connections}

# Net.send(Object,boolean) (N2897, Net.java:244-252):
# server broadcasts to each provider connection, client
# delegates once; no active check on either leg.
static func source_net_send_state(server: bool, connections: Array, object: Variant, reliable: bool) -> Dictionary:
	var ops: Array = []
	if server:
		for con in connections:
			ops.append(["con_send", con, object, reliable])
		return {"ops": ops, "sent_count": connections.size()}
	ops.append(["provider_send_client", object, reliable])
	return {"ops": ops, "sent_count": 1}

# Net.sendExcept(NetConnection,Object,boolean) (N2897,
# Net.java:255-261): identity exclusion, no server check.
static func source_net_send_except_state(connections: Array, except: Variant, object: Variant, reliable: bool) -> Dictionary:
	var ops: Array = []
	for con in connections:
		if not is_same(con, except):
			ops.append(["con_send", con, object, reliable])
	return {"ops": ops, "sent_count": ops.size()}

# Net.getCurrentStream() (N2684, Net.java):
#     public @Nullable StreamBuilder getCurrentStream(){
#         return currentStream;
# Frame: current_stream is the precomputed field descriptor; GD returns it as-is, preserving identity for Dictionary descriptors.
static func source_net_get_current_stream_state(current_stream: Variant) -> Dictionary:
	return {"current_stream": current_stream}

# Net.setConnectFilter(ServerConnectFilter) (N2684, Net.java):
#     public void setConnectFilter(@Nullable ServerConnectFilter filter){
#         provider.setConnectFilter(filter);
# Frame: One-line provider delegate: connect_filter is the filter descriptor; GD models the provider state as the returned descriptor. The filter is only registered, never invoked.
static func source_net_set_connect_filter_state(connect_filter: Variant) -> Dictionary:
	return {"connect_filter": connect_filter}

# Net.getConnectFilter() (N2671, Net.java:375-377):
#     public @Nullable ServerConnectFilter getConnectFilter(){
#         return provider.getConnectFilter();
#     }
# One-line provider delegate. Frame: the provider filter
# descriptor precomputed, null when unset; GD returns it
# as-is. Between getConnections (239) and active (390) in
# Java order.
static func source_net_get_connect_filter_state(connect_filter: Variant) -> Dictionary:
	return {"connect_filter": connect_filter}

# Net.pingHost(String, int, Cons<Host>, Cons<Exception>) (N2887,
# Net.java:383-385): only submits a lambda to pingExecutor; the
# provider.pingHost call inside runs later on the pooled thread.
# Ops nest submit(provider_ping_host(...)); port passes through
# unvalidated and neither callback fires in GD.
static func source_net_ping_host_state(address: String, port: int, valid: Variant, failed: Variant) -> Dictionary:
	return {"ops": [["ping_executor_submit", ["provider_ping_host", address, port, valid, failed]]]}

# Net.active() (Net.java:390-391):
#     public boolean active(){
#         return active;
#     }
# The active field, flipped by the live
# connection lifecycle (not ported); this is
# only the field read.
static func source_net_active_state(active: bool) -> Dictionary:
	return {"active": active}

# Net.server() (Net.java:397-398):
#     public boolean server(){
#         return server && active;
#     }
# True only on a server that is also active.
# This is the Net class method -- not the
# NetServer class above: the frame supplies
# both fields already read.
static func source_net_server_state(server: bool, active: bool) -> Dictionary:
	return {"server": server and active}

# Net.client() (N2887 twin-register, owner N804, Net.java:404-406):
# N804 quoted the net.client() call line only as dependency
# evidence and no GD function existed; decl+return claimed here.
# !server && active over precomputed field reads -- an inactive
# non-server and an active server are both not clients.
static func source_net_is_client_state(server: bool, active: bool) -> Dictionary:
	return {"client": not server and active}

# Net.dispose() (N2892, Net.java:408-412): provider dispose
# delegate, then both lifecycle fields cleared unconditionally
# (server first in Java, active second; the returned state is
# the fixed post-call pair).
static func source_net_dispose_state() -> Dictionary:
	return {"ops": [["provider_dispose"]], "server": false, "active": false}

# Net.NetProvider.dispose() (N2892, Net.java:448-451): the
# interface default method -- disconnect the client leg first,
# then close the server leg; concrete providers overriding
# dispose are their own slices.
static func source_net_provider_dispose_state() -> Dictionary:
	return {"ops": [["disconnect_client"], ["close_server"]]}

# SteamAdmin.fetch() (N2887, SteamAdmin.java:17-19): no-arg
# delegate to fetch(false), so the cache-bust leg is never taken
# from this overload; the fetch(boolean) body is a later slice.
static func source_steam_admin_fetch_state() -> Dictionary:
	return {"ops": [["fetch", false]], "cache_bust": false}

# SteamAdmin.fetch(boolean) (N2905, SteamAdmin.java:21-36):
# descriptor frame. Non-steam is an absolute no-op; the
# plain leg fetches the first bans URL directly, the
# cache-bust leg asks the commits API for the latest sha
# and swaps it into that URL inside the submit callback.
# A sha extraction failure logs and falls back to the
# original URL; the impl call sits inside the same try,
# so its failure takes the same fallback. The plain leg
# impl failure propagates to the caller.
static func source_steam_admin_fetch_cache_bust_state(steam: bool, cache_bust: bool, gh_api: String, url0: String, sha: Variant, parse_error: Variant, impl_error: Variant) -> Dictionary:
	if not steam:
		return {"ops": [], "callback_ops": [], "fetched_url": null, "error": null}
	if not cache_bust:
		return {"ops": [["fetch_impl", url0]], "callback_ops": [], "fetched_url": url0, "error": impl_error}
	var ops: Array = [["http_get", gh_api + "/repos/Anuken/MindustrySteamBans/commits?path=data.json&per_page=1"], ["http_submit"]]
	var callback_ops: Array = []
	var fetched_url: Variant = null
	if sha == null:
		callback_ops.append(["log_err", "Failed to fetch latest commit", parse_error])
		callback_ops.append(["fetch_impl", url0])
		fetched_url = url0
	else:
		var replaced: String = url0.replace("master", str(sha))
		callback_ops.append(["fetch_impl", replaced])
		fetched_url = replaced
		if impl_error != null:
			callback_ops.append(["log_err", "Failed to fetch latest commit", impl_error])
			callback_ops.append(["fetch_impl", url0])
			fetched_url = url0
	return {"ops": ops, "callback_ops": callback_ops, "fetched_url": fetched_url, "error": null}

# SteamAdmin.fetchImpl(String) (N2905,
# SteamAdmin.java:38-44): descriptor frame. The fetch
# runs first with a fail leg that retries the second
# bans URL and then gives up silently; only afterwards
# is the repeating 300 second timer scheduled, and only
# once thanks to the scheduled flag. A synchronous
# fetch failure therefore leaves the timer unscheduled.
static func source_steam_admin_fetch_impl_state(github_url: String, url1: String, scheduled: bool, fetch_error: Variant) -> Dictionary:
	var ops: Array = [["fetch", github_url, ["fetch", url1, ["noop"]]]]
	if fetch_error != null:
		return {"ops": ops, "scheduled": scheduled, "error": fetch_error}
	var now_scheduled: bool = scheduled
	if not scheduled:
		now_scheduled = true
		ops.append(["timer_schedule", "SteamAdmin::fetch", 300.0, 300.0])
	return {"ops": ops, "scheduled": now_scheduled, "error": null}

# SteamAdmin.fetch(String,Runnable) (N2905,
# SteamAdmin.java:46-63): descriptor frame. The error
# leg logs and runs the fail callback, keeping the old
# data. The submit leg posts the parse to the app
# thread: a parse failure logs and keeps the old data,
# a null parse result replaces the data with null and
# then fails on the ban check, and a good parse
# replaces bans/admins and kicks every online player
# whose uuid is newly banned, in player order.
static func source_steam_admin_fetch_url_state(url: String, fail: Variant, outcome: String, http_error: Variant, result_text: String, parse_ok: bool, parsed_is_null: bool, parsed_bans: Array, parsed_admins: Array, parse_error: Variant, players: Array, old_bans: Array, old_admins: Array) -> Dictionary:
	var ops: Array = [["http_get", url], ["http_error_handler"], ["http_submit"]]
	if outcome == "error":
		ops.append(["log_err", "Failed to fetch Steam bans", http_error])
		ops.append(["fail_run", fail])
		return {"ops": ops, "callback_ops": [], "bans": old_bans, "admins": old_admins, "kicked": []}
	ops.append(["core_app_post"])
	var callback_ops: Array = [["json_read", "SteamAdminData", result_text]]
	if not parse_ok:
		callback_ops.append(["log_err", "Failed to parse Steam ban data", parse_error])
		return {"ops": ops, "callback_ops": callback_ops, "bans": old_bans, "admins": old_admins, "kicked": []}
	if parsed_is_null:
		callback_ops.append(["log_err", "Failed to parse Steam ban data", parse_error])
		return {"ops": ops, "callback_ops": callback_ops, "bans": null, "admins": null, "kicked": []}
	var kicked: Array = []
	for uuid in players:
		if parsed_bans.has(uuid):
			kicked.append(uuid)
			callback_ops.append(["kick", uuid, "banned"])
	return {"ops": ops, "callback_ops": callback_ops, "bans": parsed_bans, "admins": parsed_admins, "kicked": kicked}

# SteamAdmin.isBanned(String) (N2651, SteamAdmin.java:65-69):
#     public static boolean isBanned(String id){
#         //bans are ignored with private lobbies
#         if(!id.startsWith("steam:") || !Core.settings.getBool("steampublichost2")) return false;
#         return data.bans.contains(id.substring("steam:".length()));
#     }
# Frame: the id, the steampublichost2 setting and
# the ban set are precomputed (the live
# SteamAdminData is NOT read in GD); GD only checks
# the prefix, the setting and the set membership.
# Thirteenth of the thirteen N2651 bundled methods
# (SteamAdmin.java:65), a new SteamAdmin cluster at
# the end of this file, before isAdmin (SteamAdmin.java:71)
# in Java order.
static func source_steam_admin_is_banned_state(id: String, steampublichost2: bool, bans: Array) -> Dictionary:
	if not id.begins_with("steam:") or not steampublichost2:
		return {"is_banned": false}
	return {"is_banned": bans.has(id.substr(6))}

# SteamAdmin.isAdmin(String) (N2651, SteamAdmin.java:71-74):
#     public static boolean isAdmin(String id){
#         if(!id.startsWith("steam:")) return false;
#         return data.admins.contains(id.substring("steam:".length()));
#     }
# Frame: the id and the admin set are precomputed
# (the live SteamAdminData is NOT read in GD); GD
# only checks the prefix and the set membership.
# Twelfth of the thirteen N2651 bundled methods
# (SteamAdmin.java:71), after isBanned
# (SteamAdmin.java:65) in Java order.
static func source_steam_admin_is_admin_state(id: String, admins: Array) -> Dictionary:
	return {"is_admin": id.begins_with("steam:") and admins.has(id.substr(6))}

# NetworkIO.writeWorld(Player, OutputStream) (N2890,
# NetworkIO.java:30-67): stream descriptor. Campaign-only
# researched rebuild first (clear, then unlockable +
# unlocked + tech node entries in content order), then
# write ops in Java order; callee results are precomputed
# descriptor inputs. A throw leg truncates ops and wraps
# the IOException; the researched rebuild already applied.
static func source_network_io_write_world_state(is_campaign: bool, content_entries: Array, existing_researched: Array, rules_json: Variant, map_locales_json: Variant, map_tags: Variant, wave: int, wavetime: float, tick: float, seed0: int, seed1: int, player_id: int, player: Variant, throw_at: int) -> Dictionary:
	var researched: Array = existing_researched.duplicate()
	if is_campaign:
		researched = []
		for entry in content_entries:
			if entry.get("unlockable") == true and entry.get("unlocked") == true and entry.get("has_tech_node") == true:
				researched.append(entry.get("name"))
	var ops: Array = [["write_utf", rules_json], ["write_utf", map_locales_json], ["write_string_map", map_tags], ["write_int", wave], ["write_float", PackedFloat32Array([wavetime])[0]], ["write_double", tick], ["write_long", seed0], ["write_long", seed1], ["write_int", player_id], ["player_write", player], ["write_data_patches", false], ["write_content_header"], ["write_map"], ["write_team_blocks"], ["write_markers"], ["write_custom_chunks", true]]
	var error: Variant = null
	if throw_at >= 0 and throw_at < ops.size():
		ops = ops.slice(0, throw_at + 1)
		error = "RuntimeException"
	return {"ops": ops, "researched": researched, "error": error}

# NetworkIO.loadWorld(InputStream) (N2890,
# NetworkIO.java:69-103): stream descriptor. Read ops in
# Java order with state applied from completed legs only;
# the stream player id is assigned after the player read
# leg. A throw leg stops application and wraps the
# IOException; the finally leg always clears the
# temporary mapper.
static func source_network_io_load_world_state(rules_utf: Variant, map_locales_utf: Variant, map_tags: Variant, wave: int, wavetime: float, tick: float, seed0: int, seed1: int, player_id: int, throw_at: int) -> Dictionary:
	var legs: Array = [["time_clear"], ["read_rules_utf", rules_utf], ["read_map_locales_utf", map_locales_utf], ["read_string_map", map_tags], ["read_wave", wave], ["read_wavetime", PackedFloat32Array([wavetime])[0]], ["read_tick", tick], ["read_seed0", seed0], ["read_seed1", seed1], ["groups_clear"], ["read_player_id", player_id], ["player_reset"], ["player_read"], ["assign_player_id", player_id], ["player_add"], ["read_data_patches"], ["read_content_header"], ["read_map", "world.context"], ["read_team_blocks"], ["read_markers"], ["read_custom_chunks"]]
	var fields: Array = ["", "rules_utf", "map_locales_utf", "map_tags", "wave", "wavetime", "tick", "seed0", "seed1", "", "", "", "", "player_id", "", "", "", "", "", "", ""]
	var state: Dictionary = {"rules_utf": null, "map_locales_utf": null, "map_tags": null, "wave": null, "wavetime": null, "tick": null, "seed0": null, "seed1": null, "player_id": null}
	var ops: Array = []
	var error: Variant = null
	for i in legs.size():
		ops.append(legs[i])
		if i == throw_at:
			error = "RuntimeException"
			break
		if fields[i] != "":
			state[fields[i]] = legs[i][1]
	ops.append(["set_temporary_mapper", null])
	return {"ops": ops, "state": state, "error": error, "temporary_mapper_cleared": true}

# NetworkIO.writeRequiredAssets(OutputStream, Seq<DataAsset>)
# (N2895, NetworkIO.java:105-118): stream descriptor. The
# count int goes first, then each hash verbatim in index
# order (no length check on the hash bytes); a missing
# hash throws with the asset path after earlier writes.
static func source_network_io_write_required_assets_state(assets: Variant, throw_at: int) -> Dictionary:
	if assets == null:
		return {"ops": [], "written": 0, "error": "NullPointerException"}
	var ops: Array = [["write_int", assets.size()]]
	if throw_at == 0:
		return {"ops": ops, "written": 0, "error": "RuntimeException"}
	var written := 0
	for i in assets.size():
		var asset: Variant = assets[i]
		if asset == null:
			return {"ops": ops, "written": written, "error": "NullPointerException"}
		if asset.get("byte_hash") == null:
			return {"ops": ops, "written": written, "error": "RuntimeException: Invalid asset (missing hash): " + str(asset.get("path"))}
		ops.append(["write", asset.get("byte_hash")])
		if throw_at == i + 1:
			return {"ops": ops, "written": written, "error": "RuntimeException"}
		written += 1
	return {"ops": ops, "written": written, "error": null}

# NetworkIO.readRequiredAssets(InputStream) (N2895,
# NetworkIO.java:120-133): stream descriptor. Amount int,
# then that many fixed 32-byte hashes, each encoded by
# the already-ported hash encoder callee; a short chunk
# is the wrapped EOF leg with the partial result kept.
static func source_network_io_read_required_assets_state(amount: int, hash_chunks: Array, throw_at: int) -> Dictionary:
	var ops: Array = [["read_int", amount]]
	var result: Array = []
	if throw_at == 0:
		return {"ops": ops, "result": result, "error": "RuntimeException"}
	for i in maxi(amount, 0):
		var chunk: Array = hash_chunks[i] if i < hash_chunks.size() else []
		if chunk.size() < 32:
			ops.append(["read_fully", chunk.size()])
			return {"ops": ops, "result": result, "error": "RuntimeException"}
		ops.append(["read_fully", 32])
		if throw_at == i + 1:
			return {"ops": ops, "result": result, "error": "RuntimeException"}
		result.append(source_data_asset_state.source_data_asset_cache_encode_hash_state(chunk.slice(0, 32)).get("hash"))
	return {"ops": ops, "result": result, "error": null}

# NetworkIO.writeAssets(OutputStream, Seq<DataAsset>)
# (N2896, NetworkIO.java:135-147): stream descriptor.
# Count int first, then per asset a length int and the
# cache-file bytes verbatim; a missing cache file throws
# with the asset path after earlier writes.
static func source_network_io_write_assets_state(assets: Variant, throw_at: int) -> Dictionary:
	if assets == null:
		return {"ops": [], "written": 0, "error": "NullPointerException"}
	var ops: Array = [["write_int", assets.size()]]
	if throw_at == 0:
		return {"ops": ops, "written": 0, "error": "RuntimeException"}
	var written := 0
	for asset in assets:
		if asset == null:
			return {"ops": ops, "written": written, "error": "NullPointerException"}
		if asset.get("bytes") == null:
			return {"ops": ops, "written": written, "error": "RuntimeException: Cache file for asset " + str(asset.get("path")) + " not found!"}
		var bytes: Array = asset.get("bytes")
		ops.append(["write_int", bytes.size()])
		ops.append(["write", bytes])
		if throw_at == written + 1:
			return {"ops": ops, "written": written, "error": "RuntimeException"}
		written += 1
	return {"ops": ops, "written": written, "error": null}

# NetworkIO.loadAssets(InputStream) (N2896,
# NetworkIO.java:149-161): stream descriptor. Amount
# int, then per asset a length int and that many bytes
# added to the cache; only a closed channel is swallowed,
# other IO failures propagate with partial adds kept.
static func source_network_io_load_assets_state(amount: int, chunks: Array, throw_at: int) -> Dictionary:
	var ops: Array = [["read_int", amount]]
	var added: Array = []
	if throw_at == 0:
		return {"ops": ops, "added": added, "error": null, "closed_ignored": true}
	for i in maxi(amount, 0):
		var chunk: Dictionary = chunks[i] if i < chunks.size() else {"len": 0, "bytes": []}
		var length: int = chunk.get("len")
		ops.append(["read_int", length])
		if length < 0:
			return {"ops": ops, "added": added, "error": "NegativeArraySizeException", "closed_ignored": false}
		var bytes: Array = chunk.get("bytes")
		if throw_at == i + 1:
			return {"ops": ops, "added": added, "error": null, "closed_ignored": true}
		ops.append(["read_fully", mini(bytes.size(), length)])
		if bytes.size() < length:
			return {"ops": ops, "added": added, "error": "IOException", "closed_ignored": false}
		var payload: Array = bytes.slice(0, length)
		ops.append(["add", payload])
		added.append(payload)
	return {"ops": ops, "added": added, "error": null, "closed_ignored": false}

# NetworkIO.writeServerData() (N2903, NetworkIO.java:163-185):
# stream descriptor. Headless selects the server name and the
# description (empty when the desc setting is off); a client
# uses the player name and an empty description, and the desc
# setting is never evaluated. Bytes go into a fixed 500-byte
# buffer that is returned unflipped, so position is the byte
# count written. String legs truncate at 100/64/32/100/50 via
# the 3-arg writeString body below; totalPlayers and port fall
# back to player count / default port when the setting is
# absent. Null desc while headless throws before the map leg;
# null name/map/version type throw at their write legs with
# partial bytes kept; null modeName writes empty.
static func source_network_io_write_server_data_state(headless: bool, server_name: Variant, player_name: Variant, desc: Variant, map_name: Variant, total_players_setting: Variant, player_count: int, wave: int, version_build: int, version_type: Variant, mode_ordinal: int, player_limit: int, mode_name: Variant, port_setting: Variant, default_port: int) -> Dictionary:
	var name: Variant = server_name if headless else player_name
	var description: Variant = ""
	var bytes := PackedByteArray()
	if headless:
		if desc == null:
			return {"bytes": bytes, "capacity": 500, "position": 0, "name": name, "description": null, "error": "NullPointerException", "stage": "description"}
		description = desc if desc != "off" else ""
	var leg := source_network_io_write_string_maxlen_state(name, 100)
	if leg.get("error") != null:
		return {"bytes": bytes, "capacity": 500, "position": bytes.size(), "name": name, "description": description, "error": leg.get("error"), "stage": "name"}
	bytes.append_array(leg.get("bytes"))
	leg = source_network_io_write_string_maxlen_state(map_name, 64)
	if leg.get("error") != null:
		return {"bytes": bytes, "capacity": 500, "position": bytes.size(), "name": name, "description": description, "error": leg.get("error"), "stage": "map"}
	bytes.append_array(leg.get("bytes"))
	var total_players: int = total_players_setting if total_players_setting != null else player_count
	for value in [total_players, wave, version_build]:
		var wrapped := wrapi(value, -2147483648, 2147483648)
		bytes.append((wrapped >> 24) & 0xff)
		bytes.append((wrapped >> 16) & 0xff)
		bytes.append((wrapped >> 8) & 0xff)
		bytes.append(wrapped & 0xff)
	leg = source_network_io_write_string_maxlen_state(version_type, 32)
	if leg.get("error") != null:
		return {"bytes": bytes, "capacity": 500, "position": bytes.size(), "name": name, "description": description, "error": leg.get("error"), "stage": "version_type"}
	bytes.append_array(leg.get("bytes"))
	bytes.append(wrapi(mode_ordinal, -128, 128) & 0xff)
	var wrapped_limit := wrapi(player_limit, -2147483648, 2147483648)
	bytes.append((wrapped_limit >> 24) & 0xff)
	bytes.append((wrapped_limit >> 16) & 0xff)
	bytes.append((wrapped_limit >> 8) & 0xff)
	bytes.append(wrapped_limit & 0xff)
	leg = source_network_io_write_string_maxlen_state(description, 100)
	bytes.append_array(leg.get("bytes"))
	leg = source_network_io_write_string_maxlen_state("" if mode_name == null else mode_name, 50)
	bytes.append_array(leg.get("bytes"))
	var port: int = port_setting if port_setting != null else default_port
	var wrapped_port := wrapi(port, -32768, 32768)
	bytes.append((wrapped_port >> 8) & 0xff)
	bytes.append(wrapped_port & 0xff)
	return {"bytes": bytes, "capacity": 500, "position": bytes.size(), "name": name, "description": description, "error": null, "stage": null}

# NetworkIO.readServerData(int, String, ByteBuffer) (N2903,
# NetworkIO.java:187-206): stream descriptor, the inverse parse
# into a Host descriptor. Strings use the unsigned length byte
# of the readString callee; ints and the port short are
# big-endian. A mode byte at or past the gamemode count clamps
# to index 0, but a negative mode indexes negatively and
# throws. Port 0 falls back to the default port, a negative
# port is kept, and an empty modeName reads as null. Short
# buffers throw underflow at the leg reached.
static func source_network_io_read_server_data_state(ping: int, host_address: Variant, buffer: Variant, vars_port: int, gamemode_names: Array) -> Dictionary:
	if buffer == null:
		return {"host": null, "position": 0, "mode": null, "error": "NullPointerException", "stage": "host"}
	var buf: PackedByteArray = buffer
	var cursor := [0]
	var underflow := func(stage: String, mode: Variant) -> Dictionary:
		return {"host": null, "position": cursor[0], "mode": mode, "error": "BufferUnderflowException", "stage": stage}
	var read_str := func() -> Variant:
		if cursor[0] >= buf.size():
			return null
		var length: int = buf[cursor[0]]
		if cursor[0] + 1 + length > buf.size():
			return null
		var text := buf.slice(cursor[0] + 1, cursor[0] + 1 + length).get_string_from_utf8()
		cursor[0] += 1 + length
		return text
	var read_int := func() -> Variant:
		if cursor[0] + 4 > buf.size():
			return null
		var value := (buf[cursor[0]] << 24) | (buf[cursor[0] + 1] << 16) | (buf[cursor[0] + 2] << 8) | buf[cursor[0] + 3]
		cursor[0] += 4
		return wrapi(value, -2147483648, 2147483648)
	var host_name: Variant = read_str.call()
	if host_name == null:
		return underflow.call("host", null)
	var map_name: Variant = read_str.call()
	if map_name == null:
		return underflow.call("map", null)
	var players: Variant = read_int.call()
	if players == null:
		return underflow.call("players", null)
	var wave: Variant = read_int.call()
	if wave == null:
		return underflow.call("wave", null)
	var version: Variant = read_int.call()
	if version == null:
		return underflow.call("version", null)
	var version_type: Variant = read_str.call()
	if version_type == null:
		return underflow.call("version_type", null)
	if cursor[0] >= buf.size():
		return underflow.call("mode", null)
	var mode := wrapi(buf[cursor[0]], -128, 128)
	cursor[0] += 1
	var gamemode_index: int = mode if mode < gamemode_names.size() else 0
	if gamemode_index < 0 or gamemode_index >= gamemode_names.size():
		return {"host": null, "position": cursor[0], "mode": mode, "error": "ArrayIndexOutOfBoundsException", "stage": "gamemode"}
	var player_limit: Variant = read_int.call()
	if player_limit == null:
		return underflow.call("player_limit", mode)
	var description: Variant = read_str.call()
	if description == null:
		return underflow.call("description", mode)
	var mode_name: Variant = read_str.call()
	if mode_name == null:
		return underflow.call("mode_name", mode)
	if cursor[0] + 2 > buf.size():
		return underflow.call("port", mode)
	var port := wrapi((buf[cursor[0]] << 8) | buf[cursor[0] + 1], -32768, 32768)
	cursor[0] += 2
	var host_port: int = port if port != 0 else vars_port
	var host := {"ping": ping, "name": host_name, "address": host_address, "port": host_port, "map": map_name, "wave": wave, "players": players, "version": version, "version_type": version_type, "gamemode": gamemode_names[gamemode_index], "gamemode_index": gamemode_index, "player_limit": player_limit, "description": description, "mode_name": null if mode_name == "" else mode_name}
	return {"host": host, "position": cursor[0], "mode": mode, "error": null, "stage": null}

# NetworkIO.writeString(ByteBuffer, String, int) (N2903,
# NetworkIO.java:208-217): the real body behind the 2-arg
# delegate below (prefix owner N2887). UTF-8 bytes truncate to
# maxlen, possibly mid-character, then a single length byte
# (wrapping past 127) and the bytes are put. Null string
# throws at the encode leg; a negative maxlen below the byte
# length throws from the copy range before any put.
static func source_network_io_write_string_maxlen_state(string: Variant, maxlen: int) -> Dictionary:
	if string == null:
		return {"bytes": PackedByteArray(), "length": 0, "length_byte": 0, "truncated": false, "error": "NullPointerException"}
	var text: String = string
	var utf8 := text.to_utf8_buffer()
	var truncated := utf8.size() > maxlen
	if truncated:
		if maxlen < 0:
			return {"bytes": PackedByteArray(), "length": 0, "length_byte": 0, "truncated": truncated, "error": "IllegalArgumentException"}
		utf8 = utf8.slice(0, maxlen)
	var out := PackedByteArray([utf8.size() & 0xff])
	out.append_array(utf8)
	return {"bytes": out, "length": utf8.size(), "length_byte": wrapi(utf8.size(), -128, 128), "truncated": truncated, "error": null}

# NetworkIO.writeString(ByteBuffer, String) (N2887,
# NetworkIO.java:219-221): delegate to writeString(buffer, string,
# 32) with hard-coded maxlen 32; the callee truncation/length-byte
# body is a later NetworkIO slice. Distinct from the TypeIO
# writeString(ByteBuffer, String) of N2712.
static func source_network_io_write_string_state(buffer: Variant, string: Variant) -> Dictionary:
	return {"ops": [["write_string", buffer, string, 32]], "maxlen": 32}

# NetworkIO.readString(ByteBuffer) (N2655, NetworkIO.java:223-228):
#     private static String readString(ByteBuffer buffer){
#         short length = (short)(buffer.get() & 0xff);
#         byte[] bytes = new byte[length];
#         buffer.get(bytes);
#         return new String(bytes, charset);
#     }
# Frame: the GD function receives the already-read
# unsigned-byte length (0..255) and the length bytes
# the ByteBuffer would have produced, already read --
# there is no stream in GD. The bytes decode as UTF-8
# (Vars.charset is UTF-8, Vars.java:75). Same shape as
# TypeIO.readString(ByteBuffer) (N2652) but different
# length semantics (unsigned byte vs short) and a
# different class/file -- NOT a twin (the decl+return
# pair is 0-hit: private + param name `buffer` vs
# public + `read`). First NetworkIO function in the net
# home (SourceNetState.gd holds no other NetworkIO
# function yet), so it sits after the last SteamAdmin
# function (isAdmin) at the end of the file. First of
# the four N2655 bundled methods (NetworkIO.java:223).
static func source_network_io_read_string_state(length: int, bytes: PackedByteArray) -> Dictionary:
	return {"string": bytes.get_string_from_utf8()}

# CrashHandler.createReport/log/handle (N2907, CrashHandler.java:22-117):
# descriptor frame. writeException/getModCause/createReport are callee
# results; mods is null or the mod list descriptors filtered here by
# shouldBeEnabled() && isSupported(); the date strings are the
# SimpleDateFormat results, never wall-clock; System.exit is an op
# descriptor only and never exits. The report-issue line needs a
# non-null empty mod list and Version.build != -1, while mods null
# renders the no-mod-init line with no Mods prefix. In handle, the
# anuke non-steam leg exits before version load, report write and
# net dispose; version fields keep partial assignments when a parse
# throws; a plain build goes through the arc canParseInt quirk where
# the minimum int value itself reads as unparseable. Inserted before
# getModCause in Java order.
static func source_crash_handler_create_report_state(error: String, cause: Variant, mods: Variant, version_build: int, report_issue_url: String, version_combined: String, build_date: String, headless: bool, date_string: String, os_name: String, os_arch_bits: Variant, os_arch: String, graphics_present: bool, gl_version: Variant, is_android: bool, is_ios: bool, app_present: bool, app_version: Variant, java_version: String, max_memory: int, cores: int, state_present: bool, state_data_present: bool, patches: Array) -> Dictionary:
	var report: String
	if cause == null:
		report = "Mindustry has crashed. How unfortunate.\n"
	else:
		report = "The mod '" + str(cause.get("display_name", "")) + "' (" + str(cause.get("name", "")) + ")" + " has caused Mindustry to crash.\n"
	var mods_size_evaluated := false
	var build_evaluated := false
	var report_issue_included := false
	if mods != null:
		mods_size_evaluated = true
		if mods.size() == 0:
			build_evaluated = true
			if version_build != -1:
				report += "Report this at " + report_issue_url + "\n\n"
				report_issue_included = true
	var enabled: Array = []
	if mods != null:
		for mod in mods:
			if mod.get("should_be_enabled") == true and mod.get("is_supported") == true:
				enabled.append(mod)
	var mods_segment: String
	if mods == null:
		mods_segment = "<no mod init>"
	elif enabled.is_empty():
		mods_segment = "Mods: none (vanilla)"
	else:
		var joined := ""
		for i in enabled.size():
			if i > 0:
				joined += ", "
			joined += str(enabled[i].get("name", "")) + ":" + str(enabled[i].get("version", ""))
		mods_segment = "Mods: " + joined
	var patches_evaluated := state_present == true and state_data_present == true
	var patch_segment := ""
	if patches_evaluated and patches.size() > 0:
		var joined_patches := ""
		for i in patches.size():
			if i > 0:
				joined_patches += "\n---\n"
			joined_patches += str(patches[i])
		patch_segment = "Patches: \n" + joined_patches + "\n"
	report += "Version: " + version_combined + ("" if build_date == "unknown" else " (Built " + build_date + ")") + (" (Server)" if headless == true else "") + "\n"
	report += "Date: " + date_string + "\n"
	report += "OS: " + os_name + ((" x" + str(os_arch_bits)) if os_arch_bits != null else "") + " (" + os_arch + ")\n"
	if graphics_present == true and gl_version != null:
		report += "GL Version: " + str(gl_version) + "\n"
	if (is_android == true or is_ios == true) and app_present == true:
		report += "Android API level: " + str(app_version) + "\n"
	report += "Java Version: " + java_version + "\n"
	report += "Runtime Available Memory: " + str(max_memory / 1024 / 1024) + "mb\n"
	report += "Cores: " + str(cores) + "\n"
	if cause != null:
		report += "Likely Cause: " + str(cause.get("display_name", "")) + " (" + str(cause.get("name", "")) + " v" + str(cause.get("version", "")) + ")\n"
	report += mods_segment + "\n" + patch_segment + "\n\n" + error
	return {"report": report, "report_issue_included": report_issue_included, "mods_size_evaluated": mods_size_evaluated, "build_evaluated": build_evaluated, "gl_evaluated": graphics_present == true, "patches_evaluated": patches_evaluated}


static func source_crash_handler_log_state(data_directory: String, current_time_millis: int, report: String, failure_stage: String) -> Dictionary:
	if failure_stage == "data_directory":
		return {"ops": [], "path": null, "report_evaluated": false, "swallowed": true}
	var path := data_directory + "/crashes/crash_" + str(current_time_millis) + ".txt"
	if failure_stage == "create_report" or failure_stage == "write_string":
		return {"ops": [], "path": path, "report_evaluated": true, "swallowed": true}
	return {"ops": [["write_string", path, report]], "path": path, "report_evaluated": true, "swallowed": false}


static func source_crash_handler_handle_state(log_err_throws: bool, manual_save_throws: bool, username: Variant, version_modifier: Variant, version_type: Variant, version_number: int, version_build: int, version_revision: int, version_properties: Variant, properties_load_throws: bool, app_data_directory: String, app_name: String, date_string: String, report: String, write_failure_stage: String, net_dispose_throws: bool) -> Dictionary:
	var ops: Array = [["log_err_exception"]]
	if log_err_throws == true:
		ops.append(["print_stack_trace", "exception"])
	ops.append(["manual_save"])
	if manual_save_throws == true:
		ops.append(["manual_save_error_swallowed"])
	var result := {"ops": ops, "version_type": version_type, "version_number": version_number, "version_modifier": version_modifier, "version_build": version_build, "version_revision": version_revision, "report_path": null, "exited_early": false}
	if username == null:
		ops.append(["print_stack_trace", "death"])
		ops.append(["exit", 1])
		return result
	if str(username) == "anuke" and not (version_modifier is String and version_modifier == "steam"):
		ops.append(["exit", 1])
		result["exited_early"] = true
		return result
	if version_number == 0:
		ops.append(["load_version_properties", "/version.properties"])
		var parse_failed := false
		if version_properties == null or properties_load_throws == true:
			parse_failed = true
		else:
			result["version_type"] = version_properties.get("type", null)
			var parsed_number := _crash_handler_java_parse_int(version_properties.get("number", null))
			if parsed_number.get("ok") != true:
				parse_failed = true
			else:
				result["version_number"] = parsed_number.get("value")
				result["version_modifier"] = version_properties.get("modifier", null)
				var build_value: Variant = version_properties.get("build", null)
				if build_value == null or not (build_value is String):
					parse_failed = true
				elif build_value.contains("."):
					var parts: Array = []
					for part in build_value.split("."):
						parts.append(part)
					while not parts.is_empty() and parts[parts.size() - 1] == "":
						parts.remove_at(parts.size() - 1)
					if parts.is_empty():
						parse_failed = true
					else:
						var parsed_build := _crash_handler_java_parse_int(parts[0])
						if parsed_build.get("ok") != true:
							parse_failed = true
						else:
							result["version_build"] = parsed_build.get("value")
							if parts.size() < 2:
								parse_failed = true
							else:
								var parsed_revision := _crash_handler_java_parse_int(parts[1])
								if parsed_revision.get("ok") != true:
									parse_failed = true
								else:
									result["version_revision"] = parsed_revision.get("value")
				else:
					var arc_value := _crash_handler_arc_parse_int(build_value)
					result["version_build"] = arc_value if arc_value != -2147483648 else -1
		if parse_failed:
			ops.append(["print_stack_trace", "parse_error"])
			ops.append(["log_err", "Failed to parse version."])
	var path := app_data_directory + "/crashes/crash-report-" + date_string + ".txt"
	result["report_path"] = path
	ops.append(["mkdirs", app_data_directory + "/crashes"])
	if write_failure_stage == "create_report":
		ops.append(["log_err", "Failed to save local crash report."])
	elif write_failure_stage == "write_string":
		ops.append(["write_string", path, report])
		ops.append(["log_err", "Failed to save local crash report."])
	elif write_failure_stage == "write_listener":
		ops.append(["write_string", path, report])
		ops.append(["write_listener", path])
		ops.append(["log_err", "Failed to save local crash report."])
	else:
		ops.append(["write_string", path, report])
		ops.append(["write_listener", path])
	ops.append(["net_dispose"])
	if net_dispose_throws == true:
		ops.append(["net_dispose_error_swallowed"])
	ops.append(["exit", 1])
	return result


# CrashHandler.getModCause(Throwable) (N2661, CrashHandler.java:120-137):
#     public static @Nullable LoadedMod getModCause(Throwable e){
#         if(Vars.mods == null) return null;
#         try{
#             for(var element : e.getStackTrace()){
#                 String name = element.getClassName();
#                 if(!name.matches("(mindustry|arc|java|javax|sun|jdk)\\..*")){
#                     for(var mod : mods.list()){
#                         if(mod.meta.main != null && getMatches(mod.meta.main, name) > 0){
#                             return mod;
#                         }else if(element.getFileName() != null && element.getFileName().endsWith(".js") && element.getFileName().startsWith(mod.name + "/")){
#                             return mod;
#                         }
#                     }
#                 }
#             }
#         }catch(Throwable ignored){}
#         return null;
#     }
# Frame: the frame supplies mods_present (Vars.mods != null),
# the precomputed stack-trace entries (each {"class_name",
# "file_name"}) and the mod list in mods.list() order (each
# {"name", "main"}). GD returns the matching mod NAME, not a
# LoadedMod object. The system-class regex is a full match, so
# GD checks begins_with on each prefix with its trailing dot.
# The .js leg is an else-if on the main-match leg, so it runs
# whenever the main leg did not return -- GD mirrors the
# if/elif shape exactly. The try/catch(Throwable ignored){}
# is not modeled: no frame operation throws. First of the two
# CrashHandler methods in this slice (CrashHandler.java:120),
# after the NetworkIO function at the end of the file.
# LIVE CONSEQUENCE: DORMANT live today.
# getModCause() is only called from the crash path
# (CrashHandler.handle, unported) -- no caller reads the new
# function today -> live behavior does NOT change.
# No gameplay change: one pure function + register +
# test + proof only. NO driver tick call site.
static func source_crash_handler_get_mod_cause_state(mods_present: bool, stack_trace: Array, mods: Array) -> Dictionary:
	if not mods_present:
		return {"mod": null}
	for element in stack_trace:
		var entry: Dictionary = element if element is Dictionary else {}
		var element_class_name: String = str(entry.get("class_name", ""))
		if not _crash_handler_is_system_class(element_class_name):
			for mod in mods:
				var mod_entry: Dictionary = mod if mod is Dictionary else {}
				var main: Variant = mod_entry.get("main", null)
				var file_name: Variant = entry.get("file_name", null)
				if main != null and source_crash_handler_get_matches_state(str(main), element_class_name).get("matches", 0) > 0:
					return {"mod": mod_entry.get("name", null)}
				elif file_name != null and str(file_name).ends_with(".js") and str(file_name).begins_with(str(mod_entry.get("name", "")) + "/"):
					return {"mod": mod_entry.get("name", null)}
	return {"mod": null}

# CrashHandler.getMatches(String, String) (N2661, CrashHandler.java:139-151):
#     private static int getMatches(String name1, String name2){
#         String[] arr1 = name1.split("\\."), arr2 = name2.split("\\.");
#         int matches = 0;
#         for(int i = 0; i < Math.min(arr1.length, arr2.length); i++){
#             if(!arr1[i].equals(arr2[i])){
#                 return i;
#             }else if(!arr1[i].matches("net|org|com|io")){
#                 matches ++;
#             }
#         }
#         return matches;
#     }
# Frame: the two dotted names arrive precomputed. Java
# String.split drops trailing empty segments, but a trailing
# dot never changes the result (the loop bound is the shorter
# length and the empty segment only sits at or past it), so GD
# splits plainly -- except the both-empty pair, where Java's
# split is [""] (length 1) and scores 1 while a plain GD split
# scores 0: GD pins the Java result directly.
# `String.matches("net|org|com|io")` is a FULL match, so GD
# checks segment equality against the four words. Second of
# the two CrashHandler methods (CrashHandler.java:139), after
# getModCause in Java order.
# LIVE CONSEQUENCE: DORMANT live today.
# getMatches() is only called from getModCause (same slice) --
# no other caller reads the new function today -> live behavior
# does NOT change. No gameplay change: one pure function +
# register + test + proof only. NO driver tick call site.
static func source_crash_handler_get_matches_state(name1: String, name2: String) -> Dictionary:
	if name1.is_empty() and name2.is_empty():
		return {"matches": 1}
	var arr1: PackedStringArray = name1.split(".")
	var arr2: PackedStringArray = name2.split(".")
	var matches: int = 0
	var limit: int = mini(arr1.size(), arr2.size())
	for i in limit:
		if arr1[i] != arr2[i]:
			return {"matches": i}
		elif arr1[i] != "net" and arr1[i] != "org" and arr1[i] != "com" and arr1[i] != "io":
			matches += 1
	return {"matches": matches}

# CrashHandler.writeException (N2907, CrashHandler.java:153-158):
# descriptor frame. The stack-trace text is the printStackTrace
# output descriptor; both writers are ops only with no explicit
# close or flush. A null exception throws after both writers
# exist. After getMatches in Java order.
static func source_crash_handler_write_exception_state(exception_present: bool, stack_trace_text: String) -> Dictionary:
	var ops: Array = [["string_writer"], ["print_writer"], ["print_stack_trace"]]
	if exception_present != true:
		return {"text": null, "threw": true, "ops": ops}
	return {"text": stack_trace_text, "threw": false, "ops": ops}


static func _crash_handler_java_parse_int(value: Variant) -> Dictionary:
	if value == null or not (value is String) or value.is_empty():
		return {"ok": false, "value": 0}
	var text: String = value
	var index := 0
	var negative := false
	if text[0] == "-" or text[0] == "+":
		negative = text[0] == "-"
		index = 1
		if text.length() == 1:
			return {"ok": false, "value": 0}
	var limit := 2147483648 if negative else 2147483647
	var accumulated := 0
	while index < text.length():
		var code := text.unicode_at(index)
		if code < 48 or code > 57:
			return {"ok": false, "value": 0}
		accumulated = accumulated * 10 + (code - 48)
		if accumulated > limit:
			return {"ok": false, "value": 0}
		index += 1
	return {"ok": true, "value": -accumulated if negative else accumulated}


static func _crash_handler_arc_parse_int(value: Variant) -> int:
	var parsed := _crash_handler_java_parse_int(value)
	if parsed.get("ok") != true:
		return -2147483648
	return parsed.get("value")


static func _crash_handler_is_system_class(element_class_name: String) -> bool:
	return element_class_name.begins_with("mindustry.") or element_class_name.begins_with("arc.") or element_class_name.begins_with("java.") or element_class_name.begins_with("javax.") or element_class_name.begins_with("sun.") or element_class_name.begins_with("jdk.")

# Net handler registries + NetClient state delegates
# (N2691, batch C8-43 slice 1/5, C8-33 SLOT-A4, Tier A,
# CANONICAL-ONLY). NetClient family first in Java order
# (handler registries 199-213, then the static state
# delegates 429/447/452), then NetServer handler
# registries (544-562). Handlers are registered only,
# never invoked. The registry getters keep the Java
# get-or-create side effect: a missing type is inserted
# with an empty list and the stored list itself is
# returned. NetServer has no logic-data getter in this
# slice. clearObjectives clears the objectives contents
# in place, mirroring MapObjectives.clear().

# NetClient.addPacketHandler(String, Cons<String>) (NetClient.java):
# public void addPacketHandler(String type, Cons<String> handler){
# customPacketHandlers.get(type, Seq::new).add(handler);
# Frame: custom_packet_handlers Dictionary frame type -> Array[handler_token]; get-or-create then append; handler registered only, never invoked; input Dictionary and its lists never mutated.
static func source_net_client_add_packet_handler_state(custom_packet_handlers: Dictionary, type: String, handler: Variant) -> Dictionary:
	var result: Dictionary = custom_packet_handlers.duplicate()
	var handlers: Array = result.get(type, []).duplicate()
	handlers.append(handler)
	result[type] = handlers
	return {"custom_packet_handlers": result}

# NetClient.getPacketHandlers(String) (NetClient.java):
# public Seq<Cons<String>> getPacketHandlers(String type){
# return customPacketHandlers.get(type, Seq::new);
# Frame: custom_packet_handlers Dictionary frame type -> Array[handler_token]; getter get-or-create side effect inserts an empty list for a missing type and returns the stored list itself (identity pinned); input Dictionary never mutated.
static func source_net_client_get_packet_handlers_state(custom_packet_handlers: Dictionary, type: String) -> Dictionary:
	var result: Dictionary = custom_packet_handlers.duplicate()
	if not result.has(type):
		result[type] = []
	return {"custom_packet_handlers": result, "handlers": result[type]}

# NetClient.addBinaryPacketHandler(String, Cons<byte[]>) (NetClient.java):
# public void addBinaryPacketHandler(String type, Cons<byte[]> handler){
# customBinaryPacketHandlers.get(type, Seq::new).add(handler);
# Frame: custom_binary_packet_handlers Dictionary frame type -> Array[handler_token]; get-or-create then append; handler registered only, never invoked; input Dictionary and its lists never mutated.
static func source_net_client_add_binary_packet_handler_state(custom_binary_packet_handlers: Dictionary, type: String, handler: Variant) -> Dictionary:
	var result: Dictionary = custom_binary_packet_handlers.duplicate()
	var handlers: Array = result.get(type, []).duplicate()
	handlers.append(handler)
	result[type] = handlers
	return {"custom_binary_packet_handlers": result}

# NetClient.getBinaryPacketHandlers(String) (NetClient.java):
# public Seq<Cons<byte[]>> getBinaryPacketHandlers(String type){
# return customBinaryPacketHandlers.get(type, Seq::new);
# Frame: custom_binary_packet_handlers Dictionary frame type -> Array[handler_token]; getter get-or-create side effect inserts an empty list for a missing type and returns the stored list itself (identity pinned); input Dictionary never mutated.
static func source_net_client_get_binary_packet_handlers_state(custom_binary_packet_handlers: Dictionary, type: String) -> Dictionary:
	var result: Dictionary = custom_binary_packet_handlers.duplicate()
	if not result.has(type):
		result[type] = []
	return {"custom_binary_packet_handlers": result, "handlers": result[type]}

# NetClient packet/effect/sound delegates (N2732,
# batch C8-51 slice 2/5, research C8-36 SLOT-A1,
# Tier A, CANONICAL-ONLY), inserted after the
# handler registries (199-213) and before
# setRules (429), in Java order 216-391.
# Frame: handler-list descriptor (visited order,
# callbacks never invoked), effect/sound
# descriptor with the clamp bounds computed in
# GD, headless/null flags precomputed, ping as a
# Call descriptor, pingResponse elapsed
# precomputed. Float arguments narrow to
# float32 like the Java float parameters.

static func _net_client_f32(value: float) -> float:
	return PackedFloat32Array([value])[0]


# arc Mathf.clamp(value, 0, max) is
# Math.max(Math.min(value, max), 0): NaN
# propagates, and a zero result is +0.0.
static func _net_client_clamp(value: float, max_value: float) -> float:
	if is_nan(value):
		return _net_client_f32(value)
	var result: float = maxf(minf(_net_client_f32(value), max_value), 0.0)
	if result == 0.0:
		result = absf(result)
	return _net_client_f32(result)


# NetClient.clientBinaryPacketReliable(String,
# byte[]) (NetClient.java:216-223, N2732):
# Frame: binary handler registry Dictionary;
# get without a supplier, so a missing type is
# a no-op and inserts nothing (unlike the
# registry getters above). Visited handler
# tokens in iteration order, contents by
# identity, callbacks never invoked.
static func source_net_client_client_binary_packet_reliable_state(custom_binary_packet_handlers: Dictionary, type: String, contents: Variant) -> Dictionary:
	var handlers: Variant = custom_binary_packet_handlers.get(type)
	if handlers == null:
		return {"visited": [], "handlers_found": false, "contents": contents}
	return {"visited": handlers.duplicate(), "handlers_found": true, "contents": contents}


# NetClient.clientBinaryPacketUnreliable(String,
# byte[]) (NetClient.java:226-228, N2732):
# Pure delegate to the reliable sibling above.
static func source_net_client_client_binary_packet_unreliable_state(custom_binary_packet_handlers: Dictionary, type: String, contents: Variant) -> Dictionary:
	return source_net_client_client_binary_packet_reliable_state(custom_binary_packet_handlers, type, contents)


# NetClient.clientPacketReliable(String, String)
# (NetClient.java:231-238, N2732):
# Frame: string handler registry Dictionary;
# same get-without-supplier no-op on a missing
# type as the binary variant.
static func source_net_client_client_packet_reliable_state(custom_packet_handlers: Dictionary, type: String, contents: Variant) -> Dictionary:
	var handlers: Variant = custom_packet_handlers.get(type)
	if handlers == null:
		return {"visited": [], "handlers_found": false, "contents": contents}
	return {"visited": handlers.duplicate(), "handlers_found": true, "contents": contents}


# NetClient.clientPacketUnreliable(String,
# String) (NetClient.java:241-243, N2732):
# Pure delegate to the reliable sibling above.
static func source_net_client_client_packet_unreliable_state(custom_packet_handlers: Dictionary, type: String, contents: Variant) -> Dictionary:
	return source_net_client_client_packet_reliable_state(custom_packet_handlers, type, contents)


# NetClient.playMusic(String, boolean)
# (NetClient.java:246-252, N2755): headless
# flag and findMusic result precomputed; the
# null-name/headless guard returns before the
# find, and a null found music still plays
# (stop music).
static func source_net_client_play_music_state(music_name: Variant, interrupt: bool, headless: bool, music: Variant) -> Dictionary:
	if music_name == null or headless:
		return {"guarded": true, "find_called": false, "music": null, "interrupt": interrupt, "ops": []}
	return {"guarded": false, "find_called": true, "music": music, "interrupt": interrupt, "ops": [["play_music", music, interrupt]]}


# NetClient.sound(Sound, float, float, float)
# (NetClient.java:255-259, N2732):
# Frame: sound token or null, headless and
# sfx_volume precomputed. Guard returns before
# any clamp, so a guarded descriptor keeps the
# raw volume/pitch. Played volume is clamp
# [0, 8] times sfx_volume, pitch clamp [0, 20],
# pan unclamped, loop/protect both false.
static func source_net_client_sound_state(sound: Variant, volume: float, pitch: float, pan: float, headless: bool, sfx_volume: float) -> Dictionary:
	if sound == null or headless:
		return {"played": false, "sound": sound, "volume": _net_client_f32(volume), "pitch": _net_client_f32(pitch), "pan": _net_client_f32(pan), "loop": false, "protect": false}
	var played_volume: float = _net_client_f32(_net_client_clamp(volume, 8.0) * _net_client_f32(sfx_volume))
	return {"played": true, "sound": sound, "volume": played_volume, "pitch": _net_client_clamp(pitch, 20.0), "pan": _net_client_f32(pan), "loop": false, "protect": false}


# NetClient.soundAt(Sound, float, float, float,
# float) (NetClient.java:262-266, N2732):
# Same guard as sound; volume clamp is [0, 4]
# here, pitch clamp [0, 20], and the at call
# takes pitch before volume.
static func source_net_client_sound_at_state(sound: Variant, x: float, y: float, volume: float, pitch: float, headless: bool) -> Dictionary:
	if sound == null or headless:
		return {"played": false, "sound": sound, "x": _net_client_f32(x), "y": _net_client_f32(y), "pitch": _net_client_f32(pitch), "volume": _net_client_f32(volume)}
	return {"played": true, "sound": sound, "x": _net_client_f32(x), "y": _net_client_f32(y), "pitch": _net_client_clamp(pitch, 20.0), "volume": _net_client_clamp(volume, 4.0)}


# NetClient.effect(Effect, float, float, float,
# Color) (NetClient.java:269-273, N2732):
# Null guard only -- unlike sound there is no
# headless check. Color token by identity.
static func source_net_client_effect_state(effect: Variant, x: float, y: float, rotation: float, color: Variant) -> Dictionary:
	if effect == null:
		return {"fired": false, "effect": effect, "x": _net_client_f32(x), "y": _net_client_f32(y), "rotation": _net_client_f32(rotation), "color": color}
	return {"fired": true, "effect": effect, "x": _net_client_f32(x), "y": _net_client_f32(y), "rotation": _net_client_f32(rotation), "color": color}


# NetClient.effect(Effect, float, float, float,
# Color, Object) (NetClient.java:276-280,
# N2732): data overload of the effect above;
# null data still fires, data by identity.
static func source_net_client_effect_data_state(effect: Variant, x: float, y: float, rotation: float, color: Variant, data: Variant) -> Dictionary:
	if effect == null:
		return {"fired": false, "effect": effect, "x": _net_client_f32(x), "y": _net_client_f32(y), "rotation": _net_client_f32(rotation), "color": color, "data": data}
	return {"fired": true, "effect": effect, "x": _net_client_f32(x), "y": _net_client_f32(y), "rotation": _net_client_f32(rotation), "color": color, "data": data}


# NetClient.effectReliable(Effect, float, float,
# float, Color) (NetClient.java:283-285,
# N2732): pure delegate to the effect sibling.
static func source_net_client_effect_reliable_state(effect: Variant, x: float, y: float, rotation: float, color: Variant) -> Dictionary:
	return source_net_client_effect_state(effect, x, y, rotation, color)


# NetClient.sendMessage(String, String, Player)
# (NetClient.java:288-301, N2755): ui-present
# flag precomputed; chat add + uiChat sound
# first, then the sender leg (lastText, fade
# 1f, chat event) only when sender and
# unformatted are both non-null.
static func source_net_client_send_message_sender_state(message: Variant, unformatted: Variant, player: Variant, ui_present: bool) -> Dictionary:
	var ops: Array = []
	if ui_present:
		ops.append(["add_message", message])
		ops.append(["ui_chat_sound"])
	if player != null and unformatted != null:
		ops.append(["last_text", player, unformatted])
		ops.append(["text_fade_time", player, 1.0])
		ops.append(["player_chat_event", player, unformatted])
	return {"ops": ops, "message": message, "unformatted": unformatted, "player": player}


# NetClient.sendMessage(String)
# (NetClient.java:305-310, N2755): no-sender
# overload; chat add + uiChat sound only.
static func source_net_client_send_message_state(message: Variant, ui_present: bool) -> Dictionary:
	var ops: Array = []
	if ui_present:
		ops.append(["add_message", message])
		ops.append(["ui_chat_sound"])
	return {"ops": ops, "message": message}


# NetClient.sendChatMessage(Player, String) (N2777): Frame:
# player descriptor {present, con_present, connect_age_ms,
# has_connected, is_added, chat_rate_allow, address,
# plain_name} plus message/max/command-
# prefix/log/response/filtered/formatted/invalid
# descriptors; young-unregistered return, spam
# kick+blacklistDos, null return, over-limit
# ValidateException verbatim, newline strip in GD,
# PlayerChatEvent, command log, handleMessage, noCommand
# filter/suppress/headless send/log/Call.sendMessage, else
# invalid handler text.
static func source_net_client_send_chat_message_state(player: Dictionary, message: Variant, net_server: bool, max_text_length: int, command_prefix: String, log_commands: bool, response_type: String, filtered_message: Variant, headless: bool, formatted_message: String, invalid_text: Variant) -> Dictionary:
	var ops: Array = []
	var present: bool = player.get("present", false)
	var con: bool = player.get("con_present", false)
	if net_server and present and con and (player.get("connect_age_ms", 0) < 500 or not player.get("has_connected", false) or not player.get("is_added", false)):
		return {"ops": ops, "message": message, "throws": false, "error": null}
	if present and con and not player.get("chat_rate_allow", true):
		ops.append(["kick", "kick"])
		ops.append(["blacklist_dos", player.get("address", "")])
		return {"ops": ops, "message": message, "throws": false, "error": null}
	if message == null:
		return {"ops": ops, "message": null, "throws": false, "error": null}
	var text: String = message
	if text.length() > max_text_length:
		return {"ops": ops, "message": text, "throws": true, "error": "Player has sent a message above the text limit."}
	text = text.replace("\n", "")
	ops.append(["fire_player_chat_event", player.get("plain_name", ""), text])
	if text.begins_with(command_prefix) and log_commands:
		ops.append(["log_info", "<&fi@: @&fr>", "&lk" + str(player.get("plain_name", "")), "&lw" + text])
	ops.append(["handle_message", text])
	if response_type == "noCommand":
		ops.append(["filter_message", text])
		if filtered_message == null:
			return {"ops": ops, "message": null, "throws": false, "error": null}
		text = filtered_message
		if not headless:
			ops.append(["send_message", formatted_message, text])
		ops.append(["log_info", "&fi@: @", "&lc" + str(player.get("plain_name", "")), "&lw" + text])
		ops.append(["call_send_message", formatted_message, text])
	else:
		if response_type != "valid":
			ops.append(["invalid_handler"])
			if invalid_text != null:
				ops.append(["player_send_message", invalid_text])
	return {"ops": ops, "message": text, "throws": false, "error": null}


# NetClient.connect(String, int)
# (NetClient.java:375-381, N2755): steam flag
# precomputed; the steam prefix guard runs in
# GD (null ip throws only when not steam),
# then disconnectQuietly sibling delegate,
# logic reset and join connect descriptors.
static func source_net_client_connect_state(state: Dictionary, steam: bool, ip: Variant, port: int) -> Dictionary:
	if not steam:
		if ip == null:
			return {"throws": true, "guarded": false, "ops": [], "state": state, "ip": ip, "port": port}
		if ip.begins_with("steam:") or ip.begins_with("steamserver:"):
			return {"throws": false, "guarded": true, "ops": [], "state": state, "ip": ip, "port": port}
	source_net_client_disconnect_quietly_state(state)
	return {"throws": false, "guarded": false, "ops": [["disconnect_quietly"], ["logic_reset"], ["join_connect", ip, port]], "state": state, "ip": ip, "port": port}


# NetClient.ping(Player, long)
# (NetClient.java:384-386, N2732):
# Frame: player descriptor Dictionary with a
# con token. Java dereferences player.con, so
# a null player throws and no call fires; a
# missing con is the null connection field.
static func source_net_client_ping_state(player: Variant, time: int) -> Dictionary:
	if player == null:
		return {"throws": true, "connection": null, "time": time}
	return {"throws": false, "connection": player.get("con"), "time": time}


# NetClient.pingResponse(long)
# (NetClient.java:389-391, N2732):
# Frame: state mutated in place, elapsed
# millis precomputed (negative when the
# timestamp lies in the future).
static func source_net_client_ping_response_state(state: Dictionary, elapsed: int) -> Dictionary:
	state["ping"] = elapsed
	return {"state": state, "ping": state["ping"]}


# NetClient.traceInfo(Player, TraceInfo)
# (NetClient.java:394-398, N2755): null player
# guard; traces show descriptor otherwise.
static func source_net_client_trace_info_state(player: Variant, info: Variant) -> Dictionary:
	var ops: Array = []
	if player != null:
		ops.append(["traces_show", player, info])
	return {"ops": ops, "player": player, "info": info}


# NetClient.kick(KickReason) (N2777): Frame: reason
# descriptor {is_server_restarting, quiet, extra_text,
# reason_text}; disconnectQuietly + logic.reset always,
# serverRestarting reconnects and returns before loadfrag
# hide, non-quiet showText extra vs @disconnect, then
# loadfrag hide. Distinct from kick(String) N2755.
static func source_net_client_kick_state(reason: Dictionary) -> Dictionary:
	var ops: Array = [["disconnect_quietly"], ["logic_reset"]]
	if reason.get("is_server_restarting", false):
		ops.append(["join_reconnect"])
		return {"ops": ops, "reconnect": true, "shown": false}
	var shown := false
	if not reason.get("quiet", false):
		shown = true
		if reason.get("extra_text") != null:
			ops.append(["show_text", reason.get("reason_text", ""), reason.get("extra_text")])
		else:
			ops.append(["show_text", "@disconnect", reason.get("reason_text", "")])
	ops.append(["loadfrag_hide"])
	return {"ops": ops, "reconnect": false, "shown": shown}


# NetClient.kick(String)
# (NetClient.java:421-426, N2755):
# disconnectQuietly sibling delegate, logic
# reset, showText disconnect key with
# Align.left (1 << 3 = 8), loadfrag hide.
static func source_net_client_kick_reason_state(state: Dictionary, reason: Variant) -> Dictionary:
	source_net_client_disconnect_quietly_state(state)
	return {"ops": [["disconnect_quietly"], ["logic_reset"], ["show_text", "@disconnect", reason, 8], ["loadfrag_hide"]], "state": state, "reason": reason}


# NetClient.setRules(Rules) (NetClient.java):
# public static void setRules(Rules rules){
# state.rules = rules;
# Frame: state Dictionary frame; state.rules assigned the given Rules token by identity, nothing else touched; input never mutated.
static func source_net_client_set_rules_state(state: Dictionary, rules: Variant) -> Dictionary:
	var result: Dictionary = state.duplicate()
	result["rules"] = rules
	return {"state": result}

# NetClient.setRule(String, String)
# (NetClient.java:434-443, N2764): descriptor
# ops in Java order; parse throw stops before
# add_child completes, read_field throw keeps all
# attempts; either logs verbatim message + error.
static func source_net_client_set_rule_state(rule: String, json_data: String, error_stage: String, error: Variant) -> Dictionary:
	var ops: Array = [["tmp_child_null"]]
	if error_stage == "parse":
		ops.append(["log_err", "Failed to read rule", error])
		return {"ops": ops, "logged": true, "rule": rule, "error": error}
	ops.append(["tmp_add_child", rule, json_data])
	ops.append(["read_field", rule])
	if error_stage == "read_field":
		ops.append(["log_err", "Failed to read rule", error])
		return {"ops": ops, "logged": true, "rule": rule, "error": error}
	return {"ops": ops, "logged": false, "rule": rule, "error": null}

# NetClient.setObjectives(MapObjectives) (NetClient.java):
# public static void setObjectives(MapObjectives executor){
# state.rules.objectives = executor;
# Frame: rules Dictionary frame (state.rules); objectives assigned the given MapObjectives token by identity, nothing else touched; input never mutated.
static func source_net_client_set_objectives_state(rules: Dictionary, executor: Variant) -> Dictionary:
	var result: Dictionary = rules.duplicate()
	result["objectives"] = executor
	return {"rules": result}

# NetClient.clearObjectives() (NetClient.java):
# public static void clearObjectives(){
# state.rules.objectives.clear();
# Frame: objectives contents Array frame (state.rules.objectives.all); cleared IN PLACE like Java MapObjectives.clear(), same Array identity returned and aliases observe the clear.
static func source_net_client_clear_objectives_state(objectives: Array) -> Dictionary:
	objectives.clear()
	return {"objectives": objectives}

# NetClient.completeObjective(int) (NetClient.java:457-462, N2700):
# Frame: objectives token Array (state.rules.objectives.all);
# MapObjectives.get bounds-checks, so out-of-bounds and null
# entries never call done(); done() is the done_called flag,
# objective script logic is not run.
static func source_net_client_complete_objective_state(objectives: Array, index: int) -> Dictionary:
	var objective: Variant = null
	if index >= 0 and index < objectives.size():
		objective = objectives[index]
	return {"done_called": objective != null, "objective": objective}

# NetClient.worldDataBegin()
# (NetClient.java:465-480, N2764): removed ids
# cleared in place; descriptor ops in Java order;
# button action hides then disconnects quietly.
static func source_net_client_world_data_begin_state(removed_ids: Array, connecting: bool) -> Dictionary:
	removed_ids.clear()
	var ops: Array = [["groups_clear"], ["removed_clear"], ["logic_reset"], ["connecting", true], ["set_client_loaded", false], ["loadfrag_show", "@connecting.establish"], ["loadfrag_set_button"]]
	return {"removed_ids": removed_ids, "connecting": true, "ops": ops, "button_action": ["loadfrag_hide", "disconnect_quietly"]}

# NetClient.setPosition(float, float)
# (NetClient.java:483-487, N2755): dead flag
# and unit token precomputed; unit set before
# player set, coordinates float32.
static func source_net_client_set_position_state(player_dead: bool, player: Variant, unit: Variant, x: float, y: float) -> Dictionary:
	var fx: float = _net_client_f32(x)
	var fy: float = _net_client_f32(y)
	var ops: Array = []
	if not player_dead:
		ops.append(["unit_set", unit, fx, fy])
		ops.append(["player_set", player, fx, fy])
	return {"ops": ops, "player": player, "unit": unit, "x": fx, "y": fy}


# NetClient.setCameraPosition(float, float)
# (NetClient.java:490-494, N2755): null camera
# guard; position set descriptor otherwise,
# coordinates float32.
static func source_net_client_set_camera_position_state(camera: Variant, x: float, y: float) -> Dictionary:
	var fx: float = _net_client_f32(x)
	var fy: float = _net_client_f32(y)
	var ops: Array = []
	if camera != null:
		ops.append(["camera_position_set", camera, fx, fy])
	return {"ops": ops, "camera": camera, "x": fx, "y": fy}


# NetClient.playerDisconnect(int) (NetClient.java:497-502, N2700):
# Frame: state Dictionary or null (the netClient null check);
# addRemovedEntity runs only when state is present, while the
# Groups.player removal is always attempted and no-ops when the
# id is absent.
static func source_net_client_player_disconnect_state(state: Variant, player_ids: Array, playerid: int) -> Dictionary:
	var removed_ids: Array = []
	if state != null:
		removed_ids = source_net_client_add_removed_entity_state(state, playerid).get("removed_ids")
	var player_removed: bool = player_ids.has(playerid)
	if player_removed:
		player_ids.erase(playerid)
	return {"state": state, "removed_ids": removed_ids, "player_ids": player_ids, "player_removed": player_removed}

# NetClient.readSyncEntity(DataInputStream,Reads)
# (NetClient.java:504-538, N2814): stream/entity
# descriptor frame; id/type reads, found entity,
# mapped entity and read error precomputed, GD
# decides add/created and op order. Player-self
# leg adds unconditionally; created leg adds only
# when the id is not in the removed set.
static func source_net_client_read_sync_entity_state(id: int, type_id: int, entity: Variant, player_id: int, player: Variant, mapped_entity: Variant, removed_ids: Array, read_error: Variant) -> Dictionary:
	var eid: int = wrapi(id, -2147483648, 2147483648)
	var ops: Array = [["read_int"], ["read_byte"], ["get_by_id", eid]]
	var add: bool = false
	var created: bool = false
	var current: Variant = entity
	if current == null and eid == player_id:
		current = player
		add = true
	if current == null:
		ops.append(["map_entity", wrapi(type_id, -128, 128) & 0xFF])
		current = mapped_entity
		ops.append(["set_id", current, eid])
		created = true
		if not removed_ids.has(eid):
			add = true
	ops.append(["read_sync", current])
	if read_error != null:
		return {"ops": ops, "entity": current, "add": add, "created": created, "removed_ids": removed_ids, "throws": true, "error": read_error}
	if created:
		ops.append(["snap_sync", current])
	if add:
		ops.append(["add", current])
		ops.append(["add_removed_entity", eid])
		if not removed_ids.has(eid):
			removed_ids.append(eid)
	return {"ops": ops, "entity": current, "add": add, "created": created, "removed_ids": removed_ids, "throws": false, "error": null}

# NetClient.entitySnapshot(short,byte[])
# (NetClient.java:541-555, N2814): timestamp set
# before the loop even when amount narrows to a
# non-positive short; a read error stops the loop
# and is caught with the exact log message.
static func source_net_client_entity_snapshot_state(amount: int, data: PackedByteArray, now_millis: int, entities: Array, error_at: int, error: Variant) -> Dictionary:
	var ops: Array = [["set_last_snapshot_timestamp", now_millis], ["set_bytes", data]]
	var count: int = wrapi(amount, -32768, 32768)
	var read_count: int = 0
	var caught: bool = false
	for j in range(count):
		if j == error_at:
			ops.append(["log_err", "Error reading entity snapshot", error])
			caught = true
			break
		ops.append(["read_sync_entity", entities[j] if j < entities.size() else null])
		read_count += 1
	return {"ops": ops, "last_snapshot_timestamp": now_millis, "read_count": read_count, "caught": caught}

# NetClient.hiddenSnapshot(IntSeq)
# (NetClient.java:558-566, N2755): found
# entities precomputed parallel to ids; walk
# in visited order, skip null misses,
# duplicates kept.
static func source_net_client_hidden_snapshot_state(ids: Array, entities: Array) -> Dictionary:
	var ops: Array = []
	var visited_ids: Array = []
	var handled_ids: Array = []
	for i in range(ids.size()):
		var id: Variant = ids[i]
		visited_ids.append(id)
		var entity: Variant = entities[i] if i < entities.size() else null
		if entity != null:
			ops.append(["handle_sync_hidden", entity, id])
			handled_ids.append(id)
	return {"ops": ops, "visited_ids": visited_ids, "handled_ids": handled_ids}


# NetClient.blockSnapshot(short,byte[])
# (NetClient.java:569-592, N2814): missing tile or
# build and block-id mismatch both break (never
# skip-continue); the catch logs the bare error.
static func source_net_client_block_snapshot_state(amount: int, data: PackedByteArray, entries: Array, error_at: int, error: Variant) -> Dictionary:
	var ops: Array = [["set_bytes", data]]
	var count: int = wrapi(amount, -32768, 32768)
	var read_count: int = 0
	var broke: bool = false
	var caught: bool = false
	for i in range(count):
		if i == error_at:
			ops.append(["log_err", error])
			caught = true
			break
		var entry: Dictionary = entries[i] if i < entries.size() else {}
		var pos: int = wrapi(int(entry.get("pos", 0)), -2147483648, 2147483648)
		var block: int = wrapi(int(entry.get("block", 0)), -32768, 32768)
		ops.append(["read_int", pos])
		ops.append(["read_short", block])
		ops.append(["tile_lookup", pos])
		var tile: Variant = entry.get("tile")
		var build: Variant = entry.get("build")
		if tile == null or build == null:
			ops.append(["log_warn", "Missing entity at @. Skipping block snapshot.", tile])
			broke = true
			break
		if int(entry.get("build_block_id", 0)) != block:
			ops.append(["log_warn", "Block ID mismatch at @: @ != @. Skipping block snapshot.", tile, int(entry.get("build_block_id", 0)), block])
			broke = true
			break
		ops.append(["build_read_sync", build, int(entry.get("version", 0))])
		read_count += 1
	return {"ops": ops, "read_count": read_count, "broke": broke, "caught": caught}

# NetClient.stateSnapshot(...) (NetClient.java:
# 595-636, N2814): wave event only on a strict
# increase, then wave is overwritten anyway;
# menu skips the state set; tps is unsigned;
# rand seeds assigned directly (not F5 generate);
# empty cores still consume a throwaway read.
static func source_net_client_state_snapshot_state(state: Dictionary, wave_time: float, wave: int, enemies: int, paused: bool, game_over: bool, time_data: int, tps: int, rand0: int, rand1: int, core_data: PackedByteArray, teams: Array, read_error: Variant) -> Dictionary:
	var ops: Array = []
	if wave > int(state.get("wave", 0)):
		state["wave"] = wave
		ops.append(["fire_wave_event"])
	state["game_over"] = game_over
	state["wavetime"] = _net_client_f32(wave_time)
	state["wave"] = wave
	state["enemies"] = enemies
	if not bool(state.get("is_menu", false)):
		ops.append(["set_state", "paused" if paused else "playing"])
	state["server_tps"] = tps & 0xff
	ops.append(["set_rand_seed0", rand0])
	ops.append(["set_rand_seed1", rand1])
	ops.append(["update_net_seconds", time_data])
	ops.append(["set_bytes", core_data])
	if read_error != null:
		return {"ops": ops, "state": state, "throws": true, "error": read_error}
	ops.append(["read_unsigned_byte", teams.size()])
	for entry in teams:
		var team: int = int(entry.get("team", 0)) & 0xff
		ops.append(["read_unsigned_byte", team])
		if bool(entry.get("has_cores", false)):
			ops.append(["core_items_read", entry.get("core")])
		else:
			ops.append(["throwaway_item_module_read"])
	return {"ops": ops, "state": state, "throws": false, "error": null}

# NetClient.update() (NetClient.java:639-668,
# N2814): sync descriptor in the game leg;
# snapshot timeout is strict-greater and a zero
# timestamp never times out; connecting in game
# does nothing at all.
static func source_net_client_update_state(state: Dictionary, net_client: bool, is_game: bool, connecting: bool, now_millis: int, entity_snapshot_timeout: int, delta: float, data_timeout: float) -> Dictionary:
	var ops: Array = []
	if not net_client:
		return {"ops": ops, "state": state}
	if is_game:
		if not connecting:
			ops.append(["sync"])
			var last: int = int(state.get("last_snapshot_timestamp", 0))
			if last > 0 and now_millis - last > entity_snapshot_timeout:
				ops.append(["log_err", "Timed out after not received UDP snapshots."])
				state["quiet"] = true
				ops.append(["show_error_message", "@disconnect.snapshottimeout"])
				ops.append(["net_disconnect"])
				state["last_snapshot_timestamp"] = 0
	elif not connecting:
		ops.append(["net_disconnect"])
	else:
		var timeout_time: float = _net_client_f32(_net_client_f32(float(state.get("timeout_time", 0.0))) + _net_client_f32(delta))
		state["timeout_time"] = timeout_time
		if timeout_time > data_timeout:
			ops.append(["log_err", "Failed to load data!"])
			ops.append(["loadfrag_hide"])
			state["quiet"] = true
			ops.append(["show_error_message", "@disconnect.data"])
			ops.append(["net_disconnect"])
			state["timeout_time"] = 0.0
	return {"ops": ops, "state": state}

# NetClient.resetTimeout() (NetClient.java:671-673, N2700):
# Frame: state Dictionary mutated in place; timeout_time set to
# exactly 0 regardless of the prior value.
static func source_net_client_reset_timeout_state(state: Dictionary) -> Dictionary:
	state["timeout_time"] = 0.0
	return {"state": state, "timeout_time": state["timeout_time"]}

# NetClient.finishConnecting()
# (NetClient.java:683-692, N2755): state
# mutated in place, millis precomputed;
# descriptors in Java order, task delay 40f.
static func source_net_client_finish_connecting_state(state: Dictionary, now_millis: int) -> Dictionary:
	state["connecting"] = false
	state["last_snapshot_timestamp"] = now_millis
	var ops: Array = [["set_state_playing"], ["join_hide"], ["set_client_loaded", true], ["post_connect_confirm"], ["run_task", 40.0, "update_rpc"], ["post_loadfrag_hide"]]
	return {"state": state, "connecting": state["connecting"], "last_snapshot_timestamp": state["last_snapshot_timestamp"], "ops": ops}


# NetClient.reset() (NetClient.java:694-706,
# N2755): state mutated in place, removed ids
# cleared in place; every field back to its
# Java literal, descriptors in Java order.
static func source_net_client_reset_state(state: Dictionary) -> Dictionary:
	var removed_ids: Array = state.get("removed_ids", [])
	removed_ids.clear()
	state["removed_ids"] = removed_ids
	state["timeout_time"] = 0.0
	state["connecting"] = true
	state["quiet_reset"] = false
	state["quiet"] = false
	state["last_sent"] = 0
	state["last_snapshot_timestamp"] = 0
	var ops: Array = [["set_client_loaded", false], ["groups_clear"], ["chatfrag_clear_messages"]]
	return {"state": state, "ops": ops, "removed_ids": removed_ids}


# NetClient.beginConnecting() (NetClient.java:708-710, N2700):
# Frame: state Dictionary mutated in place; connecting set true,
# quiet/timeout untouched (unlike the private reset()).
static func source_net_client_begin_connecting_state(state: Dictionary) -> Dictionary:
	state["connecting"] = true
	return {"state": state, "connecting": state["connecting"]}

# NetClient.disconnectQuietly() (NetClient.java:713-717,
# N2730): Frame: state mutated in place;
# net.disconnect as descriptor flag. Between
# beginConnecting (708) and disconnectNoReset (720).
static func source_net_client_disconnect_quietly_state(state: Dictionary) -> Dictionary:
	state["quiet"] = true
	state["connecting"] = false
	return {"state": state, "quiet": state["quiet"], "connecting": state["connecting"], "net_disconnect": true}

# NetClient.disconnectNoReset() (NetClient.java:720-724,
# N2730): Frame: state mutated in place;
# connecting untouched. Before setQuiet (726).
static func source_net_client_disconnect_no_reset_state(state: Dictionary) -> Dictionary:
	state["quiet"] = true
	state["quiet_reset"] = true
	return {"state": state, "quiet": state["quiet"], "quiet_reset": state["quiet_reset"], "net_disconnect": true}

# NetClient.setQuiet() (NetClient.java:726-728, N2700):
# Frame: state Dictionary mutated in place; quiet set true only,
# connecting is not cleared (unlike disconnectQuietly()).
static func source_net_client_set_quiet_state(state: Dictionary) -> Dictionary:
	state["quiet"] = true
	return {"state": state, "quiet": state["quiet"]}

# NetClient.clearRemovedEntity(int) (NetClient.java:730-732, N2700):
# Frame: state Dictionary mutated in place; removed is an arc
# IntSet modeled as an Array of unique ids, removing an absent
# id is a no-op.
static func source_net_client_clear_removed_entity_state(state: Dictionary, id: int) -> Dictionary:
	var removed_ids: Array = state.get("removed_ids", [])
	removed_ids.erase(id)
	state["removed_ids"] = removed_ids
	return {"state": state, "removed_ids": removed_ids}

# NetClient.addRemovedEntity(int) (NetClient.java:734-736, N2700):
# Frame: state Dictionary mutated in place; removed is an arc
# IntSet modeled as an Array of unique ids, adding a present id
# keeps one copy (set semantics).
static func source_net_client_add_removed_entity_state(state: Dictionary, id: int) -> Dictionary:
	var removed_ids: Array = state.get("removed_ids", [])
	if not removed_ids.has(id):
		removed_ids.append(id)
	state["removed_ids"] = removed_ids
	return {"state": state, "removed_ids": removed_ids}

# NetClient.sync() (NetClient.java:742-800,
# N2814): lastSent post-increments during arg
# evaluation, so it rises even when a missing
# unit dereferences; plan group pre-increments;
# plans truncate before the empty check and
# chunk at 75 (900/12), size 75 included.
static func source_net_client_sync_state(state: Dictionary, player: Dictionary, unit: Variant, camera: Dictionary, plans: Array, player_sync_poll: bool, ping_poll: bool, plan_sync_poll: bool, now_millis: int, max_player_preview_plans: int) -> Dictionary:
	var ops: Array = []
	if player_sync_poll:
		var dead: bool = bool(player.get("dead", false))
		var sent: int = int(state.get("last_sent", 0))
		state["last_sent"] = sent + 1
		var uid: int = -1 if dead or unit == null else int(unit.get("id", 0))
		if not dead and unit == null:
			return {"ops": ops, "state": state, "throws": true, "error": "NullPointerException"}
		var px: float = _net_client_f32(float(player.get("x", 0.0)) if dead else float(unit.get("x", 0.0)))
		var py: float = _net_client_f32(float(player.get("y", 0.0)) if dead else float(unit.get("y", 0.0)))
		var aim_x: float = 0.0 if dead else _net_client_f32(float(unit.get("aim_x", 0.0)))
		var aim_y: float = 0.0 if dead else _net_client_f32(float(unit.get("aim_y", 0.0)))
		var rotation: float = 0.0 if unit == null else _net_client_f32(float(unit.get("rotation", 0.0)))
		var base_rotation: float = _net_client_f32(float(unit.get("base_rotation", 0.0))) if unit != null and bool(unit.get("is_mech", false)) else 0.0
		var vel_x: float = 0.0 if unit == null else _net_client_f32(float(unit.get("vel_x", 0.0)))
		var vel_y: float = 0.0 if unit == null else _net_client_f32(float(unit.get("vel_y", 0.0)))
		var mine_tile: Variant = null if dead else unit.get("mine_tile")
		var unit_plans: Variant = unit.get("plans") if bool(player.get("is_builder", false)) and unit != null else null
		ops.append(["client_snapshot", sent, uid, dead, px, py, aim_x, aim_y, rotation, base_rotation, vel_x, vel_y, mine_tile, bool(player.get("boosting", false)), bool(player.get("shooting", false)), bool(player.get("chat_shown", false)), bool(player.get("is_building", false)), player.get("selected_block"), int(player.get("selected_rotation", 0)), unit_plans, _net_client_f32(float(camera.get("x", 0.0))), _net_client_f32(float(camera.get("y", 0.0))), _net_client_f32(float(camera.get("width", 0.0))), _net_client_f32(float(camera.get("height", 0.0)))])
	if ping_poll:
		ops.append(["ping", now_millis])
	if plan_sync_poll:
		var group_id: int = int(state.get("last_preview_plan_group", 0)) + 1
		state["last_preview_plan_group"] = group_id
		var out_plans: Array = plans.duplicate()
		if out_plans.size() > max_player_preview_plans:
			out_plans.resize(maxi(max_player_preview_plans, 0))
		if out_plans.is_empty():
			ops.append(["client_plan_snapshot", group_id, null])
		elif out_plans.size() < 75:
			ops.append(["client_plan_snapshot", group_id, out_plans])
		else:
			var i: int = 0
			while i < out_plans.size():
				ops.append(["client_plan_snapshot", group_id, out_plans.slice(i, mini(i + 75, out_plans.size()))])
				i += 75
	return {"ops": ops, "state": state, "throws": false, "error": null}

# NetClient.getUsid(String) (N2777): Frame: ip slash-strip
# in GD (latter part), settings key usid-+ip built in GD,
# cached value returned as-is, else Rand 8-byte +
# Base64Coder descriptor result stored under the key and
# returned.
static func source_net_client_get_usid_state(ip: String, cached: Variant, generated: String) -> Dictionary:
	var addr := ip
	if addr.contains("/"):
		addr = addr.substr(addr.find("/") + 1)
	var key := "usid-" + addr
	if cached != null:
		return {"ops": [["settings_get_string", key]], "key": key, "usid": cached, "stored": false}
	return {"ops": [["settings_get_string", key], ["rand_next_bytes", 8], ["base64_encode"], ["settings_put", key, generated]], "key": key, "usid": generated, "stored": true}


# NetServer.addPacketHandler(String, Cons2<Player, String>) (NetServer.java):
# public void addPacketHandler(String type, Cons2<Player, String> handler){
# customPacketHandlers.get(type, Seq::new).add(handler);
# Frame: custom_packet_handlers Dictionary frame type -> Array[handler_token]; get-or-create then append; handler registered only, never invoked; input Dictionary and its lists never mutated.
static func source_net_server_add_packet_handler_state(custom_packet_handlers: Dictionary, type: String, handler: Variant) -> Dictionary:
	var result: Dictionary = custom_packet_handlers.duplicate()
	var handlers: Array = result.get(type, []).duplicate()
	handlers.append(handler)
	result[type] = handlers
	return {"custom_packet_handlers": result}

# NetServer.getPacketHandlers(String) (NetServer.java):
# public Seq<Cons2<Player, String>> getPacketHandlers(String type){
# return customPacketHandlers.get(type, Seq::new);
# Frame: custom_packet_handlers Dictionary frame type -> Array[handler_token]; getter get-or-create side effect inserts an empty list for a missing type and returns the stored list itself (identity pinned); input Dictionary never mutated.
static func source_net_server_get_packet_handlers_state(custom_packet_handlers: Dictionary, type: String) -> Dictionary:
	var result: Dictionary = custom_packet_handlers.duplicate()
	if not result.has(type):
		result[type] = []
	return {"custom_packet_handlers": result, "handlers": result[type]}

# NetServer.addBinaryPacketHandler(String, Cons2<Player, byte[]>) (NetServer.java):
# public void addBinaryPacketHandler(String type, Cons2<Player, byte[]> handler){
# customBinaryPacketHandlers.get(type, Seq::new).add(handler);
# Frame: custom_binary_packet_handlers Dictionary frame type -> Array[handler_token]; get-or-create then append; handler registered only, never invoked; input Dictionary and its lists never mutated.
static func source_net_server_add_binary_packet_handler_state(custom_binary_packet_handlers: Dictionary, type: String, handler: Variant) -> Dictionary:
	var result: Dictionary = custom_binary_packet_handlers.duplicate()
	var handlers: Array = result.get(type, []).duplicate()
	handlers.append(handler)
	result[type] = handlers
	return {"custom_binary_packet_handlers": result}

# NetServer.getBinaryPacketHandlers(String) (NetServer.java):
# public Seq<Cons2<Player, byte[]>> getBinaryPacketHandlers(String type){
# return customBinaryPacketHandlers.get(type, Seq::new);
# Frame: custom_binary_packet_handlers Dictionary frame type -> Array[handler_token]; getter get-or-create side effect inserts an empty list for a missing type and returns the stored list itself (identity pinned); input Dictionary never mutated.
static func source_net_server_get_binary_packet_handlers_state(custom_binary_packet_handlers: Dictionary, type: String) -> Dictionary:
	var result: Dictionary = custom_binary_packet_handlers.duplicate()
	if not result.has(type):
		result[type] = []
	return {"custom_binary_packet_handlers": result, "handlers": result[type]}

# NetServer.addLogicDataHandler(String, Cons2<Player, Object>) (NetServer.java):
# public void addLogicDataHandler(String type, Cons2<Player, Object> handler){
# logicClientDataHandlers.get(type, Seq::new).add(handler);
# Frame: logic_client_data_handlers Dictionary frame type -> Array[handler_token]; get-or-create then append; handler registered only, never invoked; input Dictionary and its lists never mutated.
static func source_net_server_add_logic_data_handler_state(logic_client_data_handlers: Dictionary, type: String, handler: Variant) -> Dictionary:
	var result: Dictionary = logic_client_data_handlers.duplicate()
	var handlers: Array = result.get(type, []).duplicate()
	handlers.append(handler)
	result[type] = handlers
	return {"logic_client_data_handlers": result}


# NetServer.onDisconnect(Player, String) (N2815,
# NetServer.java:564-590): entity descriptor --
# player fields precomputed in the Dictionary,
# descriptor ops in exact Java order. A null
# connection removes only (the unit check and the
# disconnected flag set are both skipped); an
# already-disconnected connection skips the leave
# event and message but still despawns a live
# core-spawned unit and removes. Frame confirmed
# by main thread at numbering 2026-12-16:
# entity/atlas descriptor.
static func source_net_server_on_disconnect_state(player: Dictionary, reason: String, show_connect_messages: bool) -> Dictionary:
	var ops: Array = []
	if not player.get("con_present", false):
		ops.append(["player_remove"])
		return {"ops": ops, "player": player, "message": null}
	var message: Variant = null
	if not player.get("has_disconnected", false):
		if player.get("has_connected", false):
			ops.append(["fire_event", "PlayerLeave"])
			if show_connect_messages:
				ops.append(["send_message", "[accent]" + str(player.get("name", "")) + "[accent] has disconnected."])
			ops.append(["player_disconnect", player.get("id", 0)])
		message = "&lb" + str(player.get("plain_name", "")) + "&fi&lk has disconnected. [&lb" + str(player.get("uuid", "")) + "&fi&lk] (" + reason + ")"
		if show_connect_messages:
			ops.append(["info", message])
	if player.get("unit_present", false) and player.get("unit_spawned_by_core", false) and not player.get("unit_dead", false):
		ops.append(["unit_despawn", player.get("unit")])
	ops.append(["player_remove"])
	player["has_disconnected"] = true
	return {"ops": ops, "player": player, "message": message}

# NetServer packet delegates (N2733, batch
# C8-51 slice 3/5, research C8-36 SLOT-A2,
# Tier A, CANONICAL-ONLY), inserted after the
# handler registries (544-562) and before the
# NetConnection family, in Java order 607-707.
# Frame: handler-list descriptor by type or
# channel (visited order, callbacks never
# invoked), player descriptor, log-line
# descriptor with the bitmask and tag computed
# in GD, plan snapshot as a dispatch
# descriptor behind the null-player guard.

# NetServer.requestDebugStatus(Player) (N2756,
# NetServer.java:595-604): flag bitmask computed
# in GD (1 disconnected, 2 connected, 4 added,
# 8 begun-connecting); Call reliable then
# unreliable descriptors with identical fields,
# player identity. Before debugStatusClient
# (607) in Java order.
static func source_net_server_request_debug_status_state(player: Variant, has_disconnected: bool, has_connected: bool, is_added: bool, has_begun_connecting: bool, last_received_client_snapshot: int, snapshots_sent: int) -> Dictionary:
	var flags: int = (1 if has_disconnected else 0) | (2 if has_connected else 0) | (4 if is_added else 0) | (8 if has_begun_connecting else 0)
	return {"flags": flags, "ops": [["debug_status_client", player, flags, last_received_client_snapshot, snapshots_sent], ["debug_status_client_unreliable", player, flags, last_received_client_snapshot, snapshots_sent]]}

# NetServer.debugStatusClient(int, int, int)
# (NetServer.java:607-609, N2733): reliable
# variant delegating to logClientStatus below.
static func source_net_server_debug_status_client_state(value: int, last_client_snapshot: int, snapshots_sent: int) -> Dictionary:
	return source_net_server_log_client_status_state(true, value, last_client_snapshot, snapshots_sent)


# NetServer.debugStatusClientUnreliable(int,
# int, int) (NetServer.java:612-614, N2733):
# unreliable variant of the same delegate.
static func source_net_server_debug_status_client_unreliable_state(value: int, last_client_snapshot: int, snapshots_sent: int) -> Dictionary:
	return source_net_server_log_client_status_state(false, value, last_client_snapshot, snapshots_sent)


# NetServer.logClientStatus(boolean, int, int,
# int) (NetServer.java:616-622, N2733):
# Frame: log-line descriptor; bits 1/2/4/8 of
# value decode disconnected/connected/added/
# begunConnecting, the tag follows the Java
# ternary, and the message substitutes every
# placeholder in Java order (no comma before
# lastClientSnapshot, as in the Java format).
static func source_net_server_log_client_status_state(reliable: bool, value: int, last_client_snapshot: int, snapshots_sent: int) -> Dictionary:
	var tag: String = "[RELIABLE]" if reliable else "[UNRELIABLE]"
	var disconnected: bool = (value & 1) != 0
	var connected: bool = (value & 2) != 0
	var added: bool = (value & 4) != 0
	var begun_connecting: bool = (value & 8) != 0
	var message: String = tag + " Debug status received. disconnected = " + str(disconnected) + ", connected = " + str(connected) + ", added = " + str(added) + ", begunConnecting = " + str(begun_connecting) + " lastClientSnapshot = " + str(last_client_snapshot) + ", snapshotsSent = " + str(snapshots_sent)
	return {"reliable": reliable, "tag": tag, "disconnected": disconnected, "connected": connected, "added": added, "begun_connecting": begun_connecting, "last_client_snapshot": last_client_snapshot, "snapshots_sent": snapshots_sent, "message": message}


# NetServer.serverPacketReliable(Player, String,
# String) (NetServer.java:625-631, N2733):
# Frame: string handler registry Dictionary;
# containsKey guard, so a missing type is a
# no-op and inserts nothing. Visited handler
# tokens in iteration order, player and
# contents by identity, callbacks never
# invoked.
static func source_net_server_server_packet_reliable_state(custom_packet_handlers: Dictionary, player: Variant, type: String, contents: Variant) -> Dictionary:
	if not custom_packet_handlers.has(type):
		return {"visited": [], "handlers_found": false, "player": player, "contents": contents}
	return {"visited": custom_packet_handlers[type].duplicate(), "handlers_found": true, "player": player, "contents": contents}


# NetServer.serverPacketUnreliable(Player,
# String, String) (NetServer.java:634-636,
# N2733): pure delegate to the reliable
# sibling above.
static func source_net_server_server_packet_unreliable_state(custom_packet_handlers: Dictionary, player: Variant, type: String, contents: Variant) -> Dictionary:
	return source_net_server_server_packet_reliable_state(custom_packet_handlers, player, type, contents)


# NetServer.serverBinaryPacketReliable(Player,
# String, byte[]) (NetServer.java:639-645,
# N2733): binary twin of the string packet
# delegate above, same containsKey guard.
static func source_net_server_server_binary_packet_reliable_state(custom_binary_packet_handlers: Dictionary, player: Variant, type: String, contents: Variant) -> Dictionary:
	if not custom_binary_packet_handlers.has(type):
		return {"visited": [], "handlers_found": false, "player": player, "contents": contents}
	return {"visited": custom_binary_packet_handlers[type].duplicate(), "handlers_found": true, "player": player, "contents": contents}


# NetServer.serverBinaryPacketUnreliable(
# Player, String, byte[])
# (NetServer.java:648-650, N2733): pure
# delegate to the reliable sibling above.
static func source_net_server_server_binary_packet_unreliable_state(custom_binary_packet_handlers: Dictionary, player: Variant, type: String, contents: Variant) -> Dictionary:
	return source_net_server_server_binary_packet_reliable_state(custom_binary_packet_handlers, player, type, contents)


# NetServer.clientLogicDataReliable(Player,
# String, Object) (NetServer.java:653-660,
# N2733): unlike the packet variants Java
# gets the handler list first and null-checks
# it, so an absent channel and a null list
# are the same no-op; an empty list is found.
static func source_net_server_client_logic_data_reliable_state(logic_client_data_handlers: Dictionary, player: Variant, channel: String, value: Variant) -> Dictionary:
	var handlers: Variant = logic_client_data_handlers.get(channel)
	if handlers == null:
		return {"visited": [], "handlers_found": false, "player": player, "value": value}
	return {"visited": handlers.duplicate(), "handlers_found": true, "player": player, "value": value}


# NetServer.clientLogicDataUnreliable(Player,
# String, Object) (NetServer.java:663-665,
# N2733): pure delegate to the reliable
# sibling above.
static func source_net_server_client_logic_data_unreliable_state(logic_client_data_handlers: Dictionary, player: Variant, channel: String, value: Variant) -> Dictionary:
	return source_net_server_client_logic_data_reliable_state(logic_client_data_handlers, player, channel, value)


# NetServer.syncBuilding(Building) (N2770,
# NetServer.java:671-680): null build returns with
# no ops; otherwise syncStream reset, write pos
# int, write block id short, writeSync descriptor,
# blockSnapshot count (short)1 broadcast, final
# reset -- Java order. Build identity.
static func source_net_server_sync_building_state(build: Variant, build_pos: int, block_id: int) -> Dictionary:
	if build == null:
		return {"synced": false, "ops": [], "build": build}
	return {"synced": true, "ops": [["sync_stream_reset"], ["write_int", build_pos], ["write_short", block_id], ["write_sync", build], ["block_snapshot", 1], ["sync_stream_reset"]], "build": build}

# NetServer.requestBlockSnapshot(Player, int)
# (N2770, NetServer.java:683-694): world.build(pos)
# precomputed; team guard build != null &&
# build.team == player.team() with short-circuit
# pinned (team not evaluated for null build); the
# syncBuilding stream sequence, but blockSnapshot
# addressed to player.con. Identity preserved.
static func source_net_server_request_block_snapshot_state(player: Variant, con: Variant, pos: int, build: Variant, build_pos: int, block_id: int, build_team: int, player_team: int) -> Dictionary:
	if build == null:
		return {"sent": false, "team_evaluated": false, "ops": [], "player": player, "con": con, "build": build}
	if build_team != player_team:
		return {"sent": false, "team_evaluated": true, "ops": [], "player": player, "con": con, "build": build}
	return {"sent": true, "team_evaluated": true, "ops": [["sync_stream_reset"], ["write_int", build_pos], ["write_short", block_id], ["write_sync", build], ["block_snapshot", con, 1], ["sync_stream_reset"]], "player": player, "con": con, "build": build}

# NetServer.clientPlanSnapshot(Player, int,
# ClientBuildPlans) (NetServer.java:698-701,
# N2733): null player returns before any
# dispatch; otherwise the handlePreviewPlans
# call is the descriptor (callee not ported).
# Null plans still dispatch.
static func source_net_server_client_plan_snapshot_state(player: Variant, group_id: int, plans: Variant) -> Dictionary:
	if player == null:
		return {"handled": false, "player": player, "group_id": group_id, "plans": plans}
	return {"handled": true, "player": player, "group_id": group_id, "plans": plans}


# NetServer.clientPlanSnapshotReceived(Player,
# int, ClientBuildPlans)
# (NetServer.java:705-707, N2733): pure
# delegate to the snapshot sibling above,
# null-player guard included.
static func source_net_server_client_plan_snapshot_received_state(player: Variant, group_id: int, plans: Variant) -> Dictionary:
	return source_net_server_client_plan_snapshot_state(player, group_id, plans)


# NetServer.clientPlanSnapshotSend(Player, int,
# ClientBuildPlans) (N2777): Frame: team players visited-
# order descriptors; identity self-skip, local skip,
# null/disconnected con skip in Java short-circuit order;
# Call.clientPlanSnapshotReceived descriptor per eligible
# other with group/plans identity.
static func source_net_server_client_plan_snapshot_send_state(player: Dictionary, group_id: int, plans: Variant, others: Array) -> Dictionary:
	var ops: Array = []
	var recipients: Array = []
	for other in others:
		if not is_same(other, player) and not other.get("is_local", false) and other.get("con_present", false) and other.get("con_connected", false):
			ops.append(["client_plan_snapshot_received", other.get("name", ""), player.get("name", ""), group_id, plans])
			recipients.append(other.get("name", ""))
	return {"ops": ops, "recipients": recipients}



# NetServer.clientSnapshot (N2837,
# NetServer.java:710-858): entity/stream
# descriptor. Stale snapshots return before any
# write; invalid floats zero; mech/type gates
# clear shooting/boosting; builder plans filter
# in Java order; movement limits by elapsed and
# speed, verifyPosition decides restore versus
# correction; the sync buffer writes base
# rotation only for mechs.
static func source_net_server_client_snapshot_state(player: Dictionary, snapshot_id: int, unit_id: int, dead: bool, x: float, y: float, pointer_x: float, pointer_y: float, rotation: float, base_rotation: float, x_velocity: float, y_velocity: float, mining: Variant, boosting: bool, shooting: bool, chatting: bool, building: bool, selected_block: Variant, selected_rotation: int, plans: Variant, view_x: float, view_y: float, view_width: float, view_height: float, context: Dictionary) -> Dictionary:
	var ops: Array = []
	var con: Variant = player.get("con")
	if con == null or snapshot_id < int(con.get("last_received_client_snapshot", 0)):
		return {"ops": ops, "player": player, "returned_early": true, "verify_position": false, "ignore_position": false, "buffer": [], "shooting": shooting, "boosting": boosting}
	if is_inf(x) or is_nan(x):
		x = 0.0
	if is_inf(y) or is_nan(y):
		y = 0.0
	if is_inf(x_velocity) or is_nan(x_velocity):
		x_velocity = 0.0
	if is_inf(y_velocity) or is_nan(y_velocity):
		y_velocity = 0.0
	if is_inf(pointer_x) or is_nan(pointer_x):
		pointer_x = 0.0
	if is_inf(pointer_y) or is_nan(pointer_y):
		pointer_y = 0.0
	if is_inf(rotation) or is_nan(rotation):
		rotation = 0.0
	if is_inf(base_rotation) or is_nan(base_rotation):
		base_rotation = 0.0
	x = _net_client_f32(x)
	y = _net_client_f32(y)
	pointer_x = _net_client_f32(pointer_x)
	pointer_y = _net_client_f32(pointer_y)
	rotation = _net_client_f32(rotation)
	base_rotation = _net_client_f32(base_rotation)
	x_velocity = _net_client_f32(x_velocity)
	y_velocity = _net_client_f32(y_velocity)
	var verify_position: bool = context.get("strict", false) and context.get("headless", false)
	var now_millis: int = context.get("now_millis", 0)
	if int(con.get("last_received_client_time", 0)) == 0:
		con["last_received_client_time"] = now_millis - 16
	con["view_x"] = _net_client_f32(view_x)
	con["view_y"] = _net_client_f32(view_y)
	con["view_width"] = _net_client_f32(view_width)
	con["view_height"] = _net_client_f32(view_height)
	var unit: Dictionary = player.get("unit", {})
	var player_dead: bool = player.get("dead", false)
	if not player_dead and unit.get("flying", false) and unit.get("is_mech", false):
		shooting = false
	if not player_dead and (unit.get("type_flying", false) or not unit.get("can_boost", false)):
		boosting = false
	player["mouse_x"] = pointer_x
	player["mouse_y"] = pointer_y
	player["typing"] = chatting
	player["shooting"] = shooting
	player["boosting"] = boosting
	player["selected_block"] = selected_block
	player["selected_rotation"] = selected_rotation
	if player.get("is_builder", false):
		ops.append(["clear_building"])
		ops.append(["update_building", building])
		if plans != null:
			for req in plans:
				if req == null:
					continue
				if not req.get("tile_present", false) or (not req.get("breaking", false) and req.get("block") == null):
					continue
				if req.get("breaking", false) and req.get("tile_block") == "air":
					continue
				elif not req.get("breaking", false) and req.get("tile_block") == req.get("block") and req.get("tile_team") != "derelict" and (not req.get("block_rotate", false) or (req.get("build_present", false) and req.get("build_rotation") == req.get("rotation"))):
					continue
				elif _net_server_rejected_contains(con.get("rejected_requests", []), req):
					continue
				elif not req.get("allow_action", true):
					ops.append(["allow_action", "breakBlock" if req.get("breaking", false) else "placeBlock", req.get("x"), req.get("y"), req.get("block"), req.get("rotation"), req.get("config")])
					ops.append(["remove_queue_block", req.get("x"), req.get("y"), req.get("breaking", false)])
					con["rejected_requests"].append(req)
					continue
				ops.append(["allow_action", "breakBlock" if req.get("breaking", false) else "placeBlock", req.get("x"), req.get("y"), req.get("block"), req.get("rotation"), req.get("config")])
				unit["plans"].append(req)
				ops.append(["plan_add_last", req.get("x"), req.get("y")])
	con["rejected_requests"] = []
	var buffer: Array = []
	var ignore_position := false
	if not player_dead:
		ops.append(["control_weapons", shooting, shooting])
		ops.append(["aim", pointer_x, pointer_y])
		unit["mine_tile"] = mining
		var elapsed: int = mini(now_millis - int(con.get("last_received_client_time", 0)), 1500)
		var max_speed: float = _net_client_f32(unit.get("speed", 0.0))
		var max_move: float = _net_client_f32(elapsed / 1000.0 * 60.0 * max_speed * 1.1)
		ignore_position = dead or int(unit.get("id", 0)) != unit_id
		var newx: float = _net_client_f32(unit.get("x", 0.0))
		var newy: float = _net_client_f32(unit.get("y", 0.0))
		if not ignore_position:
			var vel := Vector2(x_velocity, y_velocity)
			if vel.length() > max_speed:
				vel = vel.normalized() * max_speed
			unit["vel_x"] = _net_client_f32(vel.x)
			unit["vel_y"] = _net_client_f32(vel.y)
			var vector := Vector2(x - newx, y - newy)
			if vector.length() > max_move:
				vector = vector.normalized() * max_move
			var prevx := newx
			var prevy := newy
			unit["x"] = _net_client_f32(newx + _net_client_f32(vector.x))
			unit["y"] = _net_client_f32(newy + _net_client_f32(vector.y))
			ops.append(["trns" if unit.get("flying", false) else "move", _net_client_f32(vector.x), _net_client_f32(vector.y)])
			newx = unit["x"]
			newy = unit["y"]
			if not verify_position:
				unit["x"] = prevx
				unit["y"] = prevy
				newx = x
				newy = y
			elif Vector2(x - newx, y - newy).length_squared() >= _net_client_f32(context.get("correct_dist", 112.0)) * _net_client_f32(context.get("correct_dist", 112.0)):
				ops.append(["set_position", newx, newy])
		ops.append(["buffer_limit", 20])
		ops.append(["buffer_position", 0])
		if unit.get("is_mech", false):
			buffer.append(base_rotation)
		buffer.append(rotation)
		buffer.append(newx)
		buffer.append(newy)
		ops.append(["buffer_flip"])
		ops.append(["read_sync_manual", buffer.duplicate()])
	else:
		player["x"] = x
		player["y"] = y
	con["last_received_client_snapshot"] = snapshot_id
	con["last_received_client_time"] = now_millis
	return {"ops": ops, "player": player, "returned_early": false, "verify_position": verify_position, "ignore_position": ignore_position, "buffer": buffer, "shooting": shooting, "boosting": boosting}


static func _net_server_rejected_contains(rejected: Array, req: Dictionary) -> bool:
	for entry in rejected:
		if entry.get("breaking", false) == req.get("breaking", false) and entry.get("x") == req.get("x") and entry.get("y") == req.get("y"):
			return true
	return false

# NetServer.adminRequest (N2836, NetServer.java:
# 861-907): stream/entity descriptor. The access
# guard reads isLocal only for a non-admin, the
# target guard reads it again only for a non-null
# admin other who is not the player; the event
# fires before the switch; ban/trace dereference
# the other connection and throw when absent;
# trace falls back to the client leg when the
# player has no connection; switchTeam only acts
# on a team params value.
static func source_net_server_admin_request_state(player: Dictionary, other: Variant, action: String, params: Variant, stats: Dictionary) -> Dictionary:
	var ops: Array = []
	var is_local_checked := false
	if not player.get("admin", false):
		is_local_checked = true
		if not player.get("is_local", false):
			var address: Variant = player.get("con_address") if player.get("con_present", false) else "null"
			var other_name: Variant = other.get("plain_name") if other != null else null
			ops.append(["warn", "ACCESS DENIED: Player @ / @ attempted to perform admin action '@' on '@' without proper security access.", player.get("plain_name"), address, action, other_name])
			return {"ops": ops, "outcome": "denied", "is_local_checked": is_local_checked, "throws": false, "error": null}
	var invalid := other == null
	if not invalid and other.get("admin", false):
		is_local_checked = true
		if not player.get("is_local", false) and not other.get("is_self", false):
			invalid = true
	if invalid:
		ops.append(["warn", "@ &fi&lk[&lb@&fi&lk]&fb attempted to perform admin action on nonexistant or admin player.", player.get("plain_name"), player.get("uuid")])
		return {"ops": ops, "outcome": "invalid_target", "is_local_checked": is_local_checked, "throws": false, "error": null}
	ops.append(["fire_event", "AdminRequestEvent", player, other, action])
	match action:
		"wave":
			ops.append(["skip_wave"])
			ops.append(["info", "&lc@ &fi&lk[&lb@&fi&lk]&fb has skipped the wave.", player.get("plain_name"), player.get("uuid")])
		"ban":
			if not other.get("con_present", false):
				return {"ops": ops, "outcome": action, "is_local_checked": is_local_checked, "throws": true, "error": "NullPointerException"}
			ops.append(["ban_player_id", other.get("con_uuid")])
			ops.append(["ban_player_ip", other.get("con_address")])
			ops.append(["kick", other, "banned"])
			ops.append(["info", "&lc@ &fi&lk[&lb@&fi&lk]&fb has banned @ &fi&lk[&lb@&fi&lk]&fb.", player.get("plain_name"), player.get("uuid"), other.get("plain_name"), other.get("uuid")])
		"kick":
			ops.append(["kick", other, "kick"])
			ops.append(["info", "&lc@ &fi&lk[&lb@&fi&lk]&fb has kicked @ &fi&lk[&lb@&fi&lk]&fb.", player.get("plain_name"), player.get("uuid"), other.get("plain_name"), other.get("uuid")])
		"trace":
			ops.append(["get_info", other.get("uuid")])
			if not other.get("con_present", false):
				return {"ops": ops, "outcome": action, "is_local_checked": is_local_checked, "throws": true, "error": "NullPointerException"}
			var info := {"address": other.get("con_address"), "uuid": other.get("uuid"), "locale": other.get("locale"), "modclient": other.get("con_modclient"), "mobile": other.get("con_mobile"), "times_joined": stats.get("times_joined"), "times_kicked": stats.get("times_kicked"), "ips": stats.get("ips"), "names": stats.get("names")}
			if player.get("con_present", false):
				ops.append(["trace_info_call", player.get("con_address"), other, info])
			else:
				ops.append(["trace_info_client", other, info])
		"switchTeam":
			if params is Dictionary and params.get("is_team", false):
				ops.append(["team", other, params.get("team")])
	return {"ops": ops, "outcome": action, "is_local_checked": is_local_checked, "throws": false, "error": null}


# NetServer.requestWorld(Player) (N2756,
# NetServer.java:910-915): 4-flag guard verbatim
# (!begun || determining || !receiving ||
# connected returns); the send leg clears
# receiving_assets then emits the send_world_data
# descriptor, player identity.
static func source_net_server_request_world_state(player: Variant, has_begun_connecting: bool, determining_assets: bool, receiving_assets: bool, has_connected: bool) -> Dictionary:
	if not has_begun_connecting or determining_assets or not receiving_assets or has_connected:
		return {"requested": false, "receiving_assets": receiving_assets, "ops": []}
	return {"requested": true, "receiving_assets": false, "ops": [["send_world_data", player]]}


# NetServer.requestAssets (N2836, NetServer.java:
# 918-949): stream/entity descriptor. The guard
# is the requestWorld mirror (determining must be
# on, receiving off); flags flip before the empty
# check; valid ids keep order and duplicates,
# out-of-range ids skip; the pack/send leg is
# async and a write failure only logs.
static func source_net_server_request_assets_state(player: Variant, has_begun_connecting: bool, determining_assets: bool, receiving_assets: bool, has_connected: bool, ids: Array, all_assets: Array, formatted_size: String, player_name: String, address: String, uuid: String, write_throws: bool) -> Dictionary:
	if not has_begun_connecting or not determining_assets or receiving_assets or has_connected:
		return {"ops": [], "requested": false, "determining_assets": determining_assets, "receiving_assets": receiving_assets, "res": []}
	determining_assets = false
	receiving_assets = true
	var ops: Array = []
	if ids.is_empty():
		receiving_assets = false
		ops.append(["send_world_data", player])
		return {"ops": ops, "requested": true, "determining_assets": determining_assets, "receiving_assets": receiving_assets, "res": []}
	var res: Array = []
	for id in ids:
		if id >= all_assets.size() or id < 0:
			continue
		res.append(all_assets[id])
	ops.append(["submit_async"])
	ops.append(["write_assets", "stream", res])
	if write_throws:
		ops.append(["log_err"])
	else:
		ops.append(["debug", "Packed @ of asset data to @ (@ / @)", formatted_size, player_name, address, uuid])
		ops.append(["send_stream_async", "AssetStream", "stream"])
	return {"ops": ops, "requested": true, "determining_assets": determining_assets, "receiving_assets": receiving_assets, "res": res}


# NetServer.connectConfirm(Player) (N2815,
# NetServer.java:952-981): entity descriptor.
# The kicked check dereferences the connection
# first, so a null connection throws before the
# player is added (the later null check is dead
# in Java); an already-connected player returns
# right after the confirmed event; the motd leg
# compares case-insensitively against the off
# value; a kick during the join event suppresses
# the respawn update and the death timer reset.
# Frame confirmed by main thread at numbering
# 2026-12-16: entity/atlas descriptor.
static func source_net_server_connect_confirm_state(player: Dictionary, show_connect_messages: bool, motd: String, death_delay: float) -> Dictionary:
	var ops: Array = []
	if not player.get("con_present", false):
		return {"ops": ops, "player": player, "throws": true, "error": "NullPointerException"}
	if player.get("kicked", false):
		return {"ops": ops, "player": player, "throws": false, "error": null}
	ops.append(["player_add"])
	ops.append(["fire_event", "PlayerConnectionConfirmed"])
	if player.get("has_connected", false):
		return {"ops": ops, "player": player, "throws": false, "error": null}
	player["has_connected"] = true
	if show_connect_messages:
		ops.append(["send_message", "[accent]" + str(player.get("name", "")) + "[accent] has connected."])
		ops.append(["info", "&lb" + str(player.get("plain_name", "")) + "&fi&lk has connected. &fi&lk[&lb" + str(player.get("uuid", "")) + "&fi&lk]"])
	if motd.to_lower() != "off":
		ops.append(["player_send_message", motd])
	ops.append(["fire_event", "PlayerJoin"])
	if not player.get("kicked_after_join", false):
		player["death_timer"] = death_delay
		ops.append(["player_update"])
	return {"ops": ops, "player": player, "throws": false, "error": null}

# NetServer.update() (N2815, NetServer.java:
# 997-1026): entity/settings descriptor. The
# menu closing leg schedules the 5f task whose
# body closes the server, hides the fragment
# and clears the closing flag; the pvp leg only
# reads the waiting flag when pvp auto-pause is
# on, pauses only on a waiting transition, and
# resumes only when this server set the pause;
# sync runs on every in-game server update.
# Frame confirmed by main thread at numbering
# 2026-12-16: entity/atlas descriptor.
static func source_net_server_update_state(state: Dictionary, headless: bool, net_server: bool, is_menu: bool, is_game: bool, pvp: bool, pvp_auto_pause: bool, waiting: bool, paused: bool) -> Dictionary:
	var ops: Array = []
	if not headless and not state.get("closing", false) and net_server and is_menu:
		state["closing"] = true
		ops.append(["loadfrag_show", "@server.closing"])
		ops.append(["run_task", 5.0, [["net_close_server"], ["loadfrag_hide"], ["set_closing", false]]])
	var waiting_checked: bool = false
	if is_game and net_server:
		if pvp and pvp_auto_pause:
			waiting_checked = true
			if waiting != paused:
				if waiting:
					state["pvp_auto_paused"] = true
					ops.append(["set_state", "paused"])
				elif state.get("pvp_auto_paused", false):
					ops.append(["set_state", "playing"])
					state["pvp_auto_paused"] = false
		ops.append(["sync"])
	return {"ops": ops, "state": state, "waiting_checked": waiting_checked}

# NetServer.buildHealthUpdate(Building) (N2756,
# NetServer.java:1030-1032): pos precomputed,
# build identity passthrough,
# build_health_changed_add descriptor with pos.
# After requestWorld in Java order.
static func source_net_server_build_health_update_state(build: Variant, build_pos: int) -> Dictionary:
	return {"build": build, "pos": build_pos, "ops": [["build_health_changed_add", build_pos]]}

# NetServer.openServer() (N2770,
# NetServer.java:1035-1046): net.host(port)
# descriptor; success info with the verbatim
# format; BindException err with the GD-built
# verbatim port-in-use message, then
# state.set(menu); IOException err(error)
# identity, then state.set(menu). error_kind
# precomputed (empty/bind/io).
static func source_net_server_open_server_state(port: int, error_kind: String, error: Variant) -> Dictionary:
	if error_kind == "bind":
		return {"opened": false, "ops": [["host", port], ["err", "Unable to host: Port " + str(port) + " already in use! Make sure no other servers are running on the same port in your network."], ["set_state", "menu"]], "state_set": "menu"}
	if error_kind == "io":
		return {"opened": false, "ops": [["host", port], ["err", error], ["set_state", "menu"]], "state_set": "menu"}
	return {"opened": true, "ops": [["host", port], ["info", "Opened a server on port @.", port]], "state_set": null}

# NetServer.kickAll(KickReason) (N2756,
# NetServer.java:1048-1052): connection list
# visited-order, one kick descriptor per
# connection, duplicates kept, reason identity;
# empty list no ops. After buildHealthUpdate in
# Java order.
static func source_net_server_kick_all_state(connections: Array, reason: Variant) -> Dictionary:
	var ops: Array = []
	for con in connections:
		ops.append(["kick", con, reason])
	return {"ops": ops, "kicked": connections.size()}

# NetServer.writeBlockSnapshots (N2836,
# NetServer.java:1055-1080): stream descriptor.
# Teams and their synced builds are visited in
# order; sent is a Java short and wraps; a flush
# fires only when the stream size passes 800
# after a build, and the tail flush needs a
# nonzero sent count.
static func source_net_server_write_block_snapshots_state(teams: Array) -> Dictionary:
	var ops: Array = [["sync_stream_reset"]]
	var sent := 0
	var snapshots := 0
	var builds_written := 0
	var last_size := 0
	for team in teams:
		for build in team.get("builds", []):
			sent = wrapi(sent + 1, -32768, 32768)
			builds_written += 1
			ops.append(["write_int", build.get("pos")])
			ops.append(["write_short", build.get("block_id")])
			ops.append(["write_sync", build.get("pos")])
			last_size = build.get("sync_size", 0)
			if last_size > 800:
				ops.append(["data_stream_close"])
				ops.append(["block_snapshot", sent, build.get("sync_size")])
				snapshots += 1
				sent = 0
				ops.append(["sync_stream_reset"])
	if sent > 0:
		ops.append(["data_stream_close"])
		ops.append(["block_snapshot", sent, last_size])
		snapshots += 1
		sent = 0
	return {"ops": ops, "snapshots": snapshots, "builds_written": builds_written, "sent": sent}


# NetServer.writeEntitySnapshot (N2836,
# NetServer.java:1082-1143): stream descriptor.
# tps and the active-team count narrow through
# Java byte; only teams with cores write their
# first core items; hidden entities collect ids
# without a write; the class id masks to a byte;
# flushes pass 800 like the block leg.
static func source_net_server_write_entity_snapshot_state(player: Variant, fps: int, teams: Array, wavetime: float, wave: int, enemies: int, paused: bool, game_over: bool, universe_seconds: int, seed0: int, seed1: int, state_stream_size: int, entities: Array, snapshots_sent: int) -> Dictionary:
	var tps := wrapi(mini(fps, 255), -128, 128)
	var ops: Array = [["sync_stream_reset"]]
	var active := 0
	for team in teams:
		if team.get("cores", 0) > 0:
			active += 1
	var active_teams := wrapi(active, -128, 128)
	ops.append(["write_byte", active_teams])
	for team in teams:
		if team.get("cores", 0) > 0:
			ops.append(["write_byte", wrapi(team.get("team_id", 0), -128, 128)])
			ops.append(["items_write", team.get("items")])
	ops.append(["data_stream_close"])
	ops.append(["state_snapshot", player, wavetime, wave, enemies, paused, game_over, universe_seconds, tps, seed0, seed1, state_stream_size])
	ops.append(["sync_stream_reset"])
	var hidden_ids: Array = []
	var sent := 0
	var last_size := 0
	for entity in entities:
		if entity.get("hidden", false):
			hidden_ids.append(entity.get("id"))
			continue
		ops.append(["write_int", entity.get("id")])
		ops.append(["write_byte", entity.get("class_id", 0) & 0xFF])
		ops.append(["before_write", entity.get("id")])
		ops.append(["write_sync", entity.get("id")])
		sent += 1
		last_size = entity.get("sync_size", 0)
		if last_size > 800:
			ops.append(["data_stream_close"])
			ops.append(["entity_snapshot", player, wrapi(sent, -32768, 32768), last_size])
			sent = 0
			ops.append(["sync_stream_reset"])
	if sent > 0:
		ops.append(["data_stream_close"])
		ops.append(["entity_snapshot", player, wrapi(sent, -32768, 32768), last_size])
		sent = 0
	if not hidden_ids.is_empty():
		ops.append(["hidden_snapshot", player, hidden_ids])
	return {"ops": ops, "tps": tps, "active_teams": active_teams, "hidden_ids": hidden_ids, "snapshots_sent": snapshots_sent + 1, "sent": sent}


# NetServer.sync (N2836, NetServer.java:
# 1194-1292): stream/entity descriptor. Non-local
# players disconnect when gone, sync when the
# interval elapsed and they connected (the
# connected flag is unread before the interval);
# block, health and plan legs gate on player
# count first; a block snapshot failure aborts
# the remaining legs through the outer catch;
# health sends at 200 packed ints; plans chunk
# by 75 with a pre-incremented group id.
static func source_net_server_sync_state(interval: int, players: Array, now_millis: int, block_sync_enabled: bool, block_sync_poll: bool, block_snapshot_throws: bool, health_poll: bool, build_health_changed: Array, plan_poll: bool, headless: bool, local_preview_plans: Array) -> Dictionary:
	var ops: Array = []
	var block_sync_checked := false
	var block_poll_checked := false
	var health_poll_checked := false
	var plan_poll_checked := false
	var build_health_cleared := false
	for entry in players:
		if entry.get("is_local", false):
			continue
		if not entry.get("con_present", false) or not entry.get("con_connected", false):
			ops.append(["on_disconnect", entry.get("player"), "disappeared"])
			continue
		entry["has_connected_checked"] = false
		if now_millis - entry.get("sync_time", 0) < interval:
			continue
		entry["has_connected_checked"] = true
		if not entry.get("has_connected", false):
			continue
		entry["sync_time"] = now_millis
		ops.append(["write_entity_snapshot", entry.get("player")])
		if entry.get("snapshot_throws", false):
			ops.append(["log_err"])
	if not players.is_empty():
		block_sync_checked = true
		if block_sync_enabled:
			block_poll_checked = true
			if block_sync_poll:
				ops.append(["write_block_snapshots"])
				if block_snapshot_throws:
					ops.append(["log_err"])
					return {"ops": ops, "players": players, "block_sync_checked": block_sync_checked, "block_poll_checked": block_poll_checked, "health_poll_checked": health_poll_checked, "plan_poll_checked": plan_poll_checked, "build_health_cleared": build_health_cleared}
	if not players.is_empty() and not build_health_changed.is_empty():
		health_poll_checked = true
		if health_poll:
			var health_seq: Array = []
			for change in build_health_changed:
				if change.get("build_present", false):
					health_seq.append(change.get("pos"))
					health_seq.append(change.get("health_bits"))
				if health_seq.size() * 4 >= 800:
					ops.append(["build_health_update", health_seq.duplicate()])
					health_seq.clear()
			if not health_seq.is_empty():
				ops.append(["build_health_update", health_seq.duplicate()])
			build_health_cleared = true
	if not players.is_empty():
		plan_poll_checked = true
		if plan_poll:
			if not headless:
				ops.append(["preview_clear"])
				ops.append(["get_synced_plans"])
				ops.append(["truncate_preview_plans", 1000])
			for entry in players:
				entry["last_preview_group"] = entry.get("last_preview_group", 0) + 1
				var plans: Array = entry.get("preview_plans", [])
				if plans.is_empty():
					ops.append(["client_plan_snapshot_send", entry.get("player"), entry.get("last_preview_group"), null])
				elif plans.size() < 75:
					ops.append(["client_plan_snapshot_send", entry.get("player"), entry.get("last_preview_group"), plans.duplicate()])
				else:
					var i := 0
					while i < plans.size():
						ops.append(["client_plan_snapshot_send", entry.get("player"), entry.get("last_preview_group"), plans.slice(i, mini(i + 75, plans.size()))])
						i += 75
	return {"ops": ops, "players": players, "block_sync_checked": block_sync_checked, "block_poll_checked": block_poll_checked, "health_poll_checked": health_poll_checked, "plan_poll_checked": plan_poll_checked, "build_health_cleared": build_health_cleared}


# NetConnection.kick() (NetConnection.java):
# public void kick(){
# kick(KickReason.kick);
# Frame: Pure descriptor frame: kick() delegates to kick(KickReason.kick); GD
# mirrors the overload chain and returns the private-callee argument
# descriptor {reason, kick_type, duration}. The private kick body (log, admin
# record, Call.kick, disconnect, save) is not ported.
static func source_net_connection_kick_state() -> Dictionary:
	return source_net_connection_kick_reason_state("kick")

# NetConnection.kick(KickReason) (NetConnection.java):
# public void kick(KickReason reason){
# kick(reason, (reason == KickReason.kick || reason == KickReason.banned || reason == KickReason.vote) ? 30 * 1000 : 0);
# Frame: Pure descriptor frame: reason is the KickReason enum name token;
# duration is 30000 for kick/banned/vote and 0 otherwise, exactly the Java
# ternary; GD delegates to the kick_reason_duration function like the Java
# overload.
static func source_net_connection_kick_reason_state(reason: String) -> Dictionary:
	var duration: int = 30000 if reason == "kick" or reason == "banned" or reason == "vote" else 0
	return source_net_connection_kick_reason_duration_state(reason, duration)

# NetConnection.kick(KickReason, long) (NetConnection.java):
# public void kick(KickReason reason, long kickDuration){
# kick(null, reason, kickDuration);
# Frame: Pure descriptor frame: delegates to the private kick(null, reason,
# kickDuration); GD returns that argument descriptor verbatim, duration is a
# Java long carried as GD int.
static func source_net_connection_kick_reason_duration_state(reason: String, kick_duration: int) -> Dictionary:
	return {"reason": null, "kick_type": reason, "duration": kick_duration}

# NetConnection.kick(String) (NetConnection.java):
# public void kick(String reason){
# kick(reason, null, 30 * 1000);
# Frame: Pure descriptor frame: delegates to the private kick(reason, null, 30
# * 1000); GD mirrors via the kick_message_duration function with the fixed
# 30000 duration.
static func source_net_connection_kick_message_state(reason: String) -> Dictionary:
	return source_net_connection_kick_message_duration_state(reason, 30000)

# NetConnection.kick(String, long) (NetConnection.java):
# public void kick(String reason, long duration){
# kick(reason, null, duration);
# Frame: Pure descriptor frame: delegates to the private kick(reason, null,
# duration); GD returns that argument descriptor verbatim, duration is a Java
# long carried as GD int.
static func source_net_connection_kick_message_duration_state(reason: Variant, duration: int) -> Dictionary:
	return {"reason": reason, "kick_type": null, "duration": duration}

# NetConnection private kick body (N2901,
# NetConnection.java:70-89): descriptor frame.
# Already kicked returns before any side effect;
# the log reason is the message with newlines
# flattened, or the kick type name when the message
# is null -- both null faults at the log line
# before anything else. The admin record runs only
# for a positive duration, then the kick packet by
# type or by message, disconnect, save, and the
# kicked flag is set last.
static func source_net_connection_kick_full_state(kicked: bool, address: String, uuid: String, reason: Variant, kick_type: Variant, kick_duration: int) -> Dictionary:
	if kicked:
		return {"ops": [], "kicked": true, "log_reason": null, "error": null}
	if reason == null and kick_type == null:
		return {"ops": [], "kicked": false, "log_reason": null, "error": "NullPointerException"}
	var log_reason: String = str(kick_type) if reason == null else str(reason).replace("\n", " ")
	var ops: Array = [["log_info", "Kicking connection " + address + " / " + uuid + "; Reason: " + log_reason]]
	if kick_duration > 0:
		ops.append(["handle_kicked", uuid, address, kick_duration])
	ops.append(["call_kick_type", kick_type] if reason == null else ["call_kick_reason", reason])
	ops.append(["kick_disconnect"])
	ops.append(["admins_save"])
	return {"ops": ops, "kicked": true, "log_reason": log_reason, "error": null}

# NetConnection.kickDisconnect() (N2698,
# NetConnection.java:91-93):
#     protected void kickDisconnect(){
#         close();
#     }
# Frame: pure descriptor; GD returns the
# close dispatch. No connection is touched.
# After the kick overloads and before
# sendStreamAsync in Java order.
static func source_net_connection_kick_disconnect_state() -> Dictionary:
	return {"close": true}


# NetConnection.sendStreamAsync(Streamable, ByteArrayOutputStream) (NetConnection.java):
# public void sendStreamAsync(Streamable stream, ByteArrayOutputStream data){
# //default implementation assumes async stream sending is allowed
# sendStream(stream, data);
# Frame: Pure descriptor frame: the default implementation delegates straight
# to sendStream(stream, data); GD mirrors by delegating to the
# send_stream_data function, so the descriptor is identical. No IO happens.
static func source_net_connection_send_stream_async_state(stream: Variant, data: PackedByteArray) -> Dictionary:
	return source_net_connection_send_stream_data_state(stream, data)

# NetConnection.sendStream(Streamable, ByteArrayOutputStream) (NetConnection.java):
# public void sendStream(Streamable stream, ByteArrayOutputStream data){
# stream.stream = new ByteArrayInputStream(data.toByteArray());
# sendStream(stream);
# Frame: Pure descriptor frame: Java sets stream.stream from a copy of the
# data bytes and calls sendStream(stream) (not ported); GD returns the stream
# token, a copy of the bytes, and the dispatch name. No IO happens.
static func source_net_connection_send_stream_data_state(stream: Variant, data: PackedByteArray) -> Dictionary:
	return {"stream": stream, "data": data.duplicate(), "dispatch": "send_stream"}

# NetConnection stream sender body (N2901,
# NetConnection.java:109-130): stream descriptor.
# The begin packet carries the available total and
# packet type and is sent before its assigned id
# is read back; chunks of at most 1100 bytes
# follow until nothing remains, so an empty stream
# sends only the begin. A read failure surfaces
# wrapped, after any chunks already sent.
static func source_net_connection_send_stream_state(stream: Variant, data: PackedByteArray, packet_id: int, begin_id: int, fail_after_chunks: int) -> Dictionary:
	var ops: Array = [["stream_begin", data.size(), packet_id], ["send_begin", true], ["read_begin_id", begin_id]]
	var offset: int = 0
	var sent: int = 0
	while offset < data.size():
		if sent == fail_after_chunks:
			return {"ops": ops, "begin_total": data.size(), "begin_type": packet_id, "stream_id": begin_id, "chunk_count": sent, "error": "RuntimeException: IOException"}
		var end: int = mini(offset + 1100, data.size())
		ops.append(["stream_chunk", begin_id, data.slice(offset, end)])
		offset = end
		sent += 1
	return {"ops": ops, "begin_total": data.size(), "begin_type": packet_id, "stream_id": begin_id, "chunk_count": sent, "error": null}

# Packet.read(Reads, int) (Packet.java):
# public void read(Reads read, int length){
# read(read);
# Frame: Pure descriptor frame: read(read, length) delegates to read(read) and
# ignores length; GD returns the read token, the length argument verbatim, and
# the dispatch name. No other Packet method is ported.
static func source_packet_read_length_state(read: Variant, length: int) -> Dictionary:
	return {"read": read, "length": length, "dispatch": "read"}

# Net.handleClient(Class, Cons) (Net.java):
# public <T> void handleClient(Class<T> type, Cons<T> listener){
# clientListeners.put(type, listener);
# Frame: Registration frame: client_listeners Dictionary frame type token ->
# listener token (ObjectMap put, overwrite on re-register); listener
# registered only, never invoked; input Dictionary never mutated.
static func source_net_handle_client_state(client_listeners: Dictionary, type: String, listener: Variant) -> Dictionary:
	var result: Dictionary = client_listeners.duplicate()
	result[type] = listener
	return {"client_listeners": result}

# Net.handleServer(Class, Cons2) (Net.java):
# public <T> void handleServer(Class<T> type, Cons2<NetConnection, T> listener){
# serverListeners.put(type, (Cons2<NetConnection, Object>)listener);
# Frame: Registration frame: server_listeners Dictionary frame type token ->
# listener token (ObjectMap put with the unchecked cast, overwrite on
# re-register); listener registered only, never invoked; input Dictionary
# never mutated.
static func source_net_handle_server_state(server_listeners: Dictionary, type: String, listener: Variant) -> Dictionary:
	var result: Dictionary = server_listeners.duplicate()
	result[type] = listener
	return {"server_listeners": result}

# Net.handleClientReceived(Packet) (N2898, Net.java:284-335):
# event descriptor; packet/builder descriptors carry callee
# results, ops record dispatch order. Priority high is 2,
# low is 0. Recursion on a finished non-incremental stream
# clears the current stream only after the nested call.
static func source_net_handle_client_received_state(packet: Dictionary, client_loaded: bool, streams: Dictionary, client_listeners: Dictionary, packet_queue: Array, current_stream: Variant, loadfrag_showing: bool) -> Dictionary:
	var ops: Array = []
	var next_streams: Dictionary = streams.duplicate()
	var next_queue: Array = packet_queue.duplicate()
	var next_current: Variant = current_stream
	if packet.get("allow") != true:
		return {"ops": ops, "streams": next_streams, "current_stream": next_current, "packet_queue": next_queue, "thrown": ""}
	ops.append(["handled", packet])
	var kind: String = str(packet.get("kind", "packet"))
	if kind == "stream_begin":
		var builder: Dictionary = {"id": packet.get("id"), "incremental": packet.get("incremental") == true, "incremental_stream": packet.get("incremental_stream"), "done": false, "progress": 0.0, "built_packet": null}
		next_streams[packet.get("id")] = builder
		next_current = builder
		ops.append(["stream_begin", packet.get("id"), packet.get("type"), builder.get("incremental"), builder.get("incremental_stream")])
		if client_listeners.has("StreamBegin"):
			ops.append(["listener", "StreamBegin", packet])
	elif kind == "stream_chunk":
		var builder: Variant = next_streams.get(packet.get("id"))
		if builder == null:
			return {"ops": ops, "streams": next_streams, "current_stream": next_current, "packet_queue": next_queue, "thrown": "RuntimeException: Received stream chunk without a StreamBegin beforehand!"}
		ops.append(["builder_add", packet.get("id"), packet.get("data")])
		if loadfrag_showing:
			ops.append(["loadfrag_progress", builder.get("progress")])
			ops.append(["loadfrag_snap"])
		ops.append(["reset_timeout"])
		if builder.get("done") == true:
			next_streams.erase(builder.get("id"))
			if builder.get("incremental") != true:
				var nested: Dictionary = source_net_handle_client_received_state(builder.get("built_packet"), client_loaded, next_streams, client_listeners, next_queue, next_current, loadfrag_showing)
				ops.append_array(nested.get("ops"))
				next_streams = nested.get("streams")
				next_queue = nested.get("packet_queue")
				next_current = null
				return {"ops": ops, "streams": next_streams, "current_stream": next_current, "packet_queue": next_queue, "thrown": nested.get("thrown")}
			ops.append(["incremental_finish", packet.get("id")])
	else:
		var priority: int = int(packet.get("priority", 1))
		if client_loaded or priority == 2:
			if client_listeners.has(packet.get("packet_class")):
				ops.append(["listener", packet.get("packet_class"), packet])
			else:
				ops.append(["handle_client", packet])
		elif priority != 0:
			next_queue.append(packet)
			ops.append(["queue", packet])
	return {"ops": ops, "streams": next_streams, "current_stream": next_current, "packet_queue": next_queue, "thrown": ""}

# Net.handleServerReceived(NetConnection,Packet) (N2898,
# Net.java:340-368): unconnected normal-priority packets drop
# before handled; validation errors, direct or wrapped, are
# swallowed with a debug op, other runtime errors rethrow.
static func source_net_handle_server_received_state(connection: Dictionary, packet: Dictionary, server_listeners: Dictionary) -> Dictionary:
	var ops: Array = []
	if packet.get("allow") != true:
		return {"ops": ops, "thrown": ""}
	if connection.get("has_connected") == true or int(packet.get("priority", 1)) == 2:
		ops.append(["handled", packet])
		var error: Variant = packet.get("error")
		if error != null:
			if error.get("kind") == "validate" or (error.get("kind") == "runtime" and error.get("cause_validate") == true):
				ops.append(["debug", error.get("player"), error.get("message")])
			else:
				return {"ops": ops, "thrown": "RuntimeException"}
		elif server_listeners.has(packet.get("packet_class")):
			ops.append(["listener", packet.get("packet_class"), connection, packet])
		else:
			ops.append(["handle_server", connection, packet])
	return {"ops": ops, "thrown": ""}

# ArcNetProvider.setConnectFilter(ServerConnectFilter) (ArcNetProvider.java):
# public void setConnectFilter(Server.ServerConnectFilter connectFilter){
# server.setConnectFilter(connectFilter);
# Frame: Pure descriptor frame: one-line delegate to
# server.setConnectFilter(connectFilter); GD returns the filter token by
# identity plus the dispatch name. The filter is only registered, never
# invoked.
static func source_arc_net_provider_set_connect_filter_state(connect_filter: Variant) -> Dictionary:
	return {"connect_filter": connect_filter, "dispatch": "server_set_connect_filter"}

# ArcNetProvider.getConnectFilter() (ArcNetProvider.java):
# public @Nullable ServerConnectFilter getConnectFilter(){
# return server.getConnectFilter();
# Frame: Pure descriptor frame: returns server.getConnectFilter(); the server
# current filter is precomputed as the connect_filter input and GD returns it
# as-is, preserving identity. Decl literal is shared with Net.getConnectFilter
# (N2671) but the return literal differs (server. vs provider.), so the
# decl+return pair is clean.
static func source_arc_net_provider_get_connect_filter_state(connect_filter: Variant) -> Dictionary:
	return {"connect_filter": connect_filter}

# ArcNetProvider.isLocal(InetAddress) (N2698,
# ArcNetProvider.java:200-208):
#     private static boolean isLocal(InetAddress addr){
#         if(addr.isAnyLocalAddress() || addr.isLoopbackAddress()) return true;
#         try{
#             return NetworkInterface.getByInetAddress(addr) != null;
#         }catch(Exception e){
#             return false;
#         }
#     }
# Frame: any_local/loopback/interface_present/
# exception are precomputed; Java
# short-circuits any-local or loopback to true
# before the try block, and an exception
# returns false. Between getConnectFilter
# (196) and getConnections (328) in Java
# order.
static func source_arc_net_provider_is_local_state(any_local: bool, loopback: bool, interface_present: bool, exception: bool) -> Dictionary:
	if any_local or loopback:
		return {"is_local": true}
	if exception:
		return {"is_local": false}
	return {"is_local": interface_present}


# ArcNetProvider.connectClient(String,int,Runnable)
# (N2904, ArcNetProvider.java:211-235): the UDP
# error-rate window resets synchronously before
# the daemon spawns; inside it the client stops
# before the named run thread spawns, connect uses
# a 5000 timeout with the same port on both legs,
# and success runs only after connect returns. An
# outer exception is handled only while still
# connecting, otherwise swallowed; the run leg
# swallows a closed-selector error and handles
# any other. A stop failure means the run thread
# never spawns.
static func source_arc_net_provider_connect_client_state(ip: String, port: int, success: Variant, throw_at: String, error: Variant, is_connecting: bool, run_error: String) -> Dictionary:
	var ops: Array = [["client_udp_error_rate_reset"], ["threads_daemon"]]
	var run_ops: Array = []
	var run_handled: bool = false
	var success_ran: bool = false
	ops.append(["client_stop"])
	if throw_at != "stop":
		ops.append(["threads_daemon_named", "Net Client"])
		run_ops.append(["client_run"])
		if run_error != "" and run_error != "ClosedSelectorException":
			run_ops.append(["net_handle_exception", run_error])
			run_handled = true
		ops.append(["client_connect", 5000, ip, port, port])
		if throw_at != "connect":
			ops.append(["success_run", success])
			success_ran = true
	if throw_at == "":
		return {"ops": ops, "run_ops": run_ops, "success_ran": success_ran, "handled": false, "run_handled": run_handled, "error": null}
	var handled: bool = false
	if is_connecting:
		ops.append(["net_handle_exception", error])
		handled = true
	return {"ops": ops, "run_ops": run_ops, "success_ran": success_ran, "handled": handled, "run_handled": run_handled, "error": error}


# ArcNetProvider.disconnectClient() (N2893,
# ArcNetProvider.java:237-241): the UDP error-rate
# window resets before the client leg closes, in
# that order; no server state is touched.
static func source_arc_net_provider_disconnect_client_state() -> Dictionary:
	return {"ops": [["client_udp_error_rate_reset"], ["client_close"]], "udp_error_rate_reset": true, "client_closed": true}

# ArcNetProvider.sendClient(Object,boolean) (N2893,
# ArcNetProvider.java:243-255): reliable sends go
# TCP, unreliable UDP; a buffer over/underflow is
# routed to the error display and swallowed so a
# bad send disconnects instead of crashing, while
# any other error propagates.
static func source_arc_net_provider_send_client_state(object: Variant, reliable: bool, send_error: String) -> Dictionary:
	var ops: Array = [["client_send_tcp", object] if reliable else ["client_send_udp", object]]
	if send_error == "":
		return {"ops": ops, "error": null, "shown_error": false}
	if send_error == "BufferOverflowException" or send_error == "BufferUnderflowException":
		ops.append(["show_error", send_error])
		return {"ops": ops, "error": null, "shown_error": true}
	return {"ops": ops, "error": send_error, "shown_error": false}

# ArcNetProvider.pingHost(String,int,Cons,Cons)
# (N2899, ArcNetProvider.java:257-275): direct
# impl result posts valid; on IOException the SRV
# fallback runs only at the default port, each
# record tried in order with failures swallowed,
# first success posts valid and returns; otherwise
# invalid receives the original exception.
static func source_arc_net_provider_ping_host_state(address: String, port: int, vars_port: int, direct: Dictionary, srv_records: Array, valid: Variant, invalid: Variant) -> Dictionary:
	var ops: Array = [["ping_host_impl", address, port]]
	if direct.has("host"):
		ops.append(["post_valid", valid, direct["host"]])
		return {"ops": ops, "posted": "valid", "host": direct["host"], "error": null}
	var original_error: Variant = direct.get("error")
	if port == vars_port:
		ops.append(["srv_records", "_mindustry._tcp." + address])
		for record in srv_records:
			ops.append(["ping_host_impl", record["target"], record["port"]])
			var result: Dictionary = record["result"]
			if result.has("host"):
				ops.append(["post_valid", valid, result["host"]])
				return {"ops": ops, "posted": "valid", "host": result["host"], "error": null}
	ops.append(["post_invalid", invalid, original_error])
	return {"ops": ops, "posted": "invalid", "host": null, "error": original_error}

# ArcNetProvider.pingHostImpl(String,int) (N2899,
# ArcNetProvider.java:277-292): two-byte datagram,
# 2000ms timeout set after send, supplier packet,
# server-data callee result with the destination
# port overwritten onto the host; the socket closes
# on every leg (try-with-resources).
static func source_arc_net_provider_ping_host_impl_state(address: String, port: int, start_millis: int, end_millis: int, packet_data: Array, packet_address: String, read_result: Dictionary, throw_at: String) -> Dictionary:
	var ping_millis: int = end_millis - start_millis
	var ops: Array = [["time_millis", start_millis], ["socket_send", [-2, 1], 2, address, port]]
	if throw_at == "send":
		return {"ops": ops, "host": null, "error": "send", "socket_closed": true, "ping_millis": ping_millis}
	ops.append(["set_so_timeout", 2000])
	ops.append(["packet_supplier_get"])
	ops.append(["socket_receive"])
	if throw_at == "receive":
		return {"ops": ops, "host": null, "error": "receive", "socket_closed": true, "ping_millis": ping_millis}
	ops.append(["read_server_data", ping_millis, packet_address, packet_data])
	if throw_at == "read":
		return {"ops": ops, "host": null, "error": read_result.get("error"), "socket_closed": true, "ping_millis": ping_millis}
	var host: Dictionary = (read_result["host"] as Dictionary).duplicate()
	host["port"] = port
	return {"ops": ops, "host": host, "error": null, "socket_closed": true, "ping_millis": ping_millis}

# ArcNetProvider.discoverServers(Cons,Runnable)
# (N2904, ArcNetProvider.java:295-315): discovery
# runs 3000ms on the multicast group; each packet
# dedupes against found addresses by equality or
# both sides local, parses via the server-data
# callee with elapsed ping, posts the callback
# before recording the address, and any failure
# prints the stack trace without recording, so a
# later packet from the same host retries. The
# done callback posts when discovery ends.
static func source_arc_net_provider_discover_servers_state(callback: Variant, done: Variant, port: int, multicast_group: String, multicast_port: int, start_millis: int, packets: Array) -> Dictionary:
	var ops: Array = [["time_millis", start_millis], ["discover_hosts", port, multicast_group, multicast_port, 3000]]
	var found: Array = []
	var found_addresses: Array = []
	var posted_hosts: Array = []
	var deduped_count: int = 0
	var error_count: int = 0
	for packet in packets:
		var address: String = packet["address"]
		var packet_local: bool = packet["is_local"] == true
		var duplicate: bool = false
		for entry in found:
			if entry["address"] == address or (entry["is_local"] == true and packet_local):
				duplicate = true
				break
		if duplicate:
			ops.append(["packet_deduped", address])
			deduped_count += 1
			continue
		var ping_millis: int = int(packet["now_millis"]) - start_millis
		ops.append(["read_server_data", ping_millis, address, packet["data"]])
		var result: Dictionary = packet["read_result"]
		if not result.has("host"):
			ops.append(["print_stack_trace", result.get("error")])
			error_count += 1
			continue
		ops.append(["post_callback", callback, result["host"]])
		if packet.get("post_error", "") != "":
			ops.append(["print_stack_trace", packet["post_error"]])
			error_count += 1
			continue
		posted_hosts.append(result["host"])
		ops.append(["found_addresses_add", address])
		found.append({"address": address, "is_local": packet_local})
		found_addresses.append(address)
	ops.append(["post_done", done])
	return {"ops": ops, "found_addresses": found_addresses, "posted_hosts": posted_hosts, "deduped_count": deduped_count, "error_count": error_count}


# ArcNetProvider.dispose() (N2893,
# ArcNetProvider.java:317-325): client leg first,
# server leg second, then the client itself; an
# IOException from that last step is ignored,
# anything else propagates.
static func source_arc_net_provider_dispose_state(client_dispose_error: String) -> Dictionary:
	var ops: Array = [["disconnect_client"], ["close_server"], ["client_dispose"]]
	if client_dispose_error == "IOException":
		return {"ops": ops, "error": null, "io_swallowed": true}
	if client_dispose_error == "":
		return {"ops": ops, "error": null, "io_swallowed": false}
	return {"ops": ops, "error": client_dispose_error, "io_swallowed": false}

# ArcNetProvider.getConnections() (ArcNetProvider.java):
# public Iterable<ArcConnection> getConnections(){
# return connections;
# Frame: Pure descriptor frame: returns the connections field itself; the
# frame supplies it as an Array of connection tokens and GD returns the same
# Array by identity, no copy.
static func source_arc_net_provider_get_connections_state(connections: Array) -> Dictionary:
	return {"connections": connections}


# ArcNetProvider.hostServer(int) (N2893,
# ArcNetProvider.java:332-346): connections clear
# before the bind, and the bind uses the same port
# for both legs; a bind failure leaves the clear
# done but no thread. On success a daemon thread
# runs the server; a closed-selector failure in
# that thread is swallowed, any other throwable is
# rethrown to the app.
static func source_arc_net_provider_host_server_state(port: int, bind_error: String, run_error: String) -> Dictionary:
	var ops: Array = [["connections_clear"], ["server_bind", port, port]]
	if bind_error != "":
		return {"ops": ops, "error": bind_error, "thread_started": false, "run_error_handling": "not_started"}
	ops.append(["thread_create", "Net Server"])
	ops.append(["thread_set_daemon", true])
	ops.append(["thread_start"])
	var handling := "none"
	if run_error == "ClosedSelectorException":
		handling = "swallowed"
	elif run_error != "":
		handling = "throw_app_exception"
	return {"ops": ops, "error": null, "thread_started": true, "run_error_handling": handling}

# ArcNetProvider.closeServer() (N2893,
# ArcNetProvider.java:348-352): connections clear
# immediately, but the stop itself is only
# submitted to the main executor -- it does not
# run inline on this call.
static func source_arc_net_provider_close_server_state() -> Dictionary:
	return {"ops": [["connections_clear"], ["submit_server_stop"]], "connections": [], "stop_submitted": true}

# ArcNetProvider.ArcConnection.sendStream (N2900,
# ArcNetProvider.java:369-392): stream descriptor.
# The sender listener uses 1024-byte chunks; start
# stamps the begin packet with the available total
# and packet type, sends it, and only then reads
# back the assigned id for wrapping later chunks.
static func source_arc_net_provider_arc_connection_send_stream_state(stream: Variant, available: int, packet_id: int, begin_id: int, chunks: Array) -> Dictionary:
	var ops: Array = [["add_listener", "input_stream_sender", stream, 1024], ["stream_begin", available, packet_id], ["send_tcp_begin"], ["read_begin_id", begin_id]]
	for chunk in chunks:
		ops.append(["stream_chunk", begin_id, chunk])
	return {"ops": ops, "listener_chunk_size": 1024, "begin_total": available, "begin_type": packet_id, "stream_id": begin_id, "chunk_count": chunks.size()}

# ArcNetProvider.ArcConnection.send (N2900,
# ArcNetProvider.java:394-413): a disconnected
# connection silently drops the packet; reliable
# goes over TCP, unreliable over UDP. A send error
# is caught, logged, closes the connection with
# the error reason, and removes the arbitrary data
# from the provider list only when it is itself
# one of these connections.
static func source_arc_net_provider_arc_connection_send_state(object: Variant, reliable: bool, connected: bool, send_error: String, arbitrary_data: Variant, arbitrary_is_arc_connection: bool, connections: Array) -> Dictionary:
	var remaining: Array = connections.duplicate()
	if not connected:
		return {"ops": [], "sent": false, "closed": false, "remaining_connections": remaining, "error": null}
	var ops: Array = [["send_tcp", object] if reliable else ["send_udp", object]]
	if send_error == "":
		return {"ops": ops, "sent": true, "closed": false, "remaining_connections": remaining, "error": null}
	ops.append(["log_err", send_error])
	ops.append(["log_info", "Error sending packet. Disconnecting invalid client!"])
	ops.append(["connection_close", "error"])
	if arbitrary_is_arc_connection:
		for i in range(remaining.size()):
			if is_same(remaining[i], arbitrary_data):
				remaining.remove_at(i)
				break
		ops.append(["connections_remove", arbitrary_data])
	return {"ops": ops, "sent": false, "closed": true, "remaining_connections": remaining, "error": send_error}

# ArcNetProvider.ArcConnection.close() (N2893,
# ArcNetProvider.java:415-418): a connected
# connection closes with the closed reason; an
# already-disconnected one is a pure no-op.
static func source_arc_net_provider_arc_connection_close_state(connected: bool) -> Dictionary:
	if connected:
		return {"ops": [["connection_close", "closed"]], "closed": true}
	return {"ops": [], "closed": false}

# ArcNetProvider.PacketSerializer.read (N2891,
# ArcNetProvider.java:435-482): stream descriptor.
# Zero limit returns null; id -2 delegates to the
# framework reader (callee result); otherwise the
# packet is created, endpoint-checked, then either
# copied raw (compression byte 0) advancing only by
# bytes the packet actually read, or decompressed
# (any nonzero byte) advancing to the limit. The
# length short is masked unsigned. The debug flag
# is a compile-time false constant upstream, so its
# branches are dead and produce no ops.
static func source_arc_net_provider_packet_serializer_read_state(buffer_limit: int, buffer_position: int, packet_id: int, framework_result: Variant, packet: Variant, packet_class: String, allow: bool, is_server: bool, length_short: int, compression: int, packet_read_position: int, throw_at: int, throw_error: String) -> Dictionary:
	if buffer_limit == 0:
		return {"ops": [], "result": null, "error": null, "final_position": buffer_position, "length": null}
	var id: int = wrapi(packet_id, -128, 128)
	if id == -2:
		return {"ops": [["read_framework"]], "result": framework_result, "error": null, "final_position": null, "length": null}
	var ops: Array = [["new_packet", id]]
	if packet == null:
		return {"ops": ops, "result": null, "error": "NullPointerException", "final_position": null, "length": null}
	ops.append(["allow", is_server])
	if not allow:
		return {"ops": ops, "result": null, "error": "RuntimeException: Invalid packet type for endpoint: " + packet_class, "final_position": null, "length": null}
	var length: int = wrapi(length_short, -32768, 32768) & 0xffff
	var compression_byte: int = wrapi(compression, -128, 128)
	ops.append(["get_short", length])
	ops.append(["get_compression", compression_byte])
	var final_position: Variant
	if compression_byte == 0:
		ops.append(["copy", length])
		ops.append(["packet_read", packet, length])
		ops.append(["advance", packet_read_position])
		final_position = buffer_position + 4 + packet_read_position
	else:
		var compressed_length: int = buffer_limit - (buffer_position + 4)
		ops.append(["decompress", compressed_length, length])
		ops.append(["packet_read", packet, length])
		ops.append(["advance", compressed_length])
		final_position = buffer_limit
	if throw_at >= 0 and throw_at < ops.size():
		return {"ops": ops.slice(0, throw_at + 1), "result": null, "error": throw_error, "final_position": null, "length": length}
	return {"ops": ops, "result": packet, "error": null, "final_position": final_position, "length": length}


# ArcNetProvider.PacketSerializer.write (N2891,
# ArcNetProvider.java:485-534): stream descriptor.
# Raw buffers pass through; framework messages get
# the -2 prefix byte then the framework writer
# (callee result); packets write id byte, body into
# the temp buffer, short length, then direct bytes
# when length < 36 or the packet is a stream chunk,
# else a compression byte 1 plus compressed data.
# The short length wraps: a body over 32767 makes
# length negative, which still takes the direct
# branch and throws on the byte copy.
static func source_arc_net_provider_packet_serializer_write_state(kind: String, raw: Variant, raw_remaining: int, msg: Variant, framework_written: int, pack: Variant, pack_class: String, packet_id: int, temp_position: int, is_stream_chunk: bool, compressed_written: int, buffer_position: int, throw_at: int, throw_error: String) -> Dictionary:
	if kind == "raw":
		return {"ops": [["put_raw", raw]], "error": null, "final_position": buffer_position + raw_remaining, "length": null}
	if kind == "framework":
		return {"ops": [["put_byte", -2], ["write_framework", msg]], "error": null, "final_position": buffer_position + 1 + framework_written, "length": null}
	if kind != "packet":
		return {"ops": [], "error": "RuntimeException: All sent objects must extend Packet! Class: " + pack_class, "final_position": buffer_position, "length": null}
	if packet_id == -1:
		return {"ops": [], "error": "ArcRuntimeException: Unknown packet type: " + pack_class, "final_position": buffer_position, "length": null}
	var id: int = wrapi(packet_id, -128, 128)
	var length: int = wrapi(temp_position, -32768, 32768)
	var ops: Array = [["put_byte", id], ["pack_write", pack], ["put_short", length]]
	var error: Variant = null
	var final_position: Variant
	if length < 36 or is_stream_chunk:
		ops.append(["put_byte", 0])
		ops.append(["put_bytes", length])
		if length < 0:
			error = "IndexOutOfBoundsException"
			final_position = null
		else:
			final_position = buffer_position + 4 + length
	else:
		ops.append(["put_byte", 1])
		ops.append(["compress", temp_position, compressed_written])
		final_position = buffer_position + 4 + compressed_written
	if error == null and throw_at >= 0 and throw_at < ops.size():
		return {"ops": ops.slice(0, throw_at + 1), "error": throw_error, "final_position": null, "length": length}
	return {"ops": ops, "error": error, "final_position": final_position, "length": length}


# ArcNetProvider.PacketSerializer.writeFramework
# (N2894, ArcNetProvider.java:536-552): stream
# descriptor. Type byte 0 ping (int id, reply byte
# 1/0), 1 discover host, 2 keep alive, 3 register
# UDP and 4 register TCP (int connection id). The
# -2 prefix belongs to the caller, not here. An
# unrecognized message kind falls through every
# branch and writes nothing, silently -- unlike
# the reader, which throws on an unknown id.
static func source_arc_net_provider_packet_serializer_write_framework_state(kind: String, ping_id: int, is_reply: bool, connection_id: int, buffer_position: int, throw_at: int, throw_error: String) -> Dictionary:
	var ops: Array = []
	if kind == "ping":
		ops = [["put_byte", 0], ["put_int", wrapi(ping_id, -2147483648, 2147483648)], ["put_byte", 1 if is_reply else 0]]
	elif kind == "discover_host":
		ops = [["put_byte", 1]]
	elif kind == "keep_alive":
		ops = [["put_byte", 2]]
	elif kind == "register_udp":
		ops = [["put_byte", 3], ["put_int", wrapi(connection_id, -2147483648, 2147483648)]]
	elif kind == "register_tcp":
		ops = [["put_byte", 4], ["put_int", wrapi(connection_id, -2147483648, 2147483648)]]
	var written: int = 0
	for op in ops:
		written += 4 if op[0] == "put_int" else 1
	if throw_at >= 0 and throw_at < ops.size():
		return {"ops": ops.slice(0, throw_at + 1), "error": throw_error, "written": null, "final_position": null}
	return {"ops": ops, "error": null, "written": written, "final_position": buffer_position + written}


# ArcNetProvider.PacketSerializer.readFramework
# (N2894, ArcNetProvider.java:554-577): stream
# descriptor. The -2 prefix was already consumed
# by the caller. Id 0 ping (int id, reply only
# when the byte is exactly 1), 1/2 return the
# shared discover-host / keep-alive singletons,
# 3/4 register UDP/TCP with an int connection id.
# Any other id throws after consuming that byte.
static func source_arc_net_provider_packet_serializer_read_framework_state(framework_id: int, ping_id: int, is_reply_byte: int, connection_id: int, buffer_position: int, throw_at: int, throw_error: String) -> Dictionary:
	var id: int = wrapi(framework_id, -128, 128)
	var ops: Array = [["get_byte", id]]
	var result: Variant = null
	var error: Variant = null
	var consumed: int = 1
	if id == 0:
		var reply_byte: int = wrapi(is_reply_byte, -128, 128)
		ops.append(["get_int", wrapi(ping_id, -2147483648, 2147483648)])
		ops.append(["get_byte", reply_byte])
		result = {"kind": "ping", "id": wrapi(ping_id, -2147483648, 2147483648), "is_reply": reply_byte == 1, "singleton": false}
		consumed = 6
	elif id == 1:
		result = {"kind": "discover_host", "singleton": true}
	elif id == 2:
		result = {"kind": "keep_alive", "singleton": true}
	elif id == 3:
		ops.append(["get_int", wrapi(connection_id, -2147483648, 2147483648)])
		result = {"kind": "register_udp", "connection_id": wrapi(connection_id, -2147483648, 2147483648), "singleton": false}
		consumed = 5
	elif id == 4:
		ops.append(["get_int", wrapi(connection_id, -2147483648, 2147483648)])
		result = {"kind": "register_tcp", "connection_id": wrapi(connection_id, -2147483648, 2147483648), "singleton": false}
		consumed = 5
	else:
		error = "RuntimeException: Unknown framework message!"
	if throw_at >= 0 and throw_at < ops.size():
		return {"ops": ops.slice(0, throw_at + 1), "result": null, "error": throw_error, "final_position": null}
	return {"ops": ops, "result": result, "error": error, "final_position": buffer_position + consumed}


# NetServer.VoteSession.vote(Player, int) (NetServer.java:1321-1333):
# Frame: voted is the session ObjectIntMap as a Dictionary keyed by uuid
# and lastIP strings; lastVote is the bitwise OR of the uuid and lastIP
# entries (missing = 0), votes -= lastVote then += d, and both keys
# store d. The frame returns an updated copy; the input map is not
# mutated. The sendMessage text is built in GD with the votesRequired
# sibling delegate for the threshold, and checkPass is delegated to the
# same-slice sibling below. NetServer Tier A/B stays on the VM line;
# this method was slotted in research C8-36 and is not part of the net
# Tier-C transfer to the Windows line.
static func source_net_server_vote_session_vote_state(voted: Dictionary, votes: int, player_uuid: String, player_last_ip: String, player_name: String, target_name: String, target_uuid: String, d: int, player_count: int, players: Array, kick_duration: int) -> Dictionary:
	var last_vote: int = int(voted.get(player_uuid, 0)) | int(voted.get(player_last_ip, 0))
	var new_votes: int = votes - last_vote + d
	var new_voted: Dictionary = voted.duplicate()
	new_voted[player_uuid] = d
	new_voted[player_last_ip] = d
	var required: int = int(source_net_server_votes_required_state(player_count).get("votes_required", 0))
	var message: String = "[lightgray]" + player_name + "[lightgray] has voted on kicking[orange] " + target_name + "[lightgray].[accent] (" + str(new_votes) + "/" + str(required) + ")\n[lightgray]Type[orange] /vote <y/n>[] to agree."
	var pass_result: Dictionary = source_net_server_vote_session_check_pass_state(new_votes, player_count, target_name, target_uuid, players, kick_duration)
	return {"voted": new_voted, "votes": new_votes, "message": message, "passed": pass_result.get("passed", false), "ops": pass_result.get("ops", []), "currently_kicking_cleared": pass_result.get("currently_kicking_cleared", false), "task_cancelled": pass_result.get("task_cancelled", false)}


# NetServer.VoteSession.checkPass() (NetServer.java:1335-1344):
# Frame: passes when votes >= votesRequired (sibling delegate); on pass
# the message is built in GD (kick_duration / 60 truncating int
# division), every player uuid equal to the target uuid emits a kick op
# with reason vote and kick_duration * 1000 ms in list order, and the
# currentlyKicking clear + task cancel are flags. Below threshold the
# message is null and there are no ops. NetServer Tier A/B stays on the
# VM line; not part of the net Tier-C transfer.
static func source_net_server_vote_session_check_pass_state(votes: int, player_count: int, target_name: String, target_uuid: String, players: Array, kick_duration: int) -> Dictionary:
	var required: int = int(source_net_server_votes_required_state(player_count).get("votes_required", 0))
	if votes >= required:
		var ops: Array = []
		for uuid in players:
			if uuid == target_uuid:
				ops.append(["kick", uuid, "vote", kick_duration * 1000])
		var message: String = "[orange]Vote passed.[scarlet] " + target_name + "[orange] will be banned from the server for " + str(kick_duration / 60) + " minutes."
		return {"passed": true, "message": message, "ops": ops, "currently_kicking_cleared": true, "task_cancelled": true}
	return {"passed": false, "message": null, "ops": [], "currently_kicking_cleared": false, "task_cancelled": false}


# WorldReloader.begin (N2906, WorldReloader.java:17-42):
# descriptor frame. Group players are identity plus
# is_local descriptors in iteration order; the stored
# players list is identity descriptors. An already
# began instance returns before either net check is
# evaluated, keeping was_server and the stored list.
# The server leg clears the stored list, collects
# every non-local player with a clear-unit op each,
# then logic reset and the world-data-begin call; the
# client leg resets net only for a client but always
# resets logic, and never clears the stored list, so
# a stale list survives. began ends true on both legs
# and is never reset anywhere, so a second begin on
# the same instance is a permanent no-op.
static func source_world_reloader_begin_state(began: bool, was_server: bool, players: Array, group_players: Array, net_server: bool, net_client: bool) -> Dictionary:
	if began == true:
		return {"ops": [], "began": true, "was_server": was_server, "players": players, "net_server_evaluated": false, "net_client_evaluated": false}
	if net_server == true:
		var ops: Array = [["players_clear"]]
		var collected: Array = []
		for entry in group_players:
			if entry.get("is_local") == true:
				continue
			collected.append(entry.get("player"))
			ops.append(["players_add", entry.get("player")])
			ops.append(["clear_unit", entry.get("player")])
		ops.append(["logic_reset"])
		ops.append(["world_data_begin"])
		return {"ops": ops, "began": true, "was_server": true, "players": collected, "net_server_evaluated": true, "net_client_evaluated": false}
	var client_ops: Array = []
	if net_client == true:
		client_ops.append(["net_reset"])
	client_ops.append(["logic_reset"])
	return {"ops": client_ops, "began": true, "was_server": false, "players": players, "net_server_evaluated": true, "net_client_evaluated": true}


# WorldReloader.end (N2906, WorldReloader.java:46-60):
# descriptor frame. Stored players are identity, con,
# admin and assigned_team descriptors in list order;
# assigned_team is the assignTeam callee result. A
# non-server instance does nothing and never reads
# the pvp flag. Each player with a connection is
# reset, gets the saved admin flag back, in pvp is
# assigned a team with the whole stored identity list
# as the iterable argument, then receives world and
# assets; null-connection players are skipped before
# the pvp flag is read. began, was_server and the
# stored list pass through untouched.
static func source_world_reloader_end_state(was_server: bool, began: bool, players: Array, pvp: bool) -> Dictionary:
	var identities: Array = []
	for entry in players:
		identities.append(entry.get("player"))
	if was_server != true:
		return {"ops": [], "processed": [], "skipped": [], "admin_after": [], "teams": [], "pvp_evaluated": false, "began": began, "was_server": was_server, "players": identities}
	var ops: Array = []
	var processed: Array = []
	var skipped: Array = []
	var admin_after: Array = []
	var teams: Array = []
	var pvp_evaluated: bool = false
	for entry in players:
		if entry.get("con") == null:
			skipped.append(entry.get("player"))
			continue
		var was_admin: bool = entry.get("admin") == true
		processed.append(entry.get("player"))
		admin_after.append([entry.get("player"), was_admin])
		ops.append(["player_reset", entry.get("player")])
		ops.append(["set_admin", entry.get("player"), was_admin])
		pvp_evaluated = true
		if pvp == true:
			teams.append([entry.get("player"), entry.get("assigned_team")])
			ops.append(["assign_team", entry.get("player"), entry.get("assigned_team"), identities])
		ops.append(["send_world_and_assets", entry.get("player")])
	return {"ops": ops, "processed": processed, "skipped": skipped, "admin_after": admin_after, "teams": teams, "pvp_evaluated": pvp_evaluated, "began": began, "was_server": was_server, "players": identities}
