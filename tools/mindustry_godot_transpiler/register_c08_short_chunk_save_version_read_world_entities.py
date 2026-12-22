"""ShortChunkSaveVersion.readWorldEntities(DataInput,Prov[]) register (N2880).

ShortChunkSaveVersion.readWorldEntities (core/src/mindustry/io/versions/ShortChunkSaveVersion.java:21-43) is C8-42 SLOT-C5 (Tier C, CANONICAL-ONLY).
TWIN-REGISTER approved by Lasthope 2026-12-21 (draft C8-42 SLOT-C5): the declaration, loop, ub typeid, mapping-null skip, id read, entity get/checkNextId/id/read and afterReadAll lines are already exact_exprs of the original owner N2798 (SaveVersion.readWorldEntities bundle, same literals at same indent); the amount line is owned by N2778 and the readLegacyShortChunk opener by N2821. None of those lines are re-claimed here. This slice claims only the distinctive unconditional entity.add(); line at lambda indent (SaveVersion gates add on used.add(id) and reassigns duplicates; ShortChunk has no dedupe). Register docstring and deferred_exprs record twin-register + N2798 as original owner.
Frame: stream/entity-descriptor (precedent N2798/N2821): read_int amount, per legacy short chunk (unsigned short length) ub typeid; typeid past mapping length throws ArrayIndexOutOfBoundsException, unmapped type skips len-1 (len wraps unsigned short, skip can be -1); mapped reads i id, entity get, checkNextId, set id, entity read, unconditional add (duplicate ids both add, no reassignment); Groups.all afterReadAll last even for negative amount; missing chunk entry is EOFException and entity-read throw aborts, both skip afterReadAll with partial added kept. Stem short_chunk_save_version_read_world_entities.
FREE-check at HEAD ca277bbf: java_method ShortChunkSaveVersion.readWorldEntities( 0-hit (SaveVersion.readWorldEntities N2798 and LegacySaveVersion2.readWorldEntities N2821 are different methods), distinctive entity.add(); line free at lambda indent, shared decl/body lines owned by N2798, amount by N2778, readLegacyShortChunk opener by N2821 (twin approved, not re-claimed), registry stem and GD symbol 0-hit, planned files absent, N2880 free. No shorthand-ported GD function exists.
One slice source for the method itself: core/src/mindustry/io/versions/ShortChunkSaveVersion.java.
CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""

import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/versions/ShortChunkSaveVersion.java'
PROOF = '/root/C08ShortChunkSaveVersionReadWorldEntitiesProof'
OWNER = 'SourceSaveIOState.source_short_chunk_save_version_read_world_entities_state'
TESTS = ['test_c08_short_chunk_save_version_read_world_entities_registration', 'test_all_c08_short_chunk_save_version_read_world_entities_input_evidence_is_exact', 'test_short_chunk_save_version_read_world_entities_state', 'test_reference_graph_and_actual_c08_short_chunk_save_version_read_world_entities']
SLICE_SOURCES = ['core/src/mindustry/io/versions/ShortChunkSaveVersion.java']
EXACT_EXPRS = ['                entity.add();']
JAVA_METHOD = 'ShortChunkSaveVersion.readWorldEntities(DataInput,Prov[])'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ShortChunkSaveVersion.readWorldEntities(DataInput,Prov[]) Windows Godot proof -- debt in GOAL.md section 5: the N2880 proof runs headless on Linux here and waits for a Windows Godot run.', 'twin-register approved by Lasthope 2026-12-21 (draft C8-42 SLOT-C5): decl + loop + ub typeid + mapping-null skip + id read + entity get/checkNextId/id/read + afterReadAll lines are exact_exprs of original owner N2798, amount line of N2778, readLegacyShortChunk opener of N2821; none are re-claimed in N2880, only the distinctive unconditional entity.add(); line at lambda indent is claimed. FREE-check at HEAD ca277bbf: java_method ShortChunkSaveVersion.readWorldEntities( 0-hit, registry stem and GD symbol 0-hit, planned files absent, N2880 free, no shorthand-ported GD function.', 'Frame: stream/entity-descriptor (precedent N2798/N2821): read_int amount, per legacy short chunk ub typeid (wraps 0-255); typeid >= mapping_size throws ArrayIndexOutOfBoundsException before the null check, unmapped mapping entry skips len-1 (len wraps unsigned short, skip can be -1), mapped entry reads i id + entity get + checkNextId + set id + entity read + unconditional add (no used-id dedupe or reassignment unlike SaveVersion, duplicate ids both add); afterReadAll last even for negative/zero amount; missing chunk entry EOFException and entity-read throw abort with partial added kept and no afterReadAll; extra entries past amount ignored.', 'CANONICAL-ONLY slice (io/ has no /type/ segment): no mirror contract is created in the type JSONs for N2880.']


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
        'amount': a('int', '        int amount = stream.readInt();', 'Entity chunk count int read first; negative or zero runs zero chunks but afterReadAll still runs.'),
        'entries': a('Array', '            readLegacyShortChunk(stream, (in, len) -> {', 'Per chunk {type_id, mapped, length, id, entity}: legacy short chunk, ub typeid, unmapped skips len-1, mapped reads i id and adds; missing entry is EOFException.'),
        'mapping_size': a('int', '                if(mapping[typeid] == null){', 'Mapping array length; typeid at or past it throws ArrayIndexOutOfBoundsException before the null check.'),
        'throws_at': a('String', '                entity.read(in);', 'Descriptor throw point entity_read_<j> aborting that chunk before add and afterReadAll.'),
        'error': a('String', '        Groups.all.each(Entityc::afterReadAll);', 'Error carried by the descriptor throw; a throw skips the afterReadAll pass.'),
    }
    method_outputs = {
        'ops': a('Array', '            readLegacyShortChunk(stream, (in, len) -> {', 'Stream reads, chunk legs and afterReadAll in Java evaluation order.'),
        'added': a('Array', '                entity.add();', 'Entities added unconditionally in read order, duplicate ids included; partial list kept on throw.'),
        'count': a('int', '        for(int j = 0; j < amount; j++){', 'Amount int as read, even when negative.'),
        'error': a('String', '                int typeid = in.ub();', 'Empty on completion; ArrayIndexOutOfBoundsException, EOFException, or the descriptor entity-read error.'),
        'completed': a('bool', '        Groups.all.each(Entityc::afterReadAll);', 'True only when every chunk and the afterReadAll pass complete.'),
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
        ('N2880', OWNER, 'source_short_chunk_save_version_read_world_entities_state', JAVA_FILE, 'mindustry.io.versions.ShortChunkSaveVersion', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ShortChunkSaveVersion.readWorldEntities(DataInput,Prov[]) state from ShortChunkSaveVersion.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ShortChunkSaveVersion.readWorldEntities(DataInput,Prov[]) state from ShortChunkSaveVersion.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2880', {})
    source_symbols.upsert_source_slice(GODOT, 'N2880', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.versions.ShortChunkSaveVersion'),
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
