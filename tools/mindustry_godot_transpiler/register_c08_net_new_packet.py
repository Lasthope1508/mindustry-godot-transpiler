"""Register Net.newPacket(byte) (N2614, bundled).

Net.newPacket(byte) (Net.java:78-79) is one of the
eight bundled methods of N2614 (batch C8-27
SLOT-A4, Tier A: Net x4, DataManager x3,
Administration x1):
    public static <T extends Packet> T newPacket(byte id){
        return ((Prov<T>)packetProvs.get(id & 0xff)).get();
on `public class Net` (Net.java:24).
Frame: packetProvs holds live packet providers; no live packet is created in GD. The frame supplies the provider type names by packet index (packet_types) already resolved -- the GD function applies the id & 0xff mask and the lookup and returns the packet-dict frame for that type.
GD home: SourceNetState.gd (EXISTING -- appended after the N2612 NetClient + NetServer section, Java order within the Net class) (canonical-only -- the
java_source has no "/type/" segment, nothing
mirrors into the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD beeb14b9 (2026-12-08)
that the java_method is 0-hit in the ledger
(whitespace-normalized), the decl+return pair
is 0-hit in every slice's exact_exprs, the
registry has no sibling symbol for this
method and the GD symbol is 0-hit before this
slice.

Bundled-slice note: this script registers ONLY
Net.newPacket(byte). The other seven methods of
the bundle have their own register scripts and
merge into the SAME N2614 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent
and order preserving, so the scripts run in
bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/Net.java'
PROOF = '/root/C08NetNewPacketProof'
OWNER = 'SourceNetState.source_net_new_packet_state'
TESTS = [
    'test_c08_net_new_packet_registration',
    'test_all_c08_net_new_packet_input_evidence_is_exact',
    'test_net_new_packet_state',
    'test_reference_graph_and_actual_c08_net_new_packet'
]
# The slice sources the N2614 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/net/Net.java',
]
DECL = '    public static <T extends Packet> T newPacket(byte id){'
FORMULA = '        return ((Prov<T>)packetProvs.get(id & 0xff)).get();'
EXACT_EXPRS = [
    DECL,
    FORMULA,
    'public class Net{',
]
JAVA_METHOD = 'Net.newPacket(byte)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Net.newPacket(byte) Windows Godot proof -- debt in GOAL.md section 5: the N2614 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Net.newPacket(byte) is CLEAN, verified by the main thread (2026-12-08, HEAD beeb14b9): java_method 0-hit (whitespace-normalized), the decl+return pair 0-hit in ledger exact_exprs, the registry has no sibling symbol and the GD symbol is 0-hit. No twin-register needed. The closing `    }` and the class line in EXACT_EXPRS are generic literals shared by many slices -- not twins (the pair decides, the N2493 precedent).',
    'Frame (C8-27 SLOT-A4): packetProvs holds live packet providers; no live packet is created in GD. The frame supplies the provider type names by packet index (packet_types) already resolved -- the GD function applies the id & 0xff mask and the lookup and returns the packet-dict frame for that type.',
    'Bundled-slice note: this script registers ONLY Net.newPacket(byte). The other seven methods of the N2614 bundle have their own register scripts and merge into the SAME N2614 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'Frame decision (recorded per the main-thread brief): the raw packet_id is passed in and GD applies id & 0xff and indexes the precomputed packet_types table, keeping the mask and lookup of the Java body in GD. The C8-27 draft sketched a single pre-resolved packet_type String; the table form is used instead so the body stays honest. The proof pins 257 -> index 1 and -254 -> index 2.'
]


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
        'packet_id': a('int', FORMULA, 'The raw byte id argument (Net.java:78-79), passed unmasked: the GD function applies the body mask id & 0xff itself.'),
        'packet_types': a('Array', FORMULA, 'The packetProvs provider type names by packet index (Net.java:79), precomputed by the frame: packet_types[i] is the type name of the packet registered with id i.'),
    }
    method_outputs = {
        'packet': a('Dictionary', FORMULA, 'The packet-dict frame for ((Prov<T>)packetProvs.get(id & 0xff)).get() (Net.java:79): {"type": the type name at the masked index} -- no live packet object.'),
    }
    return method_inputs, method_outputs


def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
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
        ('N2614', OWNER, 'source_net_new_packet_state', JAVA_FILE, 'mindustry.net.Net', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Net.newPacket(byte) state from Net.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Net.newPacket(byte) state from Net.java.'))
        all_names.extend(names)

    # The N2614 ledger entry is shared by the eight bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2614', {})
    source_symbols.upsert_source_slice(GODOT, 'N2614', dict(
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
