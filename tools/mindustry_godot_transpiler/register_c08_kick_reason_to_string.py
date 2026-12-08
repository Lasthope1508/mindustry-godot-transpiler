"""Register Packets.KickReason.toString() (N2630, bundled).

Packets.KickReason.toString() (core/src/mindustry/net/Packets.java) is one of the ten
bundled methods of N2630 (batch C8-30,
C8-28 SLOT-A12, Tier A, draft section 4 -- the
whole net singles bundle bundles into 1 slice
number: same frame style, canonical-only
java_source; N2630 ports Packets.KickReason.toString() + Packets.KickReason.extraText() + NetConnection.isConnected() + Administration.debug() + ArcNetProvider.ArcConnection.isConnected() + BeControl.active() + BeControl.isUpdateAvailable() + ServerGroup.hidden() + ServerGroup.favorite() + ServerGroup.key()):
        public String toString(){
            return Core.bundle.get("server.kicked." + name());

Bundled-slice note: this script registers ONLY
the Packets.KickReason.toString(). The other nine methods have
their own register scripts and merge into the
SAME N2630 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N1999 precedent); the merge
is idempotent and order preserving, so the scripts
run in draft order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/Packets.java'
PROOF = '/root/C08KickReasonToStringProof'
OWNER = 'SourceNetState.source_kick_reason_to_string_state'
TESTS = [
    "test_c08_kick_reason_to_string_registration",
    "test_all_c08_kick_reason_to_string_input_evidence_is_exact",
    "test_kick_reason_to_string_state",
    "test_reference_graph_and_actual_c08_kick_reason_to_string"
]
# The slice sources the N2630 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/net/Packets.java',
]
EXACT_EXPRS = [
    "        public String toString(){",
    "            return Core.bundle.get(\"server.kicked.\" + name());",
    "    public enum KickReason{"
]
JAVA_METHOD = 'Packets.KickReason.toString()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    "Packets.KickReason.toString() Windows Godot proof -- debt in GOAL.md section 5: the N2630 proof runs headless on Linux here and waits for a Windows Godot run.",
    "Packets.KickReason.toString() is CLEAN, verified by the main thread (2026-12-08), no twin-register needed: java_method `Packets.KickReason.toString()` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_kick_reason_to_string_state` symbols before this slice. No GD function computes this yet.",
    "The other nine N2630 methods (Packets.KickReason.extraText(), NetConnection.isConnected(), Administration.debug(), ArcNetProvider.ArcConnection.isConnected(), BeControl.active(), BeControl.isUpdateAvailable(), ServerGroup.hidden(), ServerGroup.favorite(), ServerGroup.key()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Packets.KickReason.toString().",
    "Bundle lookup precomputed by the frame: the GD function only wraps the already-resolved localized string in the envelope. The 16 KickReason values are declared in Packets.java:17-19 in the order kick, clientOutdated, serverOutdated, banned, gameover, recentKick, nameInUse, idInUse, nameEmpty, customClient, serverClose, vote, typeMismatch, whitelist, playerLimit, serverRestarting (the same order readKick uses in N2622).",
    "The six twin-pending Packets methods (Connect/Disconnect/ConnectPacket.getPriority(), StreamBegin/StreamChunk.allow(boolean), AssetStream.incremental()) are NOT in this slice -- twin-pending via N2602, they need explicit twin-register approval."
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
        'reason_name': a('String', 'name()', 'The KickReason enum name (Packets.java:36, `name()`): it selects which "server.kicked.<name>" bundle key the frame read.'),
        'localized': a('String', 'Core.bundle.get("server.kicked." + name())', 'The already-resolved bundle string for this reason (Packets.java:36): the frame read it, GD only wraps it.'),
    }
    method_outputs = {
        'to_string': a('String', 'Core.bundle.get("server.kicked." + name())', 'The localized kick message (Packets.java:35-36, `return Core.bundle.get("server.kicked." + name());`): a real String.'),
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
        ('N2630', OWNER, 'source_kick_reason_to_string_state', JAVA_FILE, 'mindustry.net.Packets', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            # Zero params: skip the input schema entirely (the
            # N2486/N2422 precedent) -- an empty keys object fails
            # state-schema validation.
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Packets.KickReason.toString() state from core/src/mindustry/net/Packets.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Packets.KickReason.toString() state from core/src/mindustry/net/Packets.java.'))
        all_names.extend(names)

    # The N2630 ledger entry is shared by the ten bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2630', {})
    source_symbols.upsert_source_slice(GODOT, 'N2630', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.net.Packets'),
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
