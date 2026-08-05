"""
url_validator.py - Intelligent URL Detection & Platform Validation (Phase 5A)

Detects platform, validates URL format, and infers resource type for the
platforms NaijaBoost AI supports. Does NOT attempt to fetch the URL or
assume public accessibility -- network reachability/privacy status can
only be confirmed by the provider/dispatch layer at execution time, so
this module explicitly reports "unknown" for accessibility rather than
guessing.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
from urllib.parse import urlparse

URL_PATTERN = re.compile(r"https?://[^\s]+", re.IGNORECASE)


@dataclass
class PlatformRule:
    platform: str
    domains: List[str]
    # Each entry: (regex, resource_type)
    resource_patterns: List[Any] = field(default_factory=list)


PLATFORM_RULES: List[PlatformRule] = [
    PlatformRule(
        platform="spotify",
        domains=["open.spotify.com", "spotify.com", "spotify.link"],
        resource_patterns=[
            (re.compile(r"/track/([A-Za-z0-9]+)"), "track"),
            (re.compile(r"/album/([A-Za-z0-9]+)"), "album"),
            (re.compile(r"/playlist/([A-Za-z0-9]+)"), "playlist"),
            (re.compile(r"/artist/([A-Za-z0-9]+)"), "artist"),
        ],
    ),
    PlatformRule(
        platform="apple_music",
        domains=["music.apple.com"],
        resource_patterns=[
            # Track check must precede album/playlist since a track URL is
            # commonly nested under an /album/ path with an `?i=` query param.
            (re.compile(r"[?&]i=\d+"), "track"),
            (re.compile(r"/album/"), "album"),
            (re.compile(r"/playlist/"), "playlist"),
            (re.compile(r"/artist/"), "artist"),
        ],
    ),

    PlatformRule(
        platform="audiomack",
        domains=["audiomack.com"],
        resource_patterns=[
            (re.compile(r"/song/"), "track"),
            (re.compile(r"/album/"), "album"),
            (re.compile(r"/playlist/"), "playlist"),
        ],
    ),
    PlatformRule(
        platform="boomplay",
        domains=["boomplay.com"],
        resource_patterns=[
            (re.compile(r"/songs/"), "track"),
            (re.compile(r"/albums/"), "album"),
            (re.compile(r"/artists/"), "artist"),
        ],
    ),
    PlatformRule(
        platform="youtube",
        domains=["youtube.com", "youtu.be", "m.youtube.com"],
        resource_patterns=[
            (re.compile(r"[?&]v=[\w-]+"), "video"),
            (re.compile(r"youtu\.be/[\w-]+"), "video"),
            (re.compile(r"/shorts/[\w-]+"), "short"),
            (re.compile(r"/channel/[\w-]+"), "channel"),
            (re.compile(r"/@[\w.-]+"), "channel"),
            (re.compile(r"/playlist\?list="), "playlist"),
        ],
    ),
    PlatformRule(
        platform="tiktok",
        domains=["tiktok.com", "vm.tiktok.com"],
        resource_patterns=[
            (re.compile(r"/video/\d+"), "video"),
            (re.compile(r"/@[\w.-]+/?$"), "profile"),
        ],
    ),
    PlatformRule(
        platform="instagram",
        domains=["instagram.com"],
        resource_patterns=[
            (re.compile(r"/p/[\w-]+"), "post"),
            (re.compile(r"/reel/[\w-]+"), "reel"),
            (re.compile(r"/stories/[\w.-]+"), "story"),
            (re.compile(r"^/[\w.-]+/?$"), "profile"),
        ],
    ),
    PlatformRule(
        platform="facebook",
        domains=["facebook.com", "fb.com", "fb.watch"],
        resource_patterns=[
            (re.compile(r"/watch/?\?v=\d+"), "video"),
            (re.compile(r"/videos/\d+"), "video"),
            (re.compile(r"/posts/[\w-]+"), "post"),
            (re.compile(r"/groups/[\w-]+"), "group"),
            (re.compile(r"^/[\w.-]+/?$"), "profile"),
        ],
    ),
    PlatformRule(
        platform="linkedin",
        domains=["linkedin.com"],
        resource_patterns=[
            (re.compile(r"/posts/[\w-]+"), "post"),
            (re.compile(r"/company/[\w-]+"), "company"),
            (re.compile(r"/in/[\w-]+"), "profile"),
        ],
    ),
    PlatformRule(
        platform="telegram",
        domains=["t.me", "telegram.me"],
        resource_patterns=[
            (re.compile(r"/joinchat/"), "invite_link"),
            (re.compile(r"/\+"), "invite_link"),
            (re.compile(r"^/[\w-]+/\d+"), "post"),
            (re.compile(r"^/[\w-]+/?$"), "channel"),
        ],
    ),
    PlatformRule(
        platform="x",
        domains=["x.com", "twitter.com"],
        resource_patterns=[
            (re.compile(r"/status/\d+"), "post"),
            (re.compile(r"^/[\w-]+/?$"), "profile"),
        ],
    ),
]

_DOMAIN_LOOKUP: Dict[str, PlatformRule] = {}
for _rule in PLATFORM_RULES:
    for _domain in _rule.domains:
        _DOMAIN_LOOKUP[_domain] = _rule


@dataclass
class URLValidationResult:
    url: str
    is_valid_format: bool
    platform: Optional[str] = None
    resource_type: Optional[str] = None
    accessibility: str = "unknown"  # "unknown" | "not_applicable" -- never guessed as "public"
    reason: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "url": self.url,
            "is_valid_format": self.is_valid_format,
            "platform": self.platform,
            "resource_type": self.resource_type,
            "accessibility": self.accessibility,
            "reason": self.reason,
        }


def extract_url(text: str) -> Optional[str]:
    """Finds the first http(s) URL embedded in free text."""
    match = URL_PATTERN.search(text or "")
    return match.group(0) if match else None


def _normalize_domain(netloc: str) -> str:
    netloc = netloc.lower()
    if netloc.startswith("www."):
        netloc = netloc[4:]
    return netloc


def _match_resource_type(rule: PlatformRule, parsed_url) -> Optional[str]:
    path_and_query = parsed_url.path + ("?" + parsed_url.query if parsed_url.query else "")
    for pattern, resource_type in rule.resource_patterns:
        if pattern.search(parsed_url.geturl()) or pattern.search(path_and_query):
            return resource_type
    return None


def validate_url(url: str) -> URLValidationResult:
    """
    Validates a URL's format, detects its platform, and infers a resource
    type where a matching pattern is known. Accessibility is deliberately
    reported as "unknown" -- this function never claims a resource is
    publicly reachable since that can only be confirmed at dispatch time.
    """
    if not url or not url.strip():
        return URLValidationResult(url=url or "", is_valid_format=False, reason="Empty URL.")

    url = url.strip()
    try:
        parsed = urlparse(url)
    except Exception:
        return URLValidationResult(url=url, is_valid_format=False, reason="Could not parse URL.")

    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        return URLValidationResult(url=url, is_valid_format=False, reason="Not a valid http(s) URL.")

    domain = _normalize_domain(parsed.netloc)
    rule = _DOMAIN_LOOKUP.get(domain)

    if not rule:
        return URLValidationResult(
            url=url,
            is_valid_format=True,
            platform=None,
            resource_type=None,
            accessibility="unknown",
            reason=f"Domain '{domain}' is not a recognized supported platform.",
        )

    resource_type = _match_resource_type(rule, parsed)
    reason = None
    if resource_type is None:
        reason = f"Recognized {rule.platform} domain, but resource type could not be determined from the URL path."

    return URLValidationResult(
        url=url,
        is_valid_format=True,
        platform=rule.platform,
        resource_type=resource_type,
        accessibility="unknown",
        reason=reason,
    )


def detect_and_validate(text: str) -> Optional[URLValidationResult]:
    """Convenience helper: extracts a URL from free text (if any) and validates it."""
    url = extract_url(text)
    if not url:
        return None
    return validate_url(url)


SUPPORTED_PLATFORMS: List[str] = [rule.platform for rule in PLATFORM_RULES]
