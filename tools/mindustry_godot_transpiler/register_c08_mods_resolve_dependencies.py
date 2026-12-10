"""Register Mods.resolveDependencies(Seq) (N2665, bundled).

Mods.resolveDependencies(Seq) (Mods.java:1059-1087) is one of the two bundled methods of N2665 (batch C8-37, C8-31 SLOT-C5, Tier C):
    public OrderedMap<String, ModState> resolveDependencies(Seq<ModMeta> metas){
        var context = new ModResolutionContext();

        for(var meta : metas){
            Seq<ModDependency> dependencies = new Seq<>();
            for(var dependency : meta.dependencies){
                dependencies.add(new ModDependency(dependency, true));
            }
            for(var dependency : meta.softDependencies){
                dependencies.add(new ModDependency(dependency, false));
            }
            context.dependencies.put(meta.internalName, dependencies);
        }

        for(var key : context.dependencies.keys()){
            if(context.ordered.contains(key)){
                continue;
            }
            resolve(key, context);
            context.visited.clear();
        }

        var result = new OrderedMap<String, ModState>();
        for(var name : context.ordered){
            result.put(name, ModState.enabled);
        }
        result.putAll(context.invalid);
        return result;
    }
on `public class Mods implements Loadable` (Mods.java:33). Frame: the metas arrive precomputed as an Array of {internal_name, dependencies, soft_dependencies} dicts (ModMeta.dependencies / softDependencies are Seq<String>, ModMeta.java fields internalName/dependencies/softDependencies); the settings bools arrive precomputed as a Dictionary keyed by mod name (Java reads Core.settings.getBool("mod-" + name + "-enabled", true) inside resolve(), default true); the top-level key order arrives precomputed as `keys` (Java iterates context.dependencies.keys(), arc ObjectMap hash order -- not insertion order -- so the caller supplies the order). GD builds the ModResolutionContext itself and recurses through source_mods_resolve_state (this slice). The result is an ordered Dictionary: context.ordered names first (ModState.enabled), then context.invalid entries in putAll order.

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 1a107d8d (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, "(" terminator), the
decl+body lines are 0-hit in ledger exact_exprs,
the registry has 0
`source_mods_resolve_dependencies_state`
symbols and the GD symbol is 0-hit before this
slice.

Bundled-slice note: this script registers ONLY
Mods.resolveDependencies(Seq). The other
method of the bundle (resolve(String,
ModResolutionContext)) has its own register
script and merges into the SAME N2665
ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent
and order preserving, so the scripts run in
bundle order (resolveDependencies first, Java 1059, then
resolve, Java 1089) and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/Mods.java'
PROOF = '/root/C08ModsResolveDependenciesProof'
OWNER = 'SourceModsState.source_mods_resolve_dependencies_state'
TESTS = ['test_c08_mods_resolve_dependencies_registration', 'test_all_c08_mods_resolve_dependencies_input_evidence_is_exact', 'test_mods_resolve_dependencies_state', 'test_reference_graph_and_actual_c08_mods_resolve_dependencies']
# The slice sources the N2665 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/mod/Mods.java',
]
DECL = '    public OrderedMap<String, ModState> resolveDependencies(Seq<ModMeta> metas){'
FORMULA = '        return result;'
EXACT_EXPRS = ['    public OrderedMap<String, ModState> resolveDependencies(Seq<ModMeta> metas){', '        var context = new ModResolutionContext();', '            context.dependencies.put(meta.internalName, dependencies);', '            resolve(key, context);', '            context.visited.clear();', '        result.putAll(context.invalid);', '        return result;', 'public class Mods implements Loadable{']
JAVA_METHOD = 'Mods.resolveDependencies(Seq)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['Mods.resolveDependencies(Seq) Windows Godot proof -- debt in GOAL.md section 5: the N2665 proof runs headless on Linux here and waits for a Windows Godot run.', 'Mods.resolveDependencies(Seq) is CLEAN, verified by the main thread (2026-12-10, HEAD 1a107d8d): java_method 0-hit (whitespace-normalized, "(" terminator), the decl+body lines are 0-hit in ledger exact_exprs, the registry has 0 `source_mods_resolve_dependencies_state` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed.', 'Frame (C8-31 SLOT-C5): GD receives `metas` (Array of {internal_name, dependencies, soft_dependencies} dicts, ModMeta.java fields), `keys` (Array of internal names in Java context.dependencies.keys() iteration order -- arc ObjectMap hash order, NOT insertion order, so the caller supplies the order; modeling arc\'s ObjectMap hash table in GD is out of scope), and `settings_enabled` (Dictionary name -> bool, default true, consumed by the resolve() recursion for Core.settings.getBool("mod-" + name + "-enabled", true)). GD builds the ModResolutionContext itself and recurses through source_mods_resolve_state (this slice).', 'Bundled-slice note: this script registers ONLY Mods.resolveDependencies(Seq). The other method of the bundle (resolve(String, ModResolutionContext)) has its own register script and merges into the SAME N2665 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.', 'Reference vectors (cross-checked 2026-12-10 against an independent Python implementation of the same Java algorithm): linear chain A->B->C with keys [A,B,C] -> {C: enabled, B: enabled, A: enabled}; keys [B,A] over independent A,B -> {B: enabled, A: enabled}; A hard-deps missing M -> {A: missingDependencies}; A soft-deps missing M -> {A: enabled}; circular A<->B -> {A: incompleteDependencies, B: incompleteDependencies}; A hard-deps disabled B -> {B: enabled, A: incompleteDependencies}; A soft-deps disabled B -> {B: enabled, A: enabled}; A hard-deps missing M plus independent B -> {B: enabled, A: missingDependencies} (invalid entries land after ordered entries, the putAll order).']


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
        'metas': a('Array', '    public OrderedMap<String, ModState> resolveDependencies(Seq<ModMeta> metas){', 'The mod metas to order (Mods.java:1059), precomputed as an Array of {internal_name, dependencies, soft_dependencies} dicts (ModMeta.java fields).'),
        'keys': a('Array', '        for(var key : context.dependencies.keys()){', 'The top-level iteration order (Mods.java:1073), precomputed as an Array of internal names in Java context.dependencies.keys() order (arc ObjectMap hash order).'),
        'settings_enabled': a('Dictionary', '                if(((!context.ordered.contains(dependency.name) && !resolve(dependency.name, context)) || !Core.settings.getBool("mod-" + dependency.name + "-enabled", true)) && dependency.required){', 'The "mod-<name>-enabled" settings bools (Mods.java:1098), precomputed as a Dictionary keyed by mod name; absent names default to true. Consumed by the resolve() recursion.'),
    }
    method_outputs = {
        'result': a('Dictionary', '        return result;', 'The ordered loading map (Mods.java:1086): context.ordered names first with ModState.enabled, then context.invalid entries in putAll order.'),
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
        ('N2665', OWNER, 'source_mods_resolve_dependencies_state', JAVA_FILE, 'mindustry.mod.Mods', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Mods.resolveDependencies(Seq) state from core/src/mindustry/mod/Mods.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Mods.resolveDependencies(Seq) state from core/src/mindustry/mod/Mods.java.'))
        all_names.extend(names)

    # The N2665 ledger entry is shared by the two bundled
    # methods: merge this method's data into whatever the
    # sibling script already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2665', {})
    source_symbols.upsert_source_slice(GODOT, 'N2665', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.Mods'),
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
