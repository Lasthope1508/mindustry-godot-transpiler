"""Net.registerPacket(Prov<T>) register (N2698, bundled).

Net.registerPacket(Prov<T>) (core/src/mindustry/net/Net.java) is one of the ten bundled
methods of N2698 (batch C8-44, C8-34 SLOT-A3, Tier A, CANONICAL-ONLY).
Frame (draft C8-34 SLOT-A3): Registration frame: packet_provs/packet_classes/packet_to_id are the static registry collections mutated in place; cons_token is the Prov token, never invoked, and packet_class the precomputed cons.get().getClass() name. id is the size before adding; a duplicate class overwrites packet_to_id but still appends, exactly like Java.

NOT a twin-register: java_method `Net.registerPacket(Prov<T>)` is 0-hit in the ledger (exact, shorthand and raw-type forms) and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_net_register_packet_state` symbols before this slice. No twin-register needed.
The class line is decl-share, not a body twin. One slice source
for the method itself: core/src/mindustry/net/Net.java.

Bundled-slice note: this script registers ONLY Net.registerPacket(Prov<T>). The other
nine methods of N2698 (MapIO.isImage(Fi); SaveIO.readHeader(DataInput); Scripts.log(String, String); Scripts.log(LogLevel, String, String); ContentParser.warn(String, Object...); ContentParser.warnContext(Content, Fi, String, Object...); ArcNetProvider.isLocal(InetAddress); NetConnection.kickDisconnect(); Administration.getCreateInfo(String)) have their own register scripts
and merge into the SAME N2698 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/Net.java'
PROOF = '/root/C08NetRegisterPacketProof'
OWNER = 'SourceNetState.source_net_register_packet_state'
TESTS = ['test_c08_net_register_packet_registration', 'test_all_c08_net_register_packet_input_evidence_is_exact', 'test_net_register_packet_state', 'test_reference_graph_and_actual_c08_net_register_packet']
SLICE_SOURCES = ['core/src/mindustry/net/Net.java']
EXACT_EXPRS = ['public class Net{', '    public static <T extends Packet> int registerPacket(Prov<T> cons){', '        int id = packetProvs.size;', '        packetProvs.add(cons);', '        var t = cons.get();', '        packetClasses.add(t.getClass());', '        packetToId.put(t.getClass(), id);', '        return id;']
JAVA_METHOD = 'Net.registerPacket(Prov<T>)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Net.registerPacket(Prov<T>) Windows Godot proof -- debt in GOAL.md section 5: the N2698 proof runs headless on Linux here and waits for a Windows Godot run.', 'Net.registerPacket(Prov<T>) is CLEAN, verified at HEAD 81275c09: java_method `Net.registerPacket(Prov<T>)` is 0-hit in the ledger (exact, shorthand and raw-type forms) and every distinctive body line is 0-hit in ledger exact_exprs (generic lines shared with other methods and the class line are decl-share, not twins), so the decl+body pair is clean. The registry has 0 `source_net_register_packet_state` symbols before this slice. No twin-register needed.', 'Frame (C8-34 SLOT-A3): Registration frame: packet_provs/packet_classes/packet_to_id are the static registry collections mutated in place; cons_token is the Prov token, never invoked, and packet_class the precomputed cons.get().getClass() name. id is the size before adding; a duplicate class overwrites packet_to_id but still appends, exactly like Java.', 'The other nine methods of the N2698 bundle (MapIO.isImage(Fi); SaveIO.readHeader(DataInput); Scripts.log(String, String); Scripts.log(LogLevel, String, String); ContentParser.warn(String, Object...); ContentParser.warnContext(Content, Fi, String, Object...); ArcNetProvider.isLocal(InetAddress); NetConnection.kickDisconnect(); Administration.getCreateInfo(String)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Net.registerPacket(Prov<T>).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2698.']


def _merge_combined(existing, own):
    parts = [part for part in (existing or '').split('; ') if part]
    if own not in parts:
        parts.append(own)
    return '; '.join(parts)


def _merge_list(existing, own_items):
    merged = list(existing or [])
    for item in own_items:
        if item not in merged:
            merged.append(item)
    return merged


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'packet_provs': a('Array', '        packetProvs.add(cons);', 'Static packetProvs registry as an Array of provider tokens; mutated in place.'),
        'packet_classes': a('Array', '        packetClasses.add(t.getClass());', 'Static packetClasses registry as an Array of class name tokens; mutated in place.'),
        'packet_to_id': a('Dictionary', '        packetToId.put(t.getClass(), id);', 'Static packetToId map class name to id; mutated in place, duplicate class overwritten.'),
        'cons_token': a('Variant', '    public static <T extends Packet> int registerPacket(Prov<T> cons){', 'Provider token; registered, never invoked.'),
        'packet_class': a('String', '        var t = cons.get();', 'Precomputed class name of cons.get().getClass().'),
    }
    method_outputs = {
        'id': a('int', '        int id = packetProvs.size;', 'Assigned packet id, the registry size before adding.'),
        'packet_provs': a('Array', '        packetProvs.add(cons);', 'Same packet_provs Array with the provider appended.'),
        'packet_classes': a('Array', '        packetClasses.add(t.getClass());', 'Same packet_classes Array with the class appended.'),
        'packet_to_id': a('Dictionary', '        packetToId.put(t.getClass(), id);', 'Same packet_to_id Dictionary with the class mapped to the new id.'),
    }
    return method_inputs, method_outputs


def verify():
    upstream = {}
    for source in SLICE_SOURCES:
        upstream[source] = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
    missing = []
    for expr in EXACT_EXPRS:
        if not any(expr in text for text in upstream.values()):
            missing.append(expr)
    inputs_outputs = definitions()
    total = len(EXACT_EXPRS)
    for keys in inputs_outputs:
        total += len(keys)
        for field, meta in keys.items():
            source = meta['java_source']
            text = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
            if meta['java_expr'] not in text:
                missing.append('%s: %s' % (field, meta['java_expr']))
    if missing:
        for expr in missing:
            print('MISSING: %s' % expr)
        print('%d/%d exprs present' % (total - len(missing), total))
        return 1
    print('%d/%d exprs present' % (total, total))
    return 0


def main():
    symbols = {}
    method_inputs, method_outputs = definitions()

    entries = [
        ('N2698', OWNER, 'source_net_register_packet', JAVA_FILE, 'mindustry.net.Net', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Net.registerPacket(Prov<T>) state from Net.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Net.registerPacket(Prov<T>) state from Net.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2698', {})
    source_symbols.upsert_source_slice(GODOT, 'N2698', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.net.Net'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), OWNER),
        exact_exprs=_merge_list(existing.get('exact_exprs', []), EXACT_EXPRS),
        source_symbols=_merge_list(existing.get('source_symbols', []), all_names),
        tests=_merge_list(existing.get('tests', []), TESTS),
        runtime_proof=_merge_combined(existing.get('runtime_proof', ''), PROOF),
        deferred_exprs=_merge_list(existing.get('deferred_exprs', []), DEFERRED),
    ))

    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.write_source_symbol_audit_report(GODOT)
    manifest = json.loads((GODOT / 'src/generated/source_ssot_modules.json').read_text(encoding='utf-8'))
    modules = manifest['modules']
    new_owners = {definition[1] for definition in entries}
    for name, module in modules.items():
        if module.get('canonical_module') == 'api_contracts':
            selected = source_ssot.build_extension_shard(GODOT, name)[module['root_key']]
            if new_owners.intersection(selected):
                optional = module.setdefault('optional_mirror_fields', [])
                if 'return_type' not in optional:
                    optional.append('return_type')
    source_ssot.write_registered_json(GODOT, 'module_manifest', manifest)
    for canonical in ['slice_ledger', 'api_contracts', 'state_schema', 'registry', 'audit_report', 'module_manifest']:
        for name, module in modules.items():
            if module.get('canonical_module') == canonical:
                source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))


if __name__ == '__main__':
    if '--verify' in sys.argv:
        sys.exit(verify())
    main()
