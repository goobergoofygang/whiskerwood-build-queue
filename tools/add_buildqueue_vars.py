# Build Queue: add every variable BP_MapLoad needs (safe to re-run; existing ones are skipped).
# Run in the Unreal Editor: Tools > Execute Python Script..., or paste into the Output Log's Python console.
import unreal

BP_PATH = "/Game/Mods/BuildQueue/BP_MapLoad"   # change if your blueprint lives elsewhere

VARS = [
    ('HiddenW', 'object', '/Script/ProjectArco.ArcoWidgetBase', False),
    ('OpenW', 'object', '/Script/ProjectArco.ArcoWidgetBase', False),
    ('Queue', 'object', '/Script/Engine.Actor', True),
    ('PausedByUs', 'object', '/Script/Engine.Actor', True),
    ('Sent', 'int', None, False),
    ('Fed', 'int', None, False),
    ('SiteClass', 'class', '/Script/Engine.Actor', False),
]

BEL = unreal.BlueprintEditorLibrary

def find_bp():
    bp = unreal.EditorAssetLibrary.load_asset(BP_PATH)
    if bp:
        return bp
    reg = unreal.AssetRegistryHelpers.get_asset_registry()
    for a in reg.get_assets_by_path("/Game/Mods", recursive=True):
        if str(a.asset_name) == "BP_MapLoad" and "BuildQueue" in str(a.package_path):
            return a.get_asset()
    return None

def pin_type(cat, obj):
    if cat in ("int", "bool", "name", "string", "real", "byte", "text"):
        return BEL.get_basic_type_by_name(cat)
    if cat == "object":
        cls = unreal.load_class(None, obj)
        if cls is None:
            raise RuntimeError("class not found: " + obj)
        return BEL.get_object_reference_type(cls)
    if cat == "class":
        cls = unreal.load_class(None, obj)
        if cls is None:
            raise RuntimeError("class not found: " + obj)
        return BEL.get_class_reference_type(cls)
    if cat == "struct":
        st = unreal.load_object(None, obj)
        if st is None:
            raise RuntimeError("struct not found: " + obj)
        return BEL.get_struct_type(st)
    raise RuntimeError("unknown type " + cat)

bp = find_bp()
if bp is None:
    unreal.log_error("[BuildQueue vars] BP_MapLoad not found. Set BP_PATH at the top of this script.")
else:
    have = set(str(n) for n in BEL.list_member_variable_names(bp, False))
    added, skipped, failed = [], [], []
    for name, cat, obj, arr in VARS:
        if name in have:
            skipped.append(name); continue
        try:
            t = pin_type(cat, obj)
            if arr:
                t = BEL.get_array_type(t)
            if BEL.add_member_variable(bp, name, t):
                added.append(name)
            else:
                failed.append(name)
        except Exception as e:
            failed.append(name + " (" + str(e) + ")")
    unreal.EditorAssetLibrary.save_loaded_asset(bp)
    unreal.log("[BuildQueue vars] added %d: %s" % (len(added), ", ".join(added)))
    unreal.log("[BuildQueue vars] already there: %d" % len(skipped))
    if failed:
        unreal.log_error("[BuildQueue vars] FAILED: " + ", ".join(failed))
    unreal.log("[BuildQueue vars] done. Now paste BP_MapLoad, compile, save and cook.")
