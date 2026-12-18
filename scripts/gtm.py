"""Consent-gated analytics for the static Riva website.

Google Tag Manager and Metricool are not written into HTML. assets/consent.js
injects them only after an explicit Accept choice.
"""

import re


CONSENT_TAG = '<script src="/assets/consent.js"></script>'

TRACKER_PATTERNS = (
    re.compile(
        r"[ \t]*<!-- Google Tag Manager -->\s*<script>.*?</script>\s*<!-- End Google Tag Manager -->\s*",
        re.DOTALL,
    ),
    re.compile(
        r"[ \t]*<!-- Google Tag Manager \(noscript\) -->\s*<noscript>.*?</noscript>\s*<!-- End Google Tag Manager \(noscript\) -->\s*",
        re.DOTALL,
    ),
    re.compile(
        r"[ \t]*<noscript>\s*<iframe[^>]+googletagmanager\.com/ns\.html[^>]*>\s*</iframe>\s*</noscript>\s*",
        re.DOTALL | re.IGNORECASE,
    ),
    re.compile(
        r"<script>\s*\(function \(\) \{\s*var host = window\.location\.hostname;.*?tracker\.metricool\.com.*?</script>\s*",
        re.DOTALL,
    ),
)


def strip_trackers(document: str) -> str:
    """Remove hardcoded GTM and Metricool loaders."""
    for pattern in TRACKER_PATTERNS:
        document = pattern.sub("\n", document)
    return document


def ensure_consent(document: str) -> str:
    """Reference the shared consent loader once, without loading any tracker."""
    document = strip_trackers(document)
    if "/assets/consent.js" in document:
        return document
    document, count = re.subn(
        r"(<head(?:\s[^>]*)?>)",
        rf"\1\n{CONSENT_TAG}",
        document,
        count=1,
        flags=re.IGNORECASE,
    )
    if count != 1:
        raise ValueError("HTML document must contain one opening head tag")
    return document


def inject_gtm(document: str) -> str:
    """Backward-compatible name. Installs the consent gate, not a GTM snippet."""
    return ensure_consent(document)
