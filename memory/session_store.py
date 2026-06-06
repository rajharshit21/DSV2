"""
memory/session_store.py

Purpose
-------
Temporary runtime memory for
current Streamlit session.
"""

from __future__ import annotations

from typing import Any


class SessionStore:

    def __init__(self):

        self._memory = {}

    def set(
        self,
        key: str,
        value: Any
    ) -> None:

        self._memory[key] = value

    def get(
        self,
        key: str,
        default=None
    ):

        return self._memory.get(
            key,
            default
        )

    def exists(
        self,
        key: str
    ) -> bool:

        return key in self._memory

    def delete(
        self,
        key: str
    ) -> None:

        self._memory.pop(
            key,
            None
        )

    def clear(self):

        self._memory.clear()

    def all(self):

        return self._memory


session_store = SessionStore()