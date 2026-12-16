"""Schematics.read(Fi) (N2825, bundled).

Schematics.read(Fi) is one of the two Schematics methods of
N2825 (research C8-40 SLOT-B8, Tier B,
canonical-only -- no /type/ source in this
bundle, nothing mirrors into the type JSONs).

DEVIATION from SLOT-B8 (x4): the other two slot
methods were STOPPED at FREE-check, not taken --
Schematics.placeLoadout(Schematic, int, int, Team,
boolean) decl+body are already exact_exprs of
N2039 (shorthand java_method 'placeLoadout',
GD SourceSchematicPlacementState.
source_apply_loadout_place_state exists) and
Schematics.place(Schematic, int, int, Team,
boolean) decl+body are already exact_exprs of
N2036 (shorthand 'place', GD
source_apply_schematic_place_state exists).
No twin-register was attempted; main thread to
confirm the 2-method slice or approve twin
separately.

Frame: entity/file descriptor, confirmed by the
main thread at numbering N2825 (entity-descriptor
precedent). file.read(1024) stream descriptor feeds the stream read (B9 slot, not ported here); existing name tag never overwritten and file name not evaluated then; file assigned last; schematic identity kept; read throw mutates nothing.

GD home: schematics_* in
SourceSchematicState.gd, inserted in Java order
around existing siblings. Canonical-only, no
mirror.

FREE-check 6 steps at HEAD 5cbc570f
(2026-12-17): java_method full-form and prefix
0-hit in the ledger (shorthand forms checked --
that is how the N2036/N2039 twins above were
caught), decl+body pair 0-hit in every slice
exact_exprs, registry 0 source_schematics_read_file_state symbols,
planned files absent, GD symbol 0-hit, N2825
free.

Bundled-slice note: this script registers ONLY
Schematics.read(Fi). The two methods of the bundle have
their own register scripts and merge into the
SAME N2825 ledger entry (combined java_method /
godot_owner / runtime_proof joined with '; ',
the N1800/N2585 precedent); the merge is
idempotent and order preserving.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Schematics.java'
PROOF = '/root/C08SchematicsReadFileProof'
OWNER = 'SourceSchematicState.source_schematics_read_file_state'
PREFIX = 'source_schematics_read_file_state'
TESTS = ['test_c08_schematics_read_file_registration', 'test_all_c08_schematics_read_file_input_evidence_is_exact', 'test_schematics_read_file_state', 'test_reference_graph_and_actual_c08_schematics_read_file']
SLICE_SOURCES = [
    'core/src/mindustry/game/Schematics.java',
]
EXACT_EXPRS = ['    public static Schematic read(Fi file) throws IOException{', '        Schematic s = read(new DataInputStream(file.read(1024)));', '        if(!s.tags.containsKey("name")){', '            s.tags.put("name", file.nameWithoutExtension());', '        s.file = file;', '        return s;']
JAVA_METHOD = 'Schematics.read(Fi)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Schematics.read(Fi) Windows Godot proof -- debt in GOAL.md section 5: the N2825 proof runs headless on Linux here and waits for a Windows Godot run.', "DEVIATION SLOT-B8 x4 -> x2: Schematics.placeLoadout(Schematic, int, int, Team, boolean) stopped -- decl+body already exact_exprs of N2039 (shorthand java_method 'placeLoadout', GD source_apply_loadout_place_state exists); Schematics.place(Schematic, int, int, Team, boolean) stopped -- decl+body already exact_exprs of N2036 (shorthand 'place', GD source_apply_schematic_place_state exists). No twin-register attempted; main thread to confirm 2-method slice or approve twin separately.", 'Schematics.read(Fi) FREE-check 6 steps at HEAD 5cbc570f (2026-12-17): java_method full-form + prefix 0-hit (shorthand checked), decl+body 0-hit in ledger exact_exprs, registry 0 source_schematics_read_file_state symbols, planned files absent, GD symbol 0-hit, N2825 free. No twin-register needed for this method.', 'Frame (research C8-40 SLOT-B8): entity/file descriptor confirmed by main thread at numbering N2825. file.read(1024) stream descriptor feeds the stream read (B9 slot, not ported here); existing name tag never overwritten and file name not evaluated then; file assigned last; schematic identity kept; read throw mutates nothing.', "Bundled-slice note: the two N2825 methods (Schematics.placeLoadout(Schematic, int, int), Schematics.read(Fi)) have their own register scripts merging into the SAME N2825 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.", 'GD home: schematics_* in SourceSchematicState.gd, Java order around siblings. Canonical-only: no /type/ source, no mirror.', 'Schematics.read(Fi) live side effects are descriptor ops only; no live schematic/world object is ported.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'file': a('Variant', '    public static Schematic read(Fi file) throws IOException{', 'Schematic file descriptor, identity kept.'),
        'read_result': a('Dictionary', '        Schematic s = read(new DataInputStream(file.read(1024)));', 'Stream-read schematic descriptor with tags.'),
        'name_without_extension': a('String', '            s.tags.put("name", file.nameWithoutExtension());', 'File name without extension, evaluated only when name tag absent.'),
        'read_throws': a('bool', '        Schematic s = read(new DataInputStream(file.read(1024)));', 'Whether the stream read throws IOException.'),
        'io_message': a('String', '        Schematic s = read(new DataInputStream(file.read(1024)));', 'Verbatim IOException message.'),
    }
    method_outputs = {
        'schematic': a('Dictionary', '        return s;', 'Read schematic descriptor, identity kept; empty on throw.'),
        'ops': a('Array', '        Schematic s = read(new DataInputStream(file.read(1024)));', 'file_read(1024) then read_stream descriptor ops.'),
        'throws': a('bool', '    public static Schematic read(Fi file) throws IOException{', 'True when the stream read throws.'),
        'message': a('String', '    public static Schematic read(Fi file) throws IOException{', 'Verbatim IOException message, or empty.'),
        'name_set': a('bool', '            s.tags.put("name", file.nameWithoutExtension());', 'True when the name tag was filled from the file name.'),
        'name_evaluated': a('bool', '        if(!s.tags.containsKey("name")){', 'True only when nameWithoutExtension was evaluated.'),
        'file_set': a('bool', '        s.file = file;', 'True when s.file was assigned.'),
    }
    return method_inputs, method_outputs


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
        ('N2825', OWNER, PREFIX, JAVA_FILE, 'mindustry.game.Schematics', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2825', {})
    source_symbols.upsert_source_slice(GODOT, 'N2825', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.Schematics'),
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
