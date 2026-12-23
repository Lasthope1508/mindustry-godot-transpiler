"""NetworkIO.writeWorld(Player,OutputStream) register (N2890, C8-44 SLOT-C1, canonical-only).

Stream descriptor (F1 precedent): campaign-only researched rebuild (clear, then UnlockableContent && unlocked && techNode != null in ContentType.all order); writeUTF rules/locales JsonIO results; writeStringMap tags; wave/wavetime(float32)/tick/seed0/seed1; player.id then player.write; writeDataPatches(false), content header, map, team blocks, markers, custom chunks(true). IOException wrapped in RuntimeException; researched rebuild already applied before any write throw. Callee bodies (JsonIO/SaveIO writer) are callee-result descriptors, not re-ported.
FREE-check at HEAD 7bd5e61e: ledger 2353 / registry 23533 before slice, N2890 free, planned files absent, GD symbol source_network_io_write_world_state 0-hit, java_method/prefix/bare 0-hit, body literals 0-hit. Canonical-only: java_source is net/, no mirror contract touched. GD home SourceNetState.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/NetworkIO.java'
PROOF = '/root/C08NetworkIOWriteWorldProof'
OWNER = 'SourceNetState.source_network_io_write_world_state'
PREFIX = 'source_network_io_write_world_state'
TESTS = ['test_c08_network_io_write_world_registration', 'test_all_c08_network_io_write_world_input_evidence_is_exact', 'test_network_io_write_world_state', 'test_reference_graph_and_actual_c08_network_io_write_world']
SLICE_SOURCES = ['core/src/mindustry/net/NetworkIO.java']
EXACT_EXPRS = ['    public static void writeWorld(Player player, OutputStream os){', '            //write all researched content to rules if hosting', '                state.rules.researched.clear();', '                    for(Content c : content.getBy(type)){', '                        if(c instanceof UnlockableContent u && u.unlocked() && u.techNode != null){', '            stream.writeUTF(JsonIO.write(state.rules));', '            stream.writeUTF(JsonIO.write(state.mapLocales));', '            SaveIO.getSaveWriter().writeStringMap(stream, state.map.tags);', '            stream.writeInt(state.wave);', '            stream.writeFloat(state.wavetime);', '            stream.writeDouble(state.tick);', '            stream.writeLong(GlobalVars.rand.seed0);', '            stream.writeLong(GlobalVars.rand.seed1);', '            stream.writeInt(player.id);', '            player.write(new Writes(stream));', '            SaveIO.getSaveWriter().writeDataPatches(stream, false);', '            SaveIO.getSaveWriter().writeContentHeader(stream);', '            SaveIO.getSaveWriter().writeMap(stream);', '            SaveIO.getSaveWriter().writeTeamBlocks(stream);', '            SaveIO.getSaveWriter().writeMarkers(stream);', '            SaveIO.getSaveWriter().writeCustomChunks(stream, true);']
JAVA_METHOD = 'NetworkIO.writeWorld(Player,OutputStream)'
JAVA_CLASS = 'mindustry.net.NetworkIO'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['NetworkIO.writeWorld(Player,OutputStream) Windows Godot proof -- debt in GOAL.md section 5: the N2890 proof runs headless on Linux here and waits for a Windows Godot run.', 'Stream descriptor (F1 precedent): campaign-only researched rebuild (clear, then UnlockableContent && unlocked && techNode != null in ContentType.all order); writeUTF rules/locales JsonIO results; writeStringMap tags; wave/wavetime(float32)/tick/seed0/seed1; player.id then player.write; writeDataPatches(false), content header, map, team blocks, markers, custom chunks(true). IOException wrapped in RuntimeException; researched rebuild already applied before any write throw. Callee bodies (JsonIO/SaveIO writer) are callee-result descriptors, not re-ported. Generic/owned lines (try/catch/finally, isCampaign gate, ContentType loop, researched.add, Time.clear, Groups.clear, player.add, setTemporaryMapper) already exact-owned elsewhere (N2781/N2788/N2730/N2698/N2778/N2772/N2755/N2813/N2773) are not re-claimed.', 'FREE-check at HEAD 7bd5e61e: java_method NetworkIO.writeWorld(Player,OutputStream) 0-hit exact/prefix/bare (writeWorld bare hit is SaveVersion.writeWorldEntities N2779, different class), decl+body literals 0-hit in exact_exprs, registry stem and GD symbol source_network_io_write_world_state 0-hit, planned files absent, N2890 free, ledger 2353 / registry 23533 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched (127).']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'is_campaign': a('bool', '            if(state.isCampaign()){', 'state.isCampaign() gate for researched rebuild.'),
        'content_entries': a('Array', '                    for(Content c : content.getBy(type)){', 'Precomputed content.getBy(type) entries in ContentType.all order.'),
        'existing_researched': a('Array', '                state.rules.researched.clear();', 'state.rules.researched before the call; cleared only in campaign.'),
        'rules_json': a('Variant', '            stream.writeUTF(JsonIO.write(state.rules));', 'Precomputed JsonIO.write(state.rules).'),
        'map_locales_json': a('Variant', '            stream.writeUTF(JsonIO.write(state.mapLocales));', 'Precomputed JsonIO.write(state.mapLocales).'),
        'map_tags': a('Variant', '            SaveIO.getSaveWriter().writeStringMap(stream, state.map.tags);', 'state.map.tags for writeStringMap.'),
        'wave': a('int', '            stream.writeInt(state.wave);', 'state.wave.'),
        'wavetime': a('float', '            stream.writeFloat(state.wavetime);', 'state.wavetime, written as float32.'),
        'tick': a('float', '            stream.writeDouble(state.tick);', 'state.tick, written as double.'),
        'seed0': a('int', '            stream.writeLong(GlobalVars.rand.seed0);', 'GlobalVars.rand.seed0.'),
        'seed1': a('int', '            stream.writeLong(GlobalVars.rand.seed1);', 'GlobalVars.rand.seed1.'),
        'player_id': a('int', '            stream.writeInt(player.id);', 'player.id written before player body.'),
        'player': a('Variant', '            player.write(new Writes(stream));', 'Player descriptor written via new Writes(stream).'),
        'throw_at': a('int', '        }catch(IOException e){', 'Descriptor throw leg index; -1 = no IOException.')
    }
    method_outputs = {
        'ops': a('Array', '    public static void writeWorld(Player player, OutputStream os){', 'Write ops in exact Java order.'),
        'researched': a('Array', '                state.rules.researched.clear();', 'Researched list after campaign rebuild or passthrough.'),
        'error': a('Variant', '            throw new RuntimeException(e);', 'RuntimeException wrapping IOException, or null.')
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
        ('N2890', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2890', {})
    source_symbols.upsert_source_slice(GODOT, 'N2890', dict(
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
