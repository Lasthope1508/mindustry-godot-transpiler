"""Saves.SaveSlot.load(WorldContext) (N2777, bundled).

Saves.SaveSlot.load(WorldContext) is one of the eleven
NetClient/NetServer + Saves/Universe methods of
N2777 (research C8-38 SLOT-A4, Tier A,
canonical-only -- no /type/ source in this
bundle, nothing mirrors into the type JSONs).

Frame: SaveIO.load/getMeta descriptors, current=this, totalPlaytime=meta.timePlayed, savePreview, any Throwable wrapped in SaveException with assignments before the throw persisting (throws_at stage descriptor).

GD home: stem convention -- net_client_*/net_server_* in SourceNetState.gd, saves_* in SourceSavesState.gd, file_tree_* in SourceFileTreeState.gd, universe_* in SourceUniverseState.gd; inserted in
Java order around existing siblings.
Canonical-only, no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 7c18c71b (2026-12-15) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator), the
decl+body pair 0-hit in every slice's exact_exprs,
the registry has 0 `source_saves_save_slot_load_context_state` symbols,
planned files absent, and the GD symbol 0-hit
before this slice.

Bundled-slice note: this script registers ONLY
Saves.SaveSlot.load(WorldContext). The other ten methods of the
bundle have their own register scripts and merge
into the SAME N2777 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N2585 precedent); the merge
is idempotent and order preserving, so the scripts
run in bundle order and any single run leaves the
entry coherent.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Saves.java'
PROOF = '/root/C08SavesSaveSlotLoadContextProof'
OWNER = 'SourceSavesState.source_saves_save_slot_load_context_state'
TESTS = ['test_c08_saves_save_slot_load_context_registration', 'test_all_c08_saves_save_slot_load_context_input_evidence_is_exact', 'test_saves_save_slot_load_context_state', 'test_reference_graph_and_actual_c08_saves_save_slot_load_context']
SLICE_SOURCES = [
    'core/src/mindustry/game/Saves.java',
]
EXACT_EXPRS = ['        public void load(WorldContext context) throws SaveException{', '                SaveIO.load(file, context);', '                meta = SaveIO.getMeta(file);', '                current = this;', '                totalPlaytime = meta.timePlayed;', '                savePreview();', '            }catch(Throwable e){', '                throw new SaveException(e);']
JAVA_METHOD = 'Saves.SaveSlot.load(WorldContext)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['Saves.SaveSlot.load(WorldContext) Windows Godot proof -- debt in GOAL.md section 5: the N2777 proof runs headless on Linux here and waits for a Windows Godot run.', 'Saves.SaveSlot.load(WorldContext) is CLEAN, verified FREE-check 6 steps at HEAD 7c18c71b (2026-12-15): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand forms checked -- shorthand hits are other overloads), decl+body pair 0-hit in ledger exact_exprs (generic decl lines already owned are not re-quoted), registry 0 source_saves_save_slot_load_context_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame (research C8-38 SLOT-A4): SaveIO.load/getMeta descriptors, current=this, totalPlaytime=meta.timePlayed, savePreview, any Throwable wrapped in SaveException with assignments before the throw persisting (throws_at stage descriptor).', "Bundled-slice note: this script registers ONLY Saves.SaveSlot.load(WorldContext). The eleven methods of the N2777 bundle (NetClient.sendChatMessage(Player, String), NetClient.kick(KickReason), NetClient.getUsid(String), NetServer.clientPlanSnapshotSend(Player, int, ClientBuildPlans), Saves.load(), Saves.SaveSlot.load(), Saves.SaveSlot.load(WorldContext), Saves.SaveSlot.previewTexture(), FileTree.getAudioPath(String), Universe.updateLoadout(CoreBlock, Schematic), Universe.load()) have their own register scripts and merge into the SAME N2777 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- net_client_*/net_server_* in SourceNetState.gd, saves_* in SourceSavesState.gd, file_tree_* in SourceFileTreeState.gd, universe_* in SourceUniverseState.gd; functions inserted in Java order around existing siblings. Canonical-only: no /type/ source in this bundle, no mirror.', 'Saves.SaveSlot.load(WorldContext) live side effects are descriptor ops only; no live net/saves/file-tree/universe object is ported.']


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
        'slot': a('Dictionary', '                current = this;', 'Slot descriptor identity.'),
        'file': a('String', '                SaveIO.load(file, context);', 'Slot file path.'),
        'context': a('Variant', '        public void load(WorldContext context) throws SaveException{', 'WorldContext descriptor.'),
        'throws_at': a('String', '            }catch(Throwable e){', 'Throw stage: empty/load/get_meta/save_preview.'),
        'meta': a('Dictionary', '                meta = SaveIO.getMeta(file);', 'getMeta result with time_played.'),
        'current': a('Variant', '                current = this;', 'Current slot before.'),
        'total_playtime': a('int', '                totalPlaytime = meta.timePlayed;', 'totalPlaytime before.'),
    }
    method_outputs = {
        'ops': a('Array', '                savePreview();', 'Descriptor ops.'),
        'meta': a('Variant', '                meta = SaveIO.getMeta(file);', 'Meta after (new only if getMeta succeeded).'),
        'current': a('Variant', '                current = this;', 'Current after.'),
        'total_playtime': a('int', '                totalPlaytime = meta.timePlayed;', 'totalPlaytime after.'),
        'throws': a('bool', '                throw new SaveException(e);', 'Wrapped throw flag.'),
        'error': a('Variant', '                throw new SaveException(e);', 'SaveException or null.'),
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
        ('N2777', OWNER, 'source_saves_save_slot_load_context_state', JAVA_FILE, 'mindustry.game.Saves.SaveSlot', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Saves.SaveSlot.load(WorldContext) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Saves.SaveSlot.load(WorldContext) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2777', {})
    source_symbols.upsert_source_slice(GODOT, 'N2777', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.Saves.SaveSlot'),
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
