"""Register ModListing.toString() (N2627, bundled).

ModListing.toString() (ModListing.java:11-24) is the sixth
of the six bundled methods of N2627 (batch C8-30, C8-28
SLOT-B6, Tier B, draft section 2 -- the whole
mixed-singles bundle bundles into 1 slice number: same
frame style, mirror java_source; N2627 ports Sector.name
+ Planet.getLastSector + World.getQuadBounds +
PayloadSeq.contains(Seq) + ModMeta.getMinMajor +
ModListing.toString):
    public String toString(){
        return "ModListing{" +
        "repo='" + repo + '\'' +
        ", name='" + name + '\'' +
        ", internalName='" + internalName + '\'' +
        ", author='" + author + '\'' +
        ", lastUpdated='" + lastUpdated + '\'' +
        ", description='" + description + '\'' +
        ", minGameVersion='" + minGameVersion + '\'' +
        ", hasScripts=" + hasScripts +
        ", hasJava=" + hasJava +
        ", stars=" + stars +
        '}';
    }
on `public class ModListing` (ModListing.java:4). A pure
concatenation of the ten toString fields in Java order;
the other ModListing fields (iosCompatible,
legacyCompatible, contentTypes) are NOT in the Java body
and are never read here.

Bundled-slice note: this script registers ONLY
the ModListing toString. The other five methods
have their own register scripts and merge into the
SAME N2627 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is idempotent
and order preserving, so the scripts run in draft
order and any single run leaves the entry
coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
MODLISTING = 'core/src/mindustry/mod/ModListing.java'
PROOF = '/root/C08ModListingToStringProof'
SOURCE_MOD_LISTING_TO_STRING_STATE_OWNER = 'SourceModsState.source_mod_listing_to_string_state'
TESTS = ['test_c08_mod_listing_to_string_registration', 'test_all_c08_mod_listing_to_string_input_evidence_is_exact', 'test_mod_listing_to_string_state', 'test_reference_graph_and_actual_c08_mod_listing_to_string']
# The slice sources the N2627 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/mod/ModListing.java',
]
FORMULA = '        return "ModListing{" +'
EXACT_EXPRS = [
    '    public String toString(){',
    FORMULA,
    'public class ModListing{',
]
JAVA_METHOD = 'ModListing.toString()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'ModListing.toString() Windows Godot proof -- debt in GOAL.md section 5: the N2627 proof runs headless on Linux here and waits for a Windows Godot run.',
    'ModListing.toString() is CLEAN, verified by the main thread (2026-12-08), no twin-register needed: java_method `ModListing.toString()` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_mod_listing_to_string_state` symbols before this slice. No GD function stringifies a mod listing yet.',
    'The other five N2627 methods (Sector.name(), Planet.getLastSector(), World.getQuadBounds(Rect), PayloadSeq.contains(Seq), ModMeta.getMinMajor()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the ModListing toString.',
    'The GD function concatenates the ten toString fields in Java order; the other ModListing fields (iosCompatible, legacyCompatible, contentTypes) are NOT in the Java body and are never read here. Booleans print as "true"/"false" via str(bool).to_lower() (the Map.toString N2595 precedent).',
    'The first return line `return "ModListing{" +` is the return literal for the pair check (the Map.toString N2595 precedent); the final `\'}\';` line is generic and is NOT used as a pair.',
]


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
    def a(typ, expr, rule, source=MODLISTING, **extra):
        return backed(typ, source, expr, rule, **extra)

    mod_listing_to_string_inputs = {
        'repo': a('String', '    public String repo, name, internalName, author, lastUpdated, description, minGameVersion;', 'The mod repo (ModListing.java:5, `repo`): the repository String, precomputed.'),
        'name': a('String', '    public String repo, name, internalName, author, lastUpdated, description, minGameVersion;', 'The mod name (ModListing.java:5, `name`): the display name String, precomputed.'),
        'internal_name': a('String', '    public String repo, name, internalName, author, lastUpdated, description, minGameVersion;', 'The mod internal name (ModListing.java:5, `internalName`): the internal name String, precomputed.'),
        'author': a('String', '    public String repo, name, internalName, author, lastUpdated, description, minGameVersion;', 'The mod author (ModListing.java:5, `author`): the author String, precomputed.'),
        'last_updated': a('String', '    public String repo, name, internalName, author, lastUpdated, description, minGameVersion;', 'The last-updated stamp (ModListing.java:5, `lastUpdated`): the update stamp String, precomputed.'),
        'description': a('String', '    public String repo, name, internalName, author, lastUpdated, description, minGameVersion;', 'The mod description (ModListing.java:5, `description`): the description String, precomputed.'),
        'min_game_version': a('String', '    public String repo, name, internalName, author, lastUpdated, description, minGameVersion;', 'The minimum game version (ModListing.java:5, `minGameVersion`): the version String, precomputed.'),
        'has_scripts': a('bool', '    public boolean hasScripts, hasJava, iosCompatible, legacyCompatible;', 'Whether the mod has scripts (ModListing.java:6, `hasScripts`): precomputed.'),
        'has_java': a('bool', '    public boolean hasScripts, hasJava, iosCompatible, legacyCompatible;', 'Whether the mod has Java code (ModListing.java:6, `hasJava`): precomputed.'),
        'stars': a('int', '    public int stars;', 'The star count (ModListing.java:8, `public int stars;`): the star count, precomputed -- a real int.'),
    }
    mod_listing_to_string_outputs = {
        'to_string': a('String', FORMULA, 'The mod listing string (ModListing.java:11-24): the ten fields concatenated in Java order -- a real String (TYPE_STRING).'),
    }
    return mod_listing_to_string_inputs, mod_listing_to_string_outputs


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
    mod_listing_to_string_inputs, mod_listing_to_string_outputs = definitions()

    entries = [
        ('N2627', SOURCE_MOD_LISTING_TO_STRING_STATE_OWNER, 'source_mod_listing_to_string_state', MODLISTING, 'mindustry.mod.ModListing', JAVA_METHOD, mod_listing_to_string_inputs, mod_listing_to_string_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            # Zero params: skip the input schema entirely (the
            # N2486/N2422 precedent) -- an empty keys object fails
            # state-schema validation.
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ModListing.toString() state from ModListing.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ModListing.toString() state from ModListing.java.'))
        all_names.extend(names)

    # The N2627 ledger entry is shared by the six bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2627', {})
    source_symbols.upsert_source_slice(GODOT, 'N2627', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), MODLISTING),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.ModListing'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), SOURCE_MOD_LISTING_TO_STRING_STATE_OWNER),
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
