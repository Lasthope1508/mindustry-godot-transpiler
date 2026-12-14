"""Saves.importSave(Fi) (N2766, bundled).

Saves.importSave(Fi) is one of the five Saves sector/import/
preview/delete methods of N2766 (research C8-37
SLOT-B9, Tier B, canonical-only -- game/ has no
/type/, nothing mirrors into the type JSONs).

Frame: getNextSlotFile and importFile are ported siblings (N2730/N2743); an importFile throw propagates as IOException before setName/add/meta/current. On success setName uses the source file nameWithoutExtension, the slot (with precomputed meta) is appended to a copy of saves and becomes current.

GD home: stem convention -- saves_* in
SourceSavesState.gd; inserted in Java order
around existing siblings. Canonical-only, no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 8bdb4d95 (2026-12-14) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator), the
decl+body pair 0-hit in every slice's exact_exprs,
the registry has 0 `source_saves_import_save_state` symbols,
planned files absent, and the GD symbol 0-hit
before this slice.

Bundled-slice note: this script registers ONLY
Saves.importSave(Fi). The other four methods of the
bundle have their own register scripts and merge
into the SAME N2766 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N2585 precedent); the merge
is idempotent and order preserving, so the scripts
run in bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Saves.java'
PROOF = '/root/C08SavesImportSaveProof'
OWNER = 'SourceSavesState.source_saves_import_save_state'
TESTS = ['test_c08_saves_import_save_registration', 'test_all_c08_saves_import_save_input_evidence_is_exact', 'test_saves_import_save_state', 'test_reference_graph_and_actual_c08_saves_import_save']
SLICE_SOURCES = [
    'core/src/mindustry/game/Saves.java',
]
EXACT_EXPRS = ['    public SaveSlot importSave(Fi file) throws IOException{', '        SaveSlot slot = new SaveSlot(getNextSlotFile());', '        slot.importFile(file);', '        slot.setName(file.nameWithoutExtension());', '        saves.add(slot);', '        slot.meta = SaveIO.getMeta(slot.file);', '        current = slot;', '        return slot;']
JAVA_METHOD = 'Saves.importSave(Fi)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['Saves.importSave(Fi) Windows Godot proof -- debt in GOAL.md section 5: the N2766 proof runs headless on Linux here and waits for a Windows Godot run.', 'Saves.importSave(Fi) is CLEAN, verified FREE-check 6 steps at HEAD 8bdb4d95 (2026-12-14): java_method 0-hit (whitespace-normalized, `(` terminator), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_saves_import_save_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame (research C8-37 SLOT-B9): getNextSlotFile and importFile are ported siblings (N2730/N2743); an importFile throw propagates as IOException before setName/add/meta/current. On success setName uses the source file nameWithoutExtension, the slot (with precomputed meta) is appended to a copy of saves and becomes current.', 'Canonical-only slice: game/Saves.java has no /type/ segment, so nothing mirrors into the type JSONs (the N2761-N2765 precedent).', "Bundled-slice note: this script registers ONLY Saves.importSave(Fi). The other four methods of the N2766 bundle (Saves.clearOldMegabaseSectors(), Saves.saveSector(Sector), Saves.importSave(Fi), Saves.SaveSlot.savePreview(), Saves.SaveSlot.delete()) have their own register scripts and merge into the SAME N2766 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- saves_* in SourceSavesState.gd; functions inserted in Java order around existing siblings (clearOldMegabaseSectors 50 before getLastSector 196, saveSector 253 between getSectorFile 249 and addSave 265, importSave 273 between addSave 265 and getNextSlotFile 284, savePreview 343 between save 330 and index 369, delete 487 after exportFile 473). Canonical-only: game/ has no /type/, no mirror.']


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
        'file': a('String', '    public SaveSlot importSave(Fi file) throws IOException{', 'Source Fi path being imported.'),
        'save_dir': a('String', '        SaveSlot slot = new SaveSlot(getNextSlotFile());', 'saveDirectory path for the getNextSlotFile sibling.'),
        'extension': a('String', '        SaveSlot slot = new SaveSlot(getNextSlotFile());', 'saveExtension for the getNextSlotFile sibling.'),
        'existing_files': a('Array', '        SaveSlot slot = new SaveSlot(getNextSlotFile());', 'Existing slot files for the getNextSlotFile sibling.'),
        'saves': a('Array', '        saves.add(slot);', 'Current saves list; the slot is appended to a copy.'),
        'meta': a('Dictionary', '        slot.meta = SaveIO.getMeta(slot.file);', 'Precomputed SaveIO.getMeta(slot.file) descriptor.'),
        'preview_file': a('String', '        slot.importFile(file);', 'Slot preview file for the importFile sibling.'),
        'preview_exists': a('bool', '        slot.importFile(file);', 'Whether the preview exists, for the importFile sibling.'),
        'requested_preview': a('bool', '        slot.importFile(file);', 'requestedPreview before import, for the importFile sibling.'),
        'copy_throws': a('bool', '        slot.importFile(file);', 'Whether the importFile copy throws.'),
        'error': a('String', '        slot.importFile(file);', 'Wrapped error text when the copy throws.')
    }
    method_outputs = {
        'slot': a('Variant', '        return slot;', 'Imported slot descriptor, or null when importFile throws.'),
        'saves': a('Array', '        saves.add(slot);', 'Saves list after the possible append.'),
        'current': a('Variant', '        current = slot;', 'Current slot after assignment, null on throw path frame.'),
        'settings_ops': a('Array', '        slot.setName(file.nameWithoutExtension());', 'setName settings put, empty on throw.'),
        'ops': a('Array', '        slot.importFile(file);', 'importFile sibling ops then add_to_saves/get_meta ops.'),
        'throws': a('bool', '    public SaveSlot importSave(Fi file) throws IOException{', 'True when importFile throws IOException.'),
        'error': a('String', '    public SaveSlot importSave(Fi file) throws IOException{', 'Wrapped IOException text, empty on success.')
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
        ('N2766', OWNER, 'source_saves_import_save_state', JAVA_FILE, 'mindustry.game.Saves', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Saves.importSave(Fi) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Saves.importSave(Fi) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2766', {})
    source_symbols.upsert_source_slice(GODOT, 'N2766', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.Saves'),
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
