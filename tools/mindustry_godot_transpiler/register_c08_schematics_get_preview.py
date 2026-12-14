"""Schematics.getPreview(Schematic) (N2762, bundled).

Schematics.getPreview(Schematic) (Schematics.java:183-194) is one of the five
Schematics base64/preview + Maps error methods of N2762 (research C8-37
SLOT-B5, Tier B, canonical-only -- game/ and maps/ have no /type/,
nothing mirrors into the type JSONs).

base64-frame confirmed by main thread at numbering (2026-12-14): bytes descriptor + GD encodes/decodes Base64 itself (prefix `bXNjaAB` pinned), read trim + read-result descriptor; savePreview/getPreview file/texture descriptor + preview-exists (errored) guard; tryCatchMapError throws flag + message-classify verbatim (legacy/header/other).

Frame: preview-exists (errored) guard verbatim: errored_contains returns error_texture with no ops; else buffer texture descriptor; get_buffer_throws logs the verbatim message built in GD, appends schematic to errored (identity), returns error_texture.

GD home: stem convention matches draft -- schematics_* stems live in
SourceSchematicState.gd, maps_* stems in SourceMapsState.gd; inserted in
Java order around existing siblings. Canonical-only, no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 7c323847 (2026-12-14) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator), the
decl+body pair 0-hit in every slice's exact_exprs,
the registry has 0 `source_schematics_get_preview_state` symbols,
planned files absent, and the GD symbol 0-hit before
this slice. Schematic.addSteamID/removeSteamID
(twin-risk via N2730) and steam/powerProduction
twin-pending are NOT touched.

Bundled-slice note: this script registers ONLY
Schematics.getPreview(Schematic). The other four methods of the bundle have
their own register scripts and merge into the SAME
N2762 ledger entry (combined java_method /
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
JAVA_FILE = 'core/src/mindustry/game/Schematics.java'
PROOF = '/root/C08SchematicsGetPreviewProof'
OWNER = 'SourceSchematicState.source_schematics_get_preview_state'
TESTS = ['test_c08_schematics_get_preview_registration', 'test_all_c08_schematics_get_preview_input_evidence_is_exact', 'test_schematics_get_preview_state', 'test_reference_graph_and_actual_c08_schematics_get_preview']
SLICE_SOURCES = [
    'core/src/mindustry/game/Schematics.java',
]
EXACT_EXPRS = ['    public Texture getPreview(Schematic schematic){', '        if(errored.contains(schematic)) return errorTexture;', '            return getBuffer(schematic).getTexture();', '            Log.err("Failed to get preview for schematic \'@\' (@)", schematic.name(), schematic.file);', '            errored.add(schematic);', 'public class Schematics implements Loadable{']
JAVA_METHOD = 'Schematics.getPreview(Schematic)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['Schematics.getPreview(Schematic) Windows Godot proof -- debt in GOAL.md section 5: the N2762 proof runs headless on Linux here and waits for a Windows Godot run.', 'Schematics.getPreview(Schematic) is CLEAN, verified FREE-check 6 steps at HEAD 7c323847 (2026-12-14): java_method 0-hit (whitespace-normalized, `(` terminator), decl+body pair 0-hit in ledger exact_exprs, registry 0 `source_schematics_get_preview_state` symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed. Schematic.addSteamID/removeSteamID (twin-risk via N2730) and steam/powerProduction twin-pending are NOT touched.', 'base64-frame confirmation: base64-frame confirmed by main thread at numbering (2026-12-14): bytes descriptor + GD encodes/decodes Base64 itself (prefix `bXNjaAB` pinned), read trim + read-result descriptor; savePreview/getPreview file/texture descriptor + preview-exists (errored) guard; tryCatchMapError throws flag + message-classify verbatim (legacy/header/other).', 'Frame (research C8-37 SLOT-B5): preview-exists (errored) guard verbatim: errored_contains returns error_texture with no ops; else buffer texture descriptor; get_buffer_throws logs the verbatim message built in GD, appends schematic to errored (identity), returns error_texture.', "Bundled-slice note: this script registers ONLY Schematics.getPreview(Schematic). The other four methods of the N2762 bundle (Schematics.savePreview(Schematic, Fi), Schematics.getPreview(Schematic), Schematics.writeBase64(Schematic), Schematics.readBase64(String), Maps.tryCatchMapError(UnsafeRunnable)) have their own register scripts and merge into the SAME N2762 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention matches draft -- schematics_* stems live in SourceSchematicState.gd, maps_* stems in SourceMapsState.gd; functions inserted in Java order around existing siblings. Canonical-only: game/ and maps/ have no /type/, no mirror.']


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
        'file': a('String', '    public static void writeMap(Fi file, Map map) throws IOException{', 'Fi file descriptor (path string) the map is written to.'),
        'tags': a('Dictionary', '    public static void writeMap(Fi file, Map map) throws IOException{', 'map.tags descriptor, forwarded as SaveOptions.extraTags by the embed sibling.'),
        'write_throws': a('bool', '        writeMap(file, map, true);', 'Whether the delegate SaveIO.write throws (precomputed); wrapped by the embed sibling.'),
        'error_message': a('String', '        writeMap(file, map, true);', 'Wrapped IOException message (cause toString, precomputed); empty on success.'),
    }
    method_outputs = {
        'throws': a('bool', '        writeMap(file, map, true);', 'True when the delegate write threw and was wrapped.'),
        'message': a('String', '        writeMap(file, map, true);', 'Wrapped IOException message; empty on success.'),
        'options': a('Dictionary', '        writeMap(file, map, true);', 'SaveOptions descriptor from the embed sibling, embed_assets always true here.'),
        'ops': a('Array', '        writeMap(file, map, true);', 'Descriptor ops from the embed sibling (save_io_write).'),
    }
    return method_inputs, method_outputs


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'schematic': a('Dictionary', '    public Texture getPreview(Schematic schematic){', 'Schematic descriptor.'),
        'errored': a('Array', '        if(errored.contains(schematic)) return errorTexture;', 'errored set descriptor (Array, mutated in place on throw).'),
        'errored_contains': a('bool', '        if(errored.contains(schematic)) return errorTexture;', 'Precomputed errored.contains(schematic).'),
        'buffer_texture': a('Variant', '            return getBuffer(schematic).getTexture();', 'getBuffer(schematic).getTexture() descriptor.'),
        'get_buffer_throws': a('bool', '        }catch(Throwable t){', 'Whether getBuffer/getTexture throws (precomputed).'),
        'schematic_name': a('String', '            Log.err("Failed to get preview for schematic \'@\' (@)", schematic.name(), schematic.file);', 'schematic.name() for the log message.'),
        'schematic_file': a('Variant', '            Log.err("Failed to get preview for schematic \'@\' (@)", schematic.name(), schematic.file);', 'schematic.file descriptor (may be null) for the log message.'),
        'error_texture': a('Variant', '        if(errored.contains(schematic)) return errorTexture;', 'errorTexture descriptor.'),
    }
    method_outputs = {
        'texture': a('Variant', '            return getBuffer(schematic).getTexture();', 'Preview texture descriptor or errorTexture.'),
        'ops': a('Array', '            errored.add(schematic);', 'Descriptor ops (log_err / errored_add on throw).'),
        'errored': a('Array', '            errored.add(schematic);', 'errored set after the call (same Array identity).'),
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
        ('N2762', OWNER, 'source_schematics_get_preview_state', JAVA_FILE, 'mindustry.game.Schematics', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Schematics.getPreview(Schematic) state from MapIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Schematics.getPreview(Schematic) state from MapIO.java.'))
        all_names.extend(names)

    # The N2762 ledger entry is shared by the four bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2762', {})
    source_symbols.upsert_source_slice(GODOT, 'N2762', dict(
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
