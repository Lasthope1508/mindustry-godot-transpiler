"""NetworkIO.loadWorld(InputStream) register (N2890, C8-44 SLOT-C1, canonical-only).

Stream descriptor (F1 precedent): Time.clear; JsonIO.read rules/locales from readUTF; new Map(readStringMap); wave/wavetime(float32)/tick/seed0/seed1; Groups.clear; stream id read, player.reset, player.read, id assigned AFTER read (read may overwrite), player.add; readDataPatches, content header, readMap(world.context), team blocks, markers, custom chunks. IOException wrapped in RuntimeException; finally always clears temporary mapper, even on throw. Callee bodies are callee-result descriptors, not re-ported.
FREE-check at HEAD 7bd5e61e: ledger 2353 / registry 23533 before slice, N2890 free, planned files absent, GD symbol source_network_io_load_world_state 0-hit, java_method/prefix/bare 0-hit, body literals 0-hit. Canonical-only: java_source is net/, no mirror contract touched. GD home SourceNetState.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/NetworkIO.java'
PROOF = '/root/C08NetworkIOLoadWorldProof'
OWNER = 'SourceNetState.source_network_io_load_world_state'
PREFIX = 'source_network_io_load_world_state'
TESTS = ['test_c08_network_io_load_world_registration', 'test_all_c08_network_io_load_world_input_evidence_is_exact', 'test_network_io_load_world_state', 'test_reference_graph_and_actual_c08_network_io_load_world']
SLICE_SOURCES = ['core/src/mindustry/net/NetworkIO.java']
EXACT_EXPRS = ['    public static void loadWorld(InputStream is){', '        try(DataInputStream stream = new DataInputStream(is)){', '            state.rules = JsonIO.read(Rules.class, stream.readUTF());', '            state.mapLocales = JsonIO.read(MapLocales.class, stream.readUTF());', '            state.map = new Map(SaveIO.getSaveWriter().readStringMap(stream));', '            state.wave = stream.readInt();', '            state.wavetime = stream.readFloat();', '            state.tick = stream.readDouble();', '            GlobalVars.rand.seed0 = stream.readLong();', '            GlobalVars.rand.seed1 = stream.readLong();', '            Reads read = new Reads(stream);', '            int id = stream.readInt();', '            player.reset();', '            player.read(read);', '            player.id = id;', '            SaveIO.getSaveWriter().readDataPatches(stream);', '            SaveIO.getSaveWriter().readContentHeader(stream);', '            SaveIO.getSaveWriter().readMap(stream, world.context);', '            SaveIO.getSaveWriter().readTeamBlocks(stream);', '            SaveIO.getSaveWriter().readMarkers(stream);', '            SaveIO.getSaveWriter().readCustomChunks(stream);']
JAVA_METHOD = 'NetworkIO.loadWorld(InputStream)'
JAVA_CLASS = 'mindustry.net.NetworkIO'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['NetworkIO.loadWorld(InputStream) Windows Godot proof -- debt in GOAL.md section 5: the N2890 proof runs headless on Linux here and waits for a Windows Godot run.', 'Stream descriptor (F1 precedent): Time.clear; JsonIO.read rules/locales from readUTF; new Map(readStringMap); wave/wavetime(float32)/tick/seed0/seed1; Groups.clear; stream id read, player.reset, player.read, id assigned AFTER read (read may overwrite), player.add; readDataPatches, content header, readMap(world.context), team blocks, markers, custom chunks. IOException wrapped in RuntimeException; finally always clears temporary mapper, even on throw. Callee bodies are callee-result descriptors, not re-ported. Generic/owned lines (try/catch/finally, isCampaign gate, ContentType loop, researched.add, Time.clear, Groups.clear, player.add, setTemporaryMapper) already exact-owned elsewhere (N2781/N2788/N2730/N2698/N2778/N2772/N2755/N2813/N2773) are not re-claimed.', 'FREE-check at HEAD 7bd5e61e: java_method NetworkIO.loadWorld(InputStream) 0-hit exact/prefix/bare (writeWorld bare hit is SaveVersion.writeWorldEntities N2779, different class), decl+body literals 0-hit in exact_exprs, registry stem and GD symbol source_network_io_load_world_state 0-hit, planned files absent, N2890 free, ledger 2353 / registry 23533 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched (127).']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'rules_utf': a('Variant', '            state.rules = JsonIO.read(Rules.class, stream.readUTF());', 'readUTF payload for JsonIO.read(Rules.class).'),
        'map_locales_utf': a('Variant', '            state.mapLocales = JsonIO.read(MapLocales.class, stream.readUTF());', 'readUTF payload for JsonIO.read(MapLocales.class).'),
        'map_tags': a('Variant', '            state.map = new Map(SaveIO.getSaveWriter().readStringMap(stream));', 'Precomputed readStringMap result wrapped in new Map.'),
        'wave': a('int', '            state.wave = stream.readInt();', 'state.wave readInt.'),
        'wavetime': a('float', '            state.wavetime = stream.readFloat();', 'state.wavetime readFloat (float32).'),
        'tick': a('float', '            state.tick = stream.readDouble();', 'state.tick readDouble.'),
        'seed0': a('int', '            GlobalVars.rand.seed0 = stream.readLong();', 'GlobalVars.rand.seed0 readLong.'),
        'seed1': a('int', '            GlobalVars.rand.seed1 = stream.readLong();', 'GlobalVars.rand.seed1 readLong.'),
        'player_id': a('int', '            int id = stream.readInt();', 'Stream player id, assigned only after player.read.'),
        'throw_at': a('int', '        }catch(IOException e){', 'Descriptor throw leg index; -1 = no IOException.')
    }
    method_outputs = {
        'ops': a('Array', '    public static void loadWorld(InputStream is){', 'Read ops in exact Java order, finally leg last.'),
        'state': a('Dictionary', '            state.wave = stream.readInt();', 'Assigned state fields from completed legs only.'),
        'error': a('Variant', '            throw new RuntimeException(e);', 'RuntimeException wrapping IOException, or null.'),
        'temporary_mapper_cleared': a('bool', '            content.setTemporaryMapper(null);', 'finally content.setTemporaryMapper(null) always runs.')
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
