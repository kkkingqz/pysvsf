from dataclasses import dataclass

from django.core.cache import cache


TAG_INDEX_PREFIX = "sb:tag:"
GLOBAL_INDEX_KEY = "sb:global:index"


def make_tag_index_key(tag: str) -> str:
    return f"{TAG_INDEX_PREFIX}{tag}"


@dataclass
class CacheTagIndex:
    backend = cache

    def add_key(self, cache_key: str, tags: list[str]):
        if not cache_key:
            return

        self._add_to_global_index(cache_key)

        for tag in tags:
            self._add_to_tag(tag, cache_key)

    def invalidate_tag(self, tag: str) -> int:
        tag_key = make_tag_index_key(tag)
        keys = self.backend.get(tag_key, set())

        deleted_count = 0

        for cache_key in keys:
            self.backend.delete(cache_key)
            deleted_count += 1

        self.backend.delete(tag_key)

        return deleted_count

    def invalidate_tags(self, tags: list[str]) -> int:
        deleted_count = 0

        for tag in tags:
            deleted_count += self.invalidate_tag(tag)

        return deleted_count

    def invalidate_all(self) -> int:
        keys = self.backend.get(GLOBAL_INDEX_KEY, set())

        deleted_count = 0

        for cache_key in keys:
            self.backend.delete(cache_key)
            deleted_count += 1

        self.backend.delete(GLOBAL_INDEX_KEY)

        return deleted_count

    def _add_to_tag(self, tag: str, cache_key: str):
        tag_key = make_tag_index_key(tag)
        keys = self.backend.get(tag_key, set())

        keys.add(cache_key)

        # Индекс тегов живёт дольше самого кэша.
        # Старые ключи могут остаться, это нормально:
        # delete() по несуществующему ключу безопасен.
        self.backend.set(tag_key, keys, timeout=None)

    def _add_to_global_index(self, cache_key: str):
        keys = self.backend.get(GLOBAL_INDEX_KEY, set())

        keys.add(cache_key)

        self.backend.set(GLOBAL_INDEX_KEY, keys, timeout=None)