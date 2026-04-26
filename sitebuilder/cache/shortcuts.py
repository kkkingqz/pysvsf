from sitebuilder.cache import cache_invalidator


def invalidate_tag(tag: str) -> int:
    return cache_invalidator.invalidate_tag(tag)


def invalidate_tags(tags: list[str]) -> int:
    return cache_invalidator.invalidate_tags(tags)


def invalidate_all_sitebuilder_cache() -> int:
    return cache_invalidator.invalidate_all()