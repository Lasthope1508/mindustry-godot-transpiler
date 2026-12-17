"""Schematics.read(InputStream) (N2826, bundled).

Schematics.read(InputStream) is one of the six methods of
N2826 (research C8-40 SLOT-B9, Tier B,
canonical-only -- no /type/ source in this
bundle, nothing mirrors into the type JSONs).

Frame: stream/entity-descriptor confirmed by main thread at numbering N2826 (stream/entity precedent); rotated (F6) not ported, rotate delegates to rotated descriptor results; no F1-F6, no twin-register.

FREE-check 6 steps at HEAD 68b464b4 (2026-12-17): java_method full-form + prefix + bare shorthand 0-hit (only overload siblings Schematics.read(Fi) N2825 / Schematics.write(Schematic, Fi) N2776), decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2826 free. No twin.

Bundled-slice note: the six N2826 methods (Schematics.create(int, int, int, int), Schematics.read(InputStream), Schematics.write(Schematic, OutputStream), Schematics.rotate(Schematic, int), SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>), SpawnGroup.createUnit(Team, int)) have their own register scripts merging into the SAME N2826 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.

GD home deviation: SpawnGroup methods live in SourceWaveSpawnRuntimeState.gd (existing SpawnGroup home, stem wins over draft SourceWavesState); Schematics methods in SourceSchematicState.gd, Java order around siblings. Canonical-only: no /type/ source, no mirror.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Schematics.java'
PROOF = '/root/C08SchematicsReadStreamProof'
OWNER = 'SourceSchematicState.source_schematics_read_stream_state'
PREFIX = 'source_schematics_read_stream_state'
TESTS = ['test_c08_schematics_read_stream_registration', 'test_all_c08_schematics_read_stream_input_evidence_is_exact', 'test_schematics_read_stream_state', 'test_reference_graph_and_actual_c08_schematics_read_stream']
SLICE_SOURCES = ['core/src/mindustry/game/Schematics.java']
EXACT_EXPRS = ['    public static Schematic read(InputStream input) throws IOException{', '            if(input.read() != b){', '                throw new IOException("Not a schematic file (missing header).");', '        int ver = input.read();', '        if(ver > version) throw new IOException("Unknown version: " + ver + " (are you trying to load a schematic from a newer version of the game?)");', '            short width = stream.readShort(), height = stream.readShort();', '            if(limitSchematicSize && (width > 128 || height > 128)) throw new IOException("Invalid schematic: Too large (max possible size is 128x128)");', '            int tags = stream.readUnsignedByte();', '            if(map.containsKey("contentMap")){', '                labels = JsonIO.read(String[].class, map.get("labels", "[]"));', '            }catch(Exception ignored){}', '                blocks.put(i, block == null || block instanceof LegacyBlock ? Blocks.air : block);', '            int total = stream.readInt();', '            if(limitSchematicSize && total > 128 * 128) throw new IOException("Invalid schematic: Too many blocks.");', '                Block block = blocks.get(stream.readByte());', '                Object config = ver == 0 ? mapConfig(block, stream.readInt(), position) : TypeIO.readObject(read, false, mapper);', '                if(block != Blocks.air){', '            if(labels != null) out.labels.addAll(labels);']
JAVA_METHOD = 'Schematics.read(InputStream)'
JAVA_CLASS = 'mindustry.game.Schematics'
DEFERRED = ['Schematics.read(InputStream) Windows Godot proof -- debt in GOAL.md section 5: the N2826 proof runs headless on Linux here and waits for a Windows Godot run.', 'Schematics.read(InputStream) FREE-check 6 steps at HEAD 68b464b4 (2026-12-17): java_method full-form + prefix + bare shorthand 0-hit (only overload siblings Schematics.read(Fi) N2825 / Schematics.write(Schematic, Fi) N2776), decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2826 free. No twin.', 'Frame (research C8-40 SLOT-B9): stream/entity-descriptor confirmed by main thread at numbering N2826 (stream/entity precedent); rotated (F6) not ported, rotate delegates to rotated descriptor results; no F1-F6, no twin-register.', "Bundled-slice note: the six N2826 methods (Schematics.create(int, int, int, int), Schematics.read(InputStream), Schematics.write(Schematic, OutputStream), Schematics.rotate(Schematic, int), SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>), SpawnGroup.createUnit(Team, int)) have their own register scripts merging into the SAME N2826 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.", 'GD home deviation: SpawnGroup methods live in SourceWaveSpawnRuntimeState.gd (existing SpawnGroup home, stem wins over draft SourceWavesState); Schematics methods in SourceSchematicState.gd, Java order around siblings. Canonical-only: no /type/ source, no mirror.', 'Schematics.read(InputStream) live side effects are descriptor ops only; no live schematic/world/unit object is ported.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'header_reads': a('Array', '            if(input.read() != b){', 'Source-backed Schematics.read(InputStream) input header_reads.'),
        'version_read': a('int', '        int ver = input.read();', 'Source-backed Schematics.read(InputStream) input version_read.'),
        'limit_schematic_size': a('bool', '            if(limitSchematicSize && (width > 128 || height > 128)) throw new IOException("Invalid schematic: Too large (max possible size is 128x128)");', 'Source-backed Schematics.read(InputStream) input limit_schematic_size.'),
        'width': a('int', '            short width = stream.readShort(), height = stream.readShort();', 'Source-backed Schematics.read(InputStream) input width.'),
        'height': a('int', '            short width = stream.readShort(), height = stream.readShort();', 'Source-backed Schematics.read(InputStream) input height.'),
        'tag_pairs': a('Array', '                map.put(stream.readUTF(), stream.readUTF());', 'Source-backed Schematics.read(InputStream) input tag_pairs.'),
        'labels_result': a('Variant', '                labels = JsonIO.read(String[].class, map.get("labels", "[]"));', 'Source-backed Schematics.read(InputStream) input labels_result.'),
        'labels_throws': a('bool', '            }catch(Exception ignored){}', 'Source-backed Schematics.read(InputStream) input labels_throws.'),
        'block_entries': a('Array', '                blocks.put(i, block == null || block instanceof LegacyBlock ? Blocks.air : block);', 'Source-backed Schematics.read(InputStream) input block_entries.'),
        'total': a('int', '            int total = stream.readInt();', 'Source-backed Schematics.read(InputStream) input total.'),
        'tile_entries': a('Array', '                Block block = blocks.get(stream.readByte());', 'Source-backed Schematics.read(InputStream) input tile_entries.'),
    }
    method_outputs = {
        'schematic': a('Dictionary', '            return out;', 'Source-backed Schematics.read(InputStream) output schematic.'),
        'ops': a('Array', '        try(DataInputStream stream = new DataInputStream(new InflaterInputStream(input))){', 'Source-backed Schematics.read(InputStream) output ops.'),
        'throws': a('bool', '    public static Schematic read(InputStream input) throws IOException{', 'Source-backed Schematics.read(InputStream) output throws.'),
        'message': a('String', '                throw new IOException("Not a schematic file (missing header).");', 'Source-backed Schematics.read(InputStream) output message.'),
        'version': a('int', '        int ver = input.read();', 'Source-backed Schematics.read(InputStream) output version.'),
        'mapper_present': a('bool', '            if(map.containsKey("contentMap")){', 'Source-backed Schematics.read(InputStream) output mapper_present.'),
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
    entries = [('N2826', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2826', {})
    source_symbols.upsert_source_slice(GODOT, 'N2826', dict(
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
