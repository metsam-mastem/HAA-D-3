"""Pure helpers for Blender render-engine compatibility."""


def eevee_engine_for_version(version, available_engines):
    """Select the Eevee engine using the historical version-based rule."""
    return "BLENDER_EEVEE_NEXT" if tuple(version) >= (4, 2, 0) else "BLENDER_EEVEE"
