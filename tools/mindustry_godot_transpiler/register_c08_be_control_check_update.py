"""BeControl.checkUpdate(Boolc) register (N2909, C8-48 SLOT-C3, canonical-only).

Descriptor frame (http delegate, SteamAdmin N2905 precedent; Http/Jval callee-results): the error leg calls done(false) with no log and no Core.app.post; the submit leg parses tag_name (default "0") with arc Strings.parseInt, which returns Integer.MIN_VALUE for non-numeric/overflow text instead of throwing -- correcting the C8-48 draft risk note, which claimed a throw; only a newer build resolves the first headless/desktop asset (missing assets or no match throws, done never called), assigns updateAvailable/updateBuild/updateUrl before posting, and inside the post showUpdateDialog() runs before done(true); the not-newer leg posts done(false) and keeps stale update fields. FREE-check at HEAD 0c83c58c: java_method exact/prefix 0-hit for BeControl.init() and BeControl.checkUpdate(Boolc) (siblings active/isUpdateAvailable N2630, different names -- no twin, no shorthand-credit), characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (init decl owned by N2688/N2739/N2800/N2816 decl-share; try/catch/e.printStackTrace()/brace/});/}else{ generic), registry stem boundary and GD symbol 0-hit, planned files absent, N2909 free in ledger/GOAL/registry/git log, ledger 2372 / registry 24076 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/net/BeControl.java'
PROOF = '/root/C08BeControlCheckUpdateProof'
OWNER = 'SourceNetState.source_be_control_check_update_state'
PREFIX = 'source_be_control_check_update_state'
TESTS = ['test_c08_be_control_check_update_registration', 'test_all_c08_be_control_check_update_input_evidence_is_exact', 'test_be_control_check_update_state', 'test_reference_graph_and_actual_c08_be_control_check_update']
SLICE_SOURCES = ['core/src/mindustry/net/BeControl.java']
EXACT_EXPRS = ['    public void checkUpdate(Boolc done){', '        Http.get("https://api.github.com/repos/Anuken/MindustryBuilds/releases/latest")', '        .error(e -> {', "            //don't log the error, as it would clog output if there is no internet. make sure it's handled to prevent infinite loading.", '            done.get(false);', '        .submit(res -> {', '            Jval val = Jval.read(res.getResultAsString());', '            int newBuild = Strings.parseInt(val.getString("tag_name", "0"));', '            if(newBuild > Version.build){', '                Jval asset = val.get("assets").asArray().find(v -> v.getString("name", "").startsWith(headless ? "Mindustry-BE-Server" : "Mindustry-BE-Desktop"));', '                String url = asset.getString("browser_download_url", "");', '                updateAvailable = true;', '                updateBuild = newBuild;', '                updateUrl = url;', '                Core.app.post(() -> {', '                    showUpdateDialog();', '                    done.get(true);', '                Core.app.post(() -> done.get(false));']
JAVA_METHOD = 'BeControl.checkUpdate(Boolc)'
JAVA_CLASS = 'mindustry.net.BeControl'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['BeControl.checkUpdate(Boolc) Windows Godot proof -- debt in GOAL.md section 5: the N2909 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: outcome selects the Http error vs submit callback; parse_error models Jval.read throwing; val_is_object false models getString on a non-object Jval (UnsupportedOperationException from asObject); tag_name/assets/asset fields are Jval values where null is absent-or-JSON-null (getString default applies), String/number stringify, bool/array/object throw UnsupportedOperationException from asString; assets null is a missing key (NullPointerException at asArray), a non-array assets value throws UnsupportedOperationException; show_dialog_error and done_throw_error model those callbacks throwing; done_present false models a null Boolc. Owned generic lines not re-claimed: }else{, }); and brace lines.', 'Deviation from draft risk note: arc Strings.parseInt(String) delegates to parseInt(s, Integer.MIN_VALUE), so a non-numeric, empty, sign-only or overflowing tag yields -2147483648 and takes the not-newer post done(false) leg; it does not throw and done is still called. ASCII digit leg only (Character.digit unicode digits not modeled).', 'FREE-check at HEAD 0c83c58c: java_method exact/prefix 0-hit for BeControl.init() and BeControl.checkUpdate(Boolc) (siblings active/isUpdateAvailable N2630, different names -- no twin, no shorthand-credit), characteristic body literals 0-hit in exact_exprs except owned generic lines not re-claimed (init decl owned by N2688/N2739/N2800/N2816 decl-share; try/catch/e.printStackTrace()/brace/});/}else{ generic), registry stem boundary and GD symbol 0-hit, planned files absent, N2909 free in ledger/GOAL/registry/git log, ledger 2372 / registry 24076 before slice. Canonical-only (net/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'outcome': a('String', '        .submit(res -> {', 'Which Http callback fires: error or submit. Registration of both callbacks always happens.'),
        'http_error': a('Variant', '        .error(e -> {', 'Throwable delivered to the error callback; deliberately not logged, only done(false) runs.'),
        'result_text': a('String', 'Jval.read(res.getResultAsString())', 'Response body string handed to Jval.read in the submit leg.'),
        'parse_error': a('Variant', '            Jval val = Jval.read(res.getResultAsString());', 'Throwable name from Jval.read on malformed JSON, or null; throws inside submit, done never called.'),
        'val_is_object': a('bool', 'val.getString("tag_name", "0")', 'Whether the parsed Jval is an object; getString on a non-object throws UnsupportedOperationException via asObject.'),
        'tag_name': a('Variant', 'val.getString("tag_name", "0")', 'tag_name Jval value: null (absent/JSON null) defaults to "0", String/number stringify, bool/array/object throw UnsupportedOperationException.'),
        'version_build': a('int', 'if(newBuild > Version.build)', 'Version.build compared strictly: only newBuild greater than it resolves an asset.'),
        'headless': a('bool', 'headless ? "Mindustry-BE-Server" : "Mindustry-BE-Desktop"', 'Selects the asset name prefix: Mindustry-BE-Server headless, Mindustry-BE-Desktop otherwise.'),
        'assets': a('Variant', 'val.get("assets").asArray()', 'assets Jval: null (missing key) NullPointerExceptions at asArray, a non-array throws UnsupportedOperationException, an array is searched in order. Only read on the newer leg.'),
        'update_available': a('bool', '                updateAvailable = true;', 'Prior updateAvailable field; stale true survives error, throw-before-assign and not-newer legs.'),
        'update_build': a('int', '                updateBuild = newBuild;', 'Prior updateBuild field; overwritten only on the newer leg after the asset resolves.'),
        'update_url': a('Variant', '                updateUrl = url;', 'Prior updateUrl field; overwritten only on the newer leg after the asset resolves.'),
        'show_dialog_error': a('Variant', '                    showUpdateDialog();', 'Throwable name from showUpdateDialog() inside the post, or null; fields are already assigned and done(true) never runs.'),
        'done_present': a('bool', '                    done.get(true);', 'Whether the Boolc done callback is non-null; null NullPointerExceptions at whichever done.get leg runs.'),
        'done_throw_error': a('Variant', 'done.get(false);', 'Throwable name thrown by the done callback itself, or null; propagates out of the error callback or the post.'),
    }
    method_outputs = {
        'ops': a('Array', '        Http.get("https://api.github.com/repos/Anuken/MindustryBuilds/releases/latest")', 'Ordered ops: http_get, then error leg done false with no log/post markers, or submit leg jval_read, core_app_post, show_update_dialog, done.'),
        'done_called': a('bool', 'done.get(false);', 'Whether the done callback was actually invoked (false on submit throws, dialog throw, or null done).'),
        'done_value': a('Variant', '                    done.get(true);', 'Value passed to done: true only on the newer leg after the dialog, false on error/not-newer legs, null when never called.'),
        'done_via': a('Variant', '                Core.app.post(() -> done.get(false));', 'How done was reached: error_callback directly, or post via Core.app.post; null when never called.'),
        'post_scheduled': a('bool', '                Core.app.post(() -> {', 'Whether Core.app.post was scheduled: both submit legs that reach it, never the error leg or submit throws.'),
        'show_dialog_called': a('bool', '                    showUpdateDialog();', 'Whether showUpdateDialog() ran inside the post, before done(true).'),
        'error': a('Variant', '            Jval val = Jval.read(res.getResultAsString());', 'Thrown Throwable name escaping the callback (parse, shape, asset, dialog or done throw), or null.'),
        'new_build': a('Variant', '            int newBuild = Strings.parseInt(val.getString("tag_name", "0"));', 'Parsed tag build: Integer.MIN_VALUE for non-numeric/overflow tags (arc parseInt never throws), null when the tag read itself threw.'),
        'tag_string': a('Variant', 'val.getString("tag_name", "0")', 'Resolved tag_name string after the "0" default and number stringification, or null when getString threw.'),
        'asset_prefix': a('Variant', 'headless ? "Mindustry-BE-Server" : "Mindustry-BE-Desktop"', 'Asset name prefix evaluated only on the newer leg; null on error/not-newer/early-throw legs.'),
        'matched_asset_name': a('Variant', 'find(v -> v.getString("name", "").startsWith(', 'Name of the first asset starting with the prefix, or null when none matched or the leg never searched.'),
        'update_available': a('bool', '                updateAvailable = true;', 'updateAvailable after: true on the newer leg (assigned before the post), prior stale value otherwise.'),
        'update_build': a('int', '                updateBuild = newBuild;', 'updateBuild after: newBuild on the newer leg, prior stale value otherwise.'),
        'update_url': a('Variant', '                updateUrl = url;', 'updateUrl after: matched asset browser_download_url ("" default when absent) on the newer leg, prior stale value otherwise.'),
        'http_error': a('Variant', '        .error(e -> {', 'The http error delivered to the error callback, echoed unlogged; null on the submit leg.'),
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
        ('N2909', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2909', {})
    source_symbols.upsert_source_slice(GODOT, 'N2909', dict(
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
