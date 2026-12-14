"""Saves.load() (N2777, bundled).

Saves.load() is one of the eleven
NetClient/NetServer + Saves/Universe methods of
N2777 (research C8-38 SLOT-A4, Tier A,
canonical-only -- no /type/ source in this
bundle, nothing mirrors into the type JSONs).

Frame: file descriptors {file_name,is_save_valid,future_throws,slot} walked in order, backup-name and invalid skip, future get throw logs and skips, clearOldMegabaseSectors, last-sector find, preset vs legacy remap target selection, tmp remap file name built in GD, move throw keeps assignment, sector.save assignment/warn, remap processing putJson/loadInfo/move-back/clearInfo with serpulo flag; assignments are ops, input descriptors not mutated. Generic decl line already owned by N2774 is not re-quoted.

GD home: stem convention -- net_client_*/net_server_* in SourceNetState.gd, saves_* in SourceSavesState.gd, file_tree_* in SourceFileTreeState.gd, universe_* in SourceUniverseState.gd; inserted in
Java order around existing siblings.
Canonical-only, no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 7c18c71b (2026-12-15) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator), the
decl+body pair 0-hit in every slice's exact_exprs,
the registry has 0 `source_saves_load_state` symbols,
planned files absent, and the GD symbol 0-hit
before this slice.

Bundled-slice note: this script registers ONLY
Saves.load(). The other ten methods of the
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
PROOF = '/root/C08SavesLoadProof'
OWNER = 'SourceSavesState.source_saves_load_state'
TESTS = ['test_c08_saves_load_registration', 'test_all_c08_saves_load_input_evidence_is_exact', 'test_saves_load_state', 'test_reference_graph_and_actual_c08_saves_load']
SLICE_SOURCES = [
    'core/src/mindustry/game/Saves.java',
]
EXACT_EXPRS = ['        saves.clear();', '        saveDirectory.walk(file -> {', '            if(!file.name().contains("backup") && SaveIO.isSaveValid(file)){', '                    slot.meta = SaveIO.getMeta(file);', '                saves.add(future.get());', '        clearOldMegabaseSectors();', '        lastSectorSave = saves.find(s -> s.isSector() && s.getName().equals(Core.settings.getString("last-sector-save", "<none>")));', '        for(SaveSlot slot : saves){', '            if(slot.getSector() != null){', '                String name = slot.meta.tags.get("sectorPreset");', '                if(name != null){', '                    if(!name.isEmpty()){ //if this save had a preset defined...', '                        SectorPreset preset = content.sector(name);', '                        if(preset != null && preset.sector != sector && preset.requireUnlock){', '                            remapTarget = preset.sector;', '                    SectorPreset target = content.sectors().find(s -> s.planet == sector.planet && s.originalPosition == sector.id);', '                    if(target != null && target.sector != sector && target.requireUnlock){ //there is indeed a sector preset that used to have this ID, and it needs remapping!', '                        remapTarget = target.sector;', '                if(remapTarget != null){', '                    if(!slot.file.equals(getSectorFile(remapTarget))){', '                        Log.info("Remapping sector: @ -> @ (@)", sector.id, remapTarget.id, remapTarget.preset);', '                            SectorInfo info = Core.settings.getJson(sector.planet.name + "-s-" + sector.id + "-info", SectorInfo.class, SectorInfo::new);', '                            Fi tmpRemapFile = saveDirectory.child("remap_" + sector.planet.name + "_" + sector.id + "." + saveExtension);', '                            slot.file.moveTo(tmpRemapFile);', '                            remaps.add(new Remap(slot, tmpRemapFile, sector, info, getSectorFile(remapTarget), remapTarget));', '                            remapped.add(remapTarget);', '                            Log.err("Failed to move sector files when remapping: " + sector.id + " -> " + remapTarget.id, e);', '                    remapTarget.save = slot;', '                    slot.meta.rules.sector = remapTarget;', '                    if(sector.save != null){', '                        Log.warn("Sector @ has two corresponding saves: @ and @", sector, sector.save.file, slot.file);', '                    sector.save = slot;', '        for(var remap : remaps){', '            if(remap.sourceSector.planet == Planets.serpulo) Vars.hadSerpuloRemaps = true;', '            Core.settings.putJson(remapTarget.planet.name + "-s-" + remapTarget.id + "-info", remap.sourceInfo);', '            remapTarget.loadInfo();', '            remapTarget.save = remap.slot;', '                remap.sourceFile.moveTo(remap.destFile);', '                remap.slot.file = remap.destFile;', '                Log.err("Failed to move back sector files when remapping: " + remap.sourceSector.id + " -> " + remapTarget.id, e);', '            if(!remapped.contains(remap.sourceSector)){', '                remap.sourceSector.clearInfo();']
JAVA_METHOD = 'Saves.load()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['Saves.load() Windows Godot proof -- debt in GOAL.md section 5: the N2777 proof runs headless on Linux here and waits for a Windows Godot run.', 'Saves.load() is CLEAN, verified FREE-check 6 steps at HEAD 7c18c71b (2026-12-15): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand forms checked -- shorthand hits are other overloads), decl+body pair 0-hit in ledger exact_exprs (generic decl lines already owned are not re-quoted), registry 0 source_saves_load_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame (research C8-38 SLOT-A4): file descriptors {file_name,is_save_valid,future_throws,slot} walked in order, backup-name and invalid skip, future get throw logs and skips, clearOldMegabaseSectors, last-sector find, preset vs legacy remap target selection, tmp remap file name built in GD, move throw keeps assignment, sector.save assignment/warn, remap processing putJson/loadInfo/move-back/clearInfo with serpulo flag; assignments are ops, input descriptors not mutated. Generic decl line already owned by N2774 is not re-quoted.', "Bundled-slice note: this script registers ONLY Saves.load(). The eleven methods of the N2777 bundle (NetClient.sendChatMessage(Player, String), NetClient.kick(KickReason), NetClient.getUsid(String), NetServer.clientPlanSnapshotSend(Player, int, ClientBuildPlans), Saves.load(), Saves.SaveSlot.load(), Saves.SaveSlot.load(WorldContext), Saves.SaveSlot.previewTexture(), FileTree.getAudioPath(String), Universe.updateLoadout(CoreBlock, Schematic), Universe.load()) have their own register scripts and merge into the SAME N2777 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- net_client_*/net_server_* in SourceNetState.gd, saves_* in SourceSavesState.gd, file_tree_* in SourceFileTreeState.gd, universe_* in SourceUniverseState.gd; functions inserted in Java order around existing siblings. Canonical-only: no /type/ source in this bundle, no mirror.', 'Saves.load() live side effects are descriptor ops only; no live net/saves/file-tree/universe object is ported.']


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
        'files': a('Array', '        saveDirectory.walk(file -> {', 'Walked file descriptors in order.'),
        'last_sector_setting': a('String', '        lastSectorSave = saves.find(s -> s.isSector() && s.getName().equals(Core.settings.getString("last-sector-save", "<none>")));', 'last-sector-save setting value.'),
        'save_extension': a('String', '                            Fi tmpRemapFile = saveDirectory.child("remap_" + sector.planet.name + "_" + sector.id + "." + saveExtension);', 'saveExtension field.'),
    }
    method_outputs = {
        'ops': a('Array', '        saves.clear();', 'Descriptor ops in Java order.'),
        'saves': a('Array', '                saves.add(future.get());', 'Loaded slot descriptors identity order.'),
        'last_sector_save': a('Variant', '        lastSectorSave = saves.find(s -> s.isSector() && s.getName().equals(Core.settings.getString("last-sector-save", "<none>")));', 'Found slot identity or null.'),
        'remaps': a('Array', '                            remaps.add(new Remap(slot, tmpRemapFile, sector, info, getSectorFile(remapTarget), remapTarget));', 'Remap descriptors.'),
        'had_serpulo_remaps': a('bool', '            if(remap.sourceSector.planet == Planets.serpulo) Vars.hadSerpuloRemaps = true;', 'hadSerpuloRemaps flag.'),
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
        ('N2777', OWNER, 'source_saves_load_state', JAVA_FILE, 'mindustry.game.Saves', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Saves.load() state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Saves.load() state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2777', {})
    source_symbols.upsert_source_slice(GODOT, 'N2777', dict(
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
