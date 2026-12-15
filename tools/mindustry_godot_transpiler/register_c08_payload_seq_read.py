"""PayloadSeq.read(Reads) (N2799, bundled).

PayloadSeq.read(Reads) is one of the six PayloadSeq/MapLocales/
UnlockableContent methods of N2799 (research C8-39
SLOT-B4, Tier B, MIRROR -- the bundle java_source
contains /type/ via PayloadSeq and MapLocales).

Frame: stream/Json descriptor frame confirmed by the main thread at numbering 2026-12-16 (research C8-39 SLOT-B4, precedent stream-descriptor N2778-N2781/N2795/N2796): PayloadSeq write/read are stream ops in Java order with the negated-size format marker; MapLocales write/read are Json descriptor ops; UnlockableContent setStats/createIcons are the empty base bodies. PayloadSeq.read calls the sibling add of the twin-pending family (N2130/N2131): the add leg is modeled as an add-op inside the read descriptor only, PayloadSeq.add itself is NOT slotted or ported.

GD home: SourceContentRegistryRuntimeState.gd;
functions inserted in Java order after source_payload_seq_write_state, before source_item_seq_check_negative_state. MIRROR:
the bundle java_source contains /type/, so after all
six register scripts run, the merged contract keyed
by the '; '-joined godot_owner of ALL bundle owners
(including the ctype UnlockableContent owners) is
created manually (upsert_source_api_contract + shard
rebuild, slices shard before contracts shard) -- it
does not auto-generate from this script.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 72887792 (2026-12-16) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
and prefix forms checked; the generic short amount line also appears in TypeIO N2654, another class, not a decl+body pair), the decl+body
pair 0-hit in every slice's exact_exprs, the registry
has 0 `source_payload_seq_read_state` symbols, planned files
absent, and the GD symbol 0-hit before this slice.
Second of the six N2799 bundled methods, in Java order after write (Java 86).

Bundled-slice note: this script registers ONLY
PayloadSeq.read(Reads). The other five methods of the bundle have
their own register scripts and merge into the SAME
N2799 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N2701 precedent); the merge is idempotent
and order preserving, so the scripts run in bundle
order and any single run leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/PayloadSeq.java'
JAVA_CLASS = 'mindustry.type.PayloadSeq'
PROOF = '/root/C08PayloadSeqReadProof'
OWNER = 'SourceContentRegistryRuntimeState.source_payload_seq_read_state'
PREFIX = 'source_payload_seq_read_state'
TESTS = ['test_c08_payload_seq_read_registration', 'test_all_c08_payload_seq_read_input_evidence_is_exact', 'test_payload_seq_read_state', 'test_reference_graph_and_actual_c08_payload_seq_read']
SLICE_SOURCES = ['core/src/mindustry/type/PayloadSeq.java']
EXACT_EXPRS = ['    public void read(Reads read){', '        total = 0;', '        payloads.clear();', '        short amount = read.s();', '        if(amount >= 0){', '            //old format, block only - can safely ignore, really', '            for(int i = 0; i < amount; i++){', '                add(Vars.content.block(read.s()), read.i());', '            }', '        }else{', '            //new format', '            for(int i = 0; i < -amount; i++){', '                add(Vars.content.getByID(ContentType.all[read.ub()], read.s()), read.i());', '            }', '        }', '    }']
JAVA_METHOD = 'PayloadSeq.read(Reads)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['PayloadSeq.read(Reads) Windows Godot proof -- debt in GOAL.md section 5: the N2799 proof runs headless on Linux here and waits for a Windows Godot run.', 'PayloadSeq.read(Reads) is CLEAN, verified FREE-check 6 steps at HEAD 72887792 (2026-12-16): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand and prefix checked; the generic short amount line also appears in TypeIO N2654, another class, not a decl+body pair), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_payload_seq_read_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame (research C8-39 SLOT-B4): stream/Json descriptor frame confirmed by the main thread at numbering 2026-12-16 (research C8-39 SLOT-B4, precedent stream-descriptor N2778-N2781/N2795/N2796): PayloadSeq write/read are stream ops in Java order with the negated-size format marker; MapLocales write/read are Json descriptor ops; UnlockableContent setStats/createIcons are the empty base bodies. PayloadSeq.read calls the sibling add of the twin-pending family (N2130/N2131): the add leg is modeled as an add-op inside the read descriptor only, PayloadSeq.add itself is NOT slotted or ported.', "Bundled-slice note: this script registers ONLY PayloadSeq.read(Reads). The six methods of the N2799 bundle (PayloadSeq.write(Writes); PayloadSeq.read(Reads); MapLocales.write(Json); MapLocales.read(Json,JsonValue); UnlockableContent.setStats(); UnlockableContent.createIcons(MultiPacker)) have their own register scripts and merge into the SAME N2799 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2701 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", "GD home: SourceContentRegistryRuntimeState.gd, Java order after source_payload_seq_write_state, before source_item_seq_check_negative_state. MIRROR: bundle java_source contains /type/ (PayloadSeq, MapLocales); merged contract keyed by '; '-joined godot_owner of ALL bundle owners including the ctype UnlockableContent owners, created manually (upsert_source_api_contract + shard rebuild, slices before contracts).", 'PayloadSeq.read(Reads) live side effects are descriptor ops only; no live stream/Json/content object is ported.']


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
        'amount': a('int', '        short amount = read.s();', 'The already-read short: non-negative old format count, negative negated new format count.'),
        'records': a('Array', '                add(Vars.content.block(read.s()), read.i());', 'Stream records precomputed: old {id, content (null when missing), value}, new {type_ordinal, id, content, value}.'),
    }
    method_outputs = {
        'ops': a('Array', '        short amount = read.s();', 'Stream ops in Java order: amount short, then per record id short + value int (old) or type ubyte + id short + value int (new).'),
        'entries': a('Array', '        payloads.clear();', 'Merged payload entries {content, amount} in first-insert order; null contents skipped by the add-op.'),
        'total': a('int', '        total = 0;', 'Sum of added values with int wraparound, reset before reading.'),
        'format': a('String', '        if(amount >= 0){', 'old when amount >= 0 (zero included), else new.'),
        'throws': a('bool', '            for(int i = 0; i < amount; i++){', 'True when fewer records than expected: the stream runs short with partial state kept.'),
        'expected': a('int', '            for(int i = 0; i < -amount; i++){', 'Record count the format demands: amount old, -amount new (32768 for amount -32768).'),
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
        ('N2799', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2799', {})
    source_symbols.upsert_source_slice(GODOT, 'N2799', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), JAVA_CLASS),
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
