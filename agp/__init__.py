"""agent-governance-panel: data collection and coding tools for studying how
digital platforms govern AI agents.

Modules
-------
- :mod:`agp.http`        polite HTTP client (rate limiting, retries, disk cache)
- :mod:`agp.config`      loader for ``platforms.yaml``
- :mod:`agp.wayback`     Internet Archive CDX listing, sampling and download
- :mod:`agp.ota`         Open Terms Archive version retrieval
- :mod:`agp.robots`      robots.txt parsing for AI crawlers and agents
- :mod:`agp.diff`        text normalisation, version diffs, keyword flags
- :mod:`agp.schema`      codebook schema, validation, coding template
- :mod:`agp.reliability` Krippendorff's alpha and agreement statistics
- :mod:`agp.collect`     end-to-end collection CLI
"""

__version__ = "0.1.0"
