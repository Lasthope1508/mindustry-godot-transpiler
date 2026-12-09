"""ContentAsset.hashData() (N2645, bundled).

ContentAsset.hashData() (core/src/mindustry/mod/data/ContentAsset.java) is one of the six
bundled methods of N2645 (batch C8-33,
C8-29 SLOT-B12, Tier B, the
mixed singles x6 bundle bundles into 1 slice
number: same frame style, MIRROR
java_source; N2645 ports GenerateFilter.GenerateInput.tile(float, float), SectorDamage.cost(Tile), SerpuloPlanetGenerator.allowNumberedLaunch(Sector), Item.getAllOres(), ContentAsset.hashData(), Liquid.getAnimationFrame()):
    public String hashData(){
        return type.name() + "_" + DataAssetCache.encodeHash(Strings.sha256(data));
    }

Bundled-slice note: this script registers ONLY
the ContentAsset.hashData(). The other five methods have
their own register scripts and merge into the
SAME N2645 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N1999 precedent); the merge
is idempotent and order preserving, so the scripts
run in draft order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/data/ContentAsset.java'
PROOF = '/root/C08ContentAssetHashDataProof'
OWNER = 'SourceDataAssetState.source_content_asset_hash_data_state'
TESTS = ['test_c08_content_asset_hash_data_registration', 'test_all_c08_content_asset_hash_data_input_evidence_is_exact', 'test_content_asset_hash_data_state', 'test_reference_graph_and_actual_c08_content_asset_hash_data']
# The slice sources the N2645 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/mod/data/ContentAsset.java',
]
EXACT_EXPRS = ['    public String hashData(){', '        return type.name() + "_" + DataAssetCache.encodeHash(Strings.sha256(data));', 'public class ContentAsset extends DataAsset{']
JAVA_METHOD = 'ContentAsset.hashData()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['ContentAsset.hashData() Windows Godot proof -- debt in GOAL.md section 5: the N2645 proof runs headless on Linux here and waits for a Windows Godot run.', 'ContentAsset.hashData() is CLEAN, verified by the main thread (2026-12-09), no twin-register needed: java_method `ContentAsset.hashData()` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_content_asset_hash_data_state` symbols before this slice. No GD function computes this yet.', 'The other five N2645 methods (GenerateFilter.GenerateInput.tile(float, float), SectorDamage.cost(Tile), SerpuloPlanetGenerator.allowNumberedLaunch(Sector), Item.getAllOres(), Liquid.getAnimationFrame()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the ContentAsset.hashData().', 'encodeHash is ported verbatim from DataAssetCache.java:52-86: base32 without padding over the 32 digest bytes (alphabet ABCDEFGHIJKLMNOPQRSTUVWXYZ234567), 6 groups of 5 bytes -> 8 chars plus the last 2 bytes -> 4 chars, 52 chars total. GD has no unsigned right shift, but the 40-bit accumulator is non-negative so >> equals >>> here.', 'SHA-256 comes from Godot HashingContext (same standard as java.security MessageDigest); Strings.sha256 hashes the UTF-8 bytes of the string. Proof vectors cross-checked against Python hashlib + base32 (2026-12-09): "" -> 4OYMIQUY7QOBJGX36TEJS35ZEQT24QPEMSNZGTFESWMRW6CSXBKQ, "hello" -> FTZE3OS7WCRQ4JXIHMVMLOPCTYNRMHS4D6TUEXTTAQZWFE4LTASA.']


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
        'type_name': a('String', 'type.name() + "_"', 'The content type name (ContentAsset.java:36).'),
        'data': a('String', 'Strings.sha256(data)', 'The asset data string, hashed as UTF-8 bytes (ContentAsset.java:36).')
    }
    method_outputs = {
        'hash': a('String', '        return type.name() + "_" + DataAssetCache.encodeHash(Strings.sha256(data));', 'The type name plus "_" plus the base32-encoded SHA-256 of the data (ContentAsset.java:36).')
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
        ('N2645', OWNER, 'source_content_asset_hash_data', JAVA_FILE, 'mindustry.mod.data.ContentAsset', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentAsset.hashData() state from core/src/mindustry/mod/data/ContentAsset.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentAsset.hashData() state from core/src/mindustry/mod/data/ContentAsset.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2645', {})
    source_symbols.upsert_source_slice(GODOT, 'N2645', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.data.ContentAsset'),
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
