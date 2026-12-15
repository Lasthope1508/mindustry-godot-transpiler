"""SaveVersion.readTeamBlocks(DataInput) (N2798, bundled).

SaveVersion.readTeamBlocks(DataInput) is one of the two methods of N2798
(research C8-39 SLOT-C1, Tier C, canonical-only --
io/ has no /type/, nothing mirrors into the type
JSONs).

MAIN THREAD XÁC NHẬN stream + entity-descriptor
frame khi cấp số 2026-12-16 (tiền lệ N2782/N2783
entity-descriptor, N2779 team-blocks/entities
stream) -- recorded here and in deferred.

Frame: read_int teamc, new Reads, per team Team.get(read_int) id wrapped ((byte)id)&0xff, read_int blocks, plans clear + ensureCapacity(min(blocks,1000)), per block read_short x/y/rot/bid + TypeIO.readObject config (read even for duplicates), Point2.pack dedupe first-wins addLast BlockPlan. MAIN THREAD XÁC NHẬN stream + entity-descriptor frame khi cấp số 2026-12-16 (tiền lệ N2782/N2783/N2779). (research C8-39 SLOT-C1)

GD home: stem convention -- both in
SourceSaveIOState.gd in Java order readTeamBlocks
437/readWorldEntities 461 (after readMarkers 433,
before readEntityMapping 497).

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD e21cb435 (2026-12-16) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, prefix and
shorthand forms too), the decl+body pair 0-hit in
every slice's exact_exprs, the registry has 0
`source_save_version_read_team_blocks_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice. Owned
lines not re-quoted: call lines in N2779, the
amount line in N2778.

Bundled-slice note: this script registers ONLY
SaveVersion.readTeamBlocks(DataInput). The other method of the bundle
has its own register script and merges into the
SAME N2798 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/SaveVersion.java'
PROOF = '/root/C08SaveVersionReadTeamBlocksProof'
OWNER = 'SourceSaveIOState.source_save_version_read_team_blocks_state'
TESTS = ['test_c08_save_version_read_team_blocks_registration', 'test_all_c08_save_version_read_team_blocks_input_evidence_is_exact', 'test_save_version_read_team_blocks_state', 'test_reference_graph_and_actual_c08_save_version_read_team_blocks']
SLICE_SOURCES = [
    'core/src/mindustry/io/SaveVersion.java',
]
EXACT_EXPRS = ['    public void readTeamBlocks(DataInput stream) throws IOException{', '        int teamc = stream.readInt();', '        var reads = new Reads(stream);', '            Team team = Team.get(stream.readInt());', '            data.plans.ensureCapacity(Math.min(blocks, 1000));', '                short x = stream.readShort(), y = stream.readShort(), rot = stream.readShort(), bid = stream.readShort();', '                var obj = TypeIO.readObject(reads);', '                if(set.add(Point2.pack(x, y))){', '                    data.plans.addLast(new BlockPlan(x, y, rot, content.block(bid), obj));']
JAVA_METHOD = 'SaveVersion.readTeamBlocks(DataInput)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['SaveVersion.readTeamBlocks(DataInput) Windows Godot proof -- debt in GOAL.md section 5: the N2798 proof runs headless on Linux here and waits for a Windows Godot run.', 'SaveVersion.readTeamBlocks(DataInput) is CLEAN, verified FREE-check 6 steps at HEAD e21cb435 (2026-12-16): java_method 0-hit (whitespace-normalized, `(` terminator, prefix and shorthand forms too), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_save_version_read_team_blocks_state symbols, planned test/register/proof files absent, GD symbol 0-hit, N2798 free. No twin-register needed. Owned lines not re-quoted: call lines in N2779, amount line in N2778.', 'Frame: read_int teamc, new Reads, per team Team.get(read_int) id wrapped ((byte)id)&0xff, read_int blocks, plans clear + ensureCapacity(min(blocks,1000)), per block read_short x/y/rot/bid + TypeIO.readObject config (read even for duplicates), Point2.pack dedupe first-wins addLast BlockPlan. MAIN THREAD XÁC NHẬN stream + entity-descriptor frame khi cấp số 2026-12-16 (tiền lệ N2782/N2783/N2779). (research C8-39 SLOT-C1)', 'Canonical-only slice: io/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2778/N2796 precedent).', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2798 bundle (SaveVersion.readTeamBlocks(DataInput); SaveVersion.readWorldEntities(DataInput, Prov[])) have their own register scripts and merge into the SAME N2798 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- both in SourceSaveIOState.gd in Java order readTeamBlocks 437/readWorldEntities 461 (after readMarkers 433, before readEntityMapping 497). Canonical-only: io/ has no /type/, no mirror.']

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
        'teams': a('Array', '            Team team = Team.get(stream.readInt());', 'Per-team descriptor: raw team id + block plan entries.'),
    }
    method_outputs = {
        'ops': a('Array', '        int teamc = stream.readInt();', 'Stream op descriptor in Java order.'),
        'teams': a('Array', '                    data.plans.addLast(new BlockPlan(x, y, rot, content.block(bid), obj));', 'Per-team wrapped id, capacity and deduped plans.'),
        'count': a('int', '        int teamc = stream.readInt();', 'Team count read first.'),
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
        ('N2798', OWNER, 'source_save_version_read_team_blocks_state', JAVA_FILE, 'mindustry.io.SaveVersion', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SaveVersion.readTeamBlocks(DataInput) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SaveVersion.readTeamBlocks(DataInput) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2798', {})
    source_symbols.upsert_source_slice(GODOT, 'N2798', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.SaveVersion'),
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
