from __future__ import annotations

"""
Abstract away the runtime introspection on type hints behind an at least mostly-sane interface.

Unfortunately, Python does not really have an API for that. As such, we're mostly poking around in the internals of the
typing module and use heuristics that seem to work for common type hints. There's fairly extensive test coverage to both
document what should be supported here, and to see what needs to be fixed for a new Python version.

Requirements for this module:

  * Support for Python 3.7 and above
  * Support both immediate and postponed evaluation of annotations (PEP 563, i.e. `from __future__ import annotations`)
  * Support collection generics from the typing module (i.e. typing.List[int])
  * Support standard collection generics (PEP 585, i.e. list[int])
  * Support pipe operator syntax for unions (PEP 604, i.e. int | str)

Note that there was some promising development in the `typing_inspect` module, but it is still marked experimental and
development seems to have stalled. Maybe in the future?
"""
import collections.abc
import sys
import types
import typing

from .types import Final, Literal

# types.UnionType was added in Python 3.10 for new PEP 604 pipe union syntax
if sys.version_info >= (3, 10):
    UNION_TYPES = (typing.Union, types.UnionType)
else:
    UNION_TYPES = (typing.Union,)

# typing.get_origin() and typing.get_args() were added in Python 3.8
if sys.version_info >= (3, 8):
    get_origin = typing.get_origin
    get_args = typing.get_args
else:
    # This is only for Python 3.7, so we don't have to worry about typing._BaseGenericAlias
    def get_origin(tp: type) -> type:
        pass

    def get_args(tp: type) -> typing.Tuple:
        pass

# Some implementation notes:
# * We detect if types are a generic by whether their origin is not None.
# * Some origins (most notably literals) aren't a type, so before doing issubclass() on an origin, we need to check
#   if it's a type.


def get_resolved_type_hints(tp: type) -> typing.Dict[str, type]:
    """
    Get the resolved type hints of an object.

    Resolving the type hints means converting any stringified type hint into an actual type object. These can come from
    either forward references (PEP 484), or postponed evaluation (PEP 563).
    """
    pass


def is_iterable_type(tp: type) -> bool:
    """
    Test if the given type is iterable.

    Some examples of iterable type hints are:

        Iterable[str]
        Collection[str]
        Mapping[str, int]
        Sequence[str]
        List[str]
        Set[str]
        Dict[str, int]
        Generator[str, int, int]

    """
    pass


def get_container_type(tp: type) -> typing.Optional[type]:
    """
    Return the unsubscripted container type of the given type.

    Some examples of container types are:

        Iterable[str] -> Iterable
        List[str] -> list
        Dict[str, int] -> dict

    """
    pass


def get_iterable_element_type(tp: type) -> type:
    """
    Get the type of elements in an iterable.
    """
    pass


def is_mapping_type(tp: type) -> bool:
    """
    Test if the given type is a mapping.

    Some examples of mapping type hints are:

        Mapping[str, int]
        Dict[str, int]

    """
    pass


def get_mapping_value_type(tp: type) -> type:
    """
    Get the type of values in a mapping.
    """
    pass


def is_optional_type(tp: type) -> bool:
    """
    Test if the given type is optional.

    Some examples of optional type hints are:

        Optional[int]
        Union[int, None]
        Literal[0, None]

    """
    pass


def get_optional_type(tp: type) -> type:
    """
    Get the type that is made optional.
    """
    pass


def is_union_type(tp: type) -> bool:
    """
    Test if the given type is a union type type.
    """
    pass


def get_union_choices(tp: type) -> typing.List[type]:
    """
    Get the possible values for a union type.
    """
    pass


def is_literal_type(tp: type) -> bool:
    """
    Test if the given type is a literal expression.
    """
    pass


def get_literal_choices(tp: type) -> typing.List[typing.Union[str, bytes, int, bool, None]]:
    """
    Get the possible values for a literal type.
    """
    pass


def is_final_type(tp: type) -> bool:
    """
    Test if the given type is a final type.
    """
    pass


def get_final_type(tp: type) -> type:
    """
    Get the type that is made final.
    """
    pass


def is_type_variable(tp: type) -> bool:
    """
    Test if the given type is a variable type.
    """
    pass


def get_type_variable_substitution(tp: type) -> type:
    """
    Get the substitute for a variable type.
    """
    pass
