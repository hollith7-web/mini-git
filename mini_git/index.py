"""메시지와 작성자를 역색인에 등록하고 조건에 맞는 커밋 해시를 찾는다."""

from __future__ import annotations

from collections.abc import Iterator

from .graph import CommitGraph
from .models import Commit


class InvertedIndex:
    """단어나 작성자에서 해당 커밋의 해시 목록을 바로 찾는 역색인."""

    def __init__(self) -> None:
        # 예시: {"login": {"00000002": None}}. 안쪽 사전은 키만 사용한다.
        # 같은 해시를 다시 넣어도 중복되지 않고 처음 추가한 순서가 유지된다.
        self.keywords: dict[str, dict[str, None]] = {}
        self.authors: dict[str, dict[str, None]] = {}

    def add(self, commit: Commit) -> None:
        """메시지의 단어는 소문자로, 작성자 이름은 원문 그대로 기록한다."""
        words = commit.message.lower().split()
        # dict.fromkeys는 중복 단어를 한 번만 남긴다.
        for word in dict.fromkeys(words):
            if word not in self.keywords:
                self.keywords[word] = {}
            self.keywords[word][commit.hash] = None

        if commit.author not in self.authors:
            self.authors[commit.author] = {}
        self.authors[commit.author][commit.hash] = None

    def by_author(self, author: str) -> Iterator[str]:
        return iter(self.authors.get(author, {}))

    def by_keyword(self, query: str, graph: CommitGraph) -> Iterator[str]:
        """검색어의 단어가 같은 순서로 붙어 있는 커밋의 해시를 하나씩 반환한다."""
        phrase = query.lower().split()
        if not phrase:
            return
        # 1. 각 단어가 등장한 커밋 목록을 모은다. 하나라도 없으면 결과가 없다.
        postings = []
        # 반복 단어는 한 번만 조회하되, 원래 검색 문구(phrase)는 그대로 둔다.
        for word in dict.fromkeys(phrase):
            matches = self.keywords.get(word)
            if matches is None:
                return
            postings.append(matches)
        if len(phrase) == 1:
            yield from postings[0]
            return

        # 2. 가장 짧은 목록에서 시작해 모든 단어가 있는 커밋만 남긴다.
        smallest = min(postings, key=len)
        for commit_hash in smallest:
            if not self._has_all_words(commit_hash, postings):
                continue

            # 3. "fix login"을 찾을 때 "fix slow login"은 제외한다.
            message = graph.get(commit_hash).message
            if self._contains_phrase(message.lower().split(), phrase):
                yield commit_hash

    @staticmethod
    def _has_all_words(commit_hash: str, postings: list[dict[str, None]]) -> bool:
        for matches in postings:
            if commit_hash not in matches:
                return False
        return True

    @staticmethod
    def _contains_phrase(words: list[str], phrase: list[str]) -> bool:
        """검색 문구와 같은 길이의 구간을 한 칸씩 옮기며 비교한다."""
        length = len(phrase)
        last_start = len(words) - length
        for start in range(last_start + 1):
            if words[start:start + length] == phrase:
                return True
        return False
