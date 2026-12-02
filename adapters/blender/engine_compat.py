"""Pure helpers for Blender render-engine compatibility."""


def eevee_engine_for_version(version, available_engines):
    """Select an Eevee engine exposed by this Blender build.

    Prefer Eevee Next when the runtime exposes it; otherwise fall back to
    legacy Eevee. Version numbers are diagnostic only because Blender builds
    and distributions may expose different engine enums.
    """
    available = {str(engine) for engine in available_engines}
    for candidate in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
        if candidate in available:
            return candidate

    version_label = ".".join(str(part) for part in version)
    available_label = ", ".join(sorted(available)) or "<none>"
    raise RuntimeError(
        f"No supported Eevee engine in Blender {version_label}; "
        f"available engines: {available_label}"
    )
