"""IPL Prototype language package."""

from .lexer import tokenize
from .parser import parse
from .typechecker import TypeChecker
from .interpreter import Interpreter

__all__ = ["tokenize", "parse", "TypeChecker", "Interpreter"]
__version__ = "0.1.0"
