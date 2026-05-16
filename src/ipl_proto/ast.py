"""AST nodes for the IPL prototype language."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass
class Node:
    pass


@dataclass
class Program(Node):
    body: List[Node]
