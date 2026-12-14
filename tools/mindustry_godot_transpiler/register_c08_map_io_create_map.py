"""MapIO.createMap(Fi, boolean) (N2761, bundled).

MapIO.createMap(Fi, boolean) (MapIO.java:37-47) is one of the six
MapIO map/pixmap methods of N2761 (research C8-37
SLOT-B4, Tier B, canonical-only -- io/ has no /type/,
nothing mirrors into the type JSONs).

Pixmap-frame confirmed by main thread at numbering (2026-12-14): pixmap descriptor grid of int colors (no real texture), generatePreview(Tiles) minimapColor/colorFor-result precomputed per tile + y-flip in GD, writeImage hasColor/hasBuilding condition verbatim; createMap header/version/tags descriptor + unknown-version throw message built in GD, writeMap embed flag + SaveOptions descriptor + IOException wrap, loadMap delegates SaveIO.load sibling (C1 not yet done -- descriptor op).

Frame: header/version/tags descriptor -- stream reads precomputed (version int, save-writer presence, meta tags Dictionary, Version.build); GD builds the unknown-version throw message verbatim and parses width/height from tags with StringMap.getInt semantics (missing/invalid -> 0). Map descriptor keeps tags by identity.

GD home deviation: draft said SourceMapState/SourceSaveIOState, but stem convention wins -- existing map_io_* stems (is_image N2698, color_for N2655) live in SourceTypeIOState.gd, so all six N2761 functions go there, in Java order around them (createMap..generatePreview between isImage:24 and colorFor:208, writeImage:215 after colorFor). Canonical-only: io/ has no /type/, no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 74c25e26 (2026-12-14) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator), the
decl+return pair 0-hit in every slice's exact_exprs,
the registry has 0 `source_map_io_create_map_state` symbols,
planned files absent, and the GD symbol 0-hit before
this slice. colorFor (already ported N2655) is not
re-taken and its exact_exprs are not quoted.

Bundled-slice note: this script registers ONLY
MapIO.createMap(Fi, boolean). The other five methods of the bundle have
their own register scripts and merge into the SAME
N2761 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent and
order preserving, so the scripts run in bundle order
and any single run leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/MapIO.java'
PROOF = '/root/C08MapIOCreateMapProof'
OWNER = 'SourceTypeIOState.source_map_io_create_map_state'
TESTS = ['test_c08_map_io_create_map_registration', 'test_all_c08_map_io_create_map_input_evidence_is_exact', 'test_map_io_create_map_state', 'test_reference_graph_and_actual_c08_map_io_create_map']
SLICE_SOURCES = [
    'core/src/mindustry/io/MapIO.java',
]
EXACT_EXPRS = ['    public static Map createMap(Fi file, boolean custom) throws IOException{', '            SaveIO.readHeader(stream);', '            int version = stream.readInt();', '            if(ver == null) throw new IOException("Unknown save version: " + version + ". Are you trying to load a save from a newer version?");', '            return new Map(file, tags.getInt("width"), tags.getInt("height"), tags, custom, version, Version.build);', 'public class MapIO{']
JAVA_METHOD = 'MapIO.createMap(Fi, boolean)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['MapIO.createMap(Fi, boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2761 proof runs headless on Linux here and waits for a Windows Godot run.', 'MapIO.createMap(Fi, boolean) is CLEAN, verified FREE-check 6 steps at HEAD 74c25e26 (2026-12-14): java_method 0-hit (whitespace-normalized, `(` terminator), decl+return pair 0-hit in ledger exact_exprs, registry 0 `source_map_io_create_map_state` symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Pixmap-frame confirmation: Pixmap-frame confirmed by main thread at numbering (2026-12-14): pixmap descriptor grid of int colors (no real texture), generatePreview(Tiles) minimapColor/colorFor-result precomputed per tile + y-flip in GD, writeImage hasColor/hasBuilding condition verbatim; createMap header/version/tags descriptor + unknown-version throw message built in GD, writeMap embed flag + SaveOptions descriptor + IOException wrap, loadMap delegates SaveIO.load sibling (C1 not yet done -- descriptor op).', 'Frame (research C8-37 SLOT-B4): Frame: header/version/tags descriptor -- stream reads precomputed (version int, save-writer presence, meta tags Dictionary, Version.build); GD builds the unknown-version throw message verbatim and parses width/height from tags with StringMap.getInt semantics (missing/invalid -> 0). Map descriptor keeps tags by identity.', "Bundled-slice note: this script registers ONLY MapIO.createMap(Fi, boolean). The other five MapIO map/pixmap methods of the N2761 bundle have their own register scripts and merge into the SAME N2761 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home deviation: draft said SourceMapState/SourceSaveIOState, but stem convention wins -- existing map_io_* stems (is_image N2698, color_for N2655) live in SourceTypeIOState.gd, so all six N2761 functions go there, in Java order around them (createMap..generatePreview between isImage:24 and colorFor:208, writeImage:215 after colorFor). Canonical-only: io/ has no /type/, no mirror.']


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
        'file': a('String', '    public static Map createMap(Fi file, boolean custom) throws IOException{', 'Fi file descriptor (path string); stored on the Map descriptor verbatim.'),
        'custom': a('bool', '    public static Map createMap(Fi file, boolean custom) throws IOException{', 'custom flag passed through to the Map constructor.'),
        'version': a('int', '            int version = stream.readInt();', 'Save version int read after the header (precomputed stream read).'),
        'save_writer_present': a('bool', '            SaveVersion ver = SaveIO.getSaveWriter(version);', 'Whether SaveIO.getSaveWriter(version) returned non-null (precomputed).'),
        'tags': a('Dictionary', '            StringMap tags = new StringMap();', 'Meta StringMap descriptor read from the meta region; width/height parsed in GD via getInt semantics.'),
        'build': a('int', '            return new Map(file, tags.getInt("width"), tags.getInt("height"), tags, custom, version, Version.build);', 'Version.build precomputed int stored on the Map descriptor.'),
    }
    method_outputs = {
        'throws': a('bool', '            if(ver == null) throw new IOException("Unknown save version: " + version + ". Are you trying to load a save from a newer version?");', 'True when no save writer exists for the version.'),
        'message': a('String', '            if(ver == null) throw new IOException("Unknown save version: " + version + ". Are you trying to load a save from a newer version?");', 'Unknown-version IOException message built in GD; empty on success.'),
        'map': a('Dictionary', '            return new Map(file, tags.getInt("width"), tags.getInt("height"), tags, custom, version, Version.build);', 'Map descriptor {file,width,height,tags,custom,version,build}; empty when throws.'),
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
        ('N2761', OWNER, 'source_map_io_create_map_state', JAVA_FILE, 'mindustry.io.MapIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MapIO.createMap(Fi, boolean) state from MapIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MapIO.createMap(Fi, boolean) state from MapIO.java.'))
        all_names.extend(names)

    # The N2761 ledger entry is shared by the four bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2761', {})
    source_symbols.upsert_source_slice(GODOT, 'N2761', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.MapIO'),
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
