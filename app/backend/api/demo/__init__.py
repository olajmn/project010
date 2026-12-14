"""The public demo's checks in front of the API (README.md)."""

from backend.api.demo.check import guard
from backend.api.demo.settings import ENABLED, MAP_START_DEPTH, START_PROJECT

__all__ = ["ENABLED", "MAP_START_DEPTH", "START_PROJECT", "guard"]
