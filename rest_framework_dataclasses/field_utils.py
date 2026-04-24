from __future__ import annotations

import dataclasses
import inspect

from typing import Any, Dict, Generic, Mapping, Optional, Type, TypeVar

from rest_framework.utils.model_meta import RelationInfo

from rest_framework_dataclasses import typing_utils
from rest_framework_dataclasses.types import Dataclass

T = TypeVar('T', bound=Dataclass)
AnyT = TypeVar('AnyT')


@dataclasses.dataclass
class DataclassDefinition(Generic[T]):
    dataclass_type: Type[T]
    fields: Dict[str, dataclasses.Field[Any]]
    field_types: Dict[str, type]


@dataclasses.dataclass
class TypeInfo:
    is_many: bool
    is_mapping: bool
    is_final: bool
    is_nullable: bool
    base_type: type
    container_type: Optional[type]


def get_dataclass_definition(dataclass_type: Type[T]) -> DataclassDefinition[T]:
    """
    Given a dataclass class, returns a dictionary mapping field names to
    `dataclasses.Field` instances describing all fields on the dataclass.
    """
    pass


def get_type_info(tp: type) -> TypeInfo:
    """
    Reduce iterable and optional types to their 'base' types.
    """
    pass


def get_relation_info(type_info: TypeInfo) -> RelationInfo:
    """
    Given a type_info that references a Model, extract the RelationInfo.
    """
    pass


def lookup_type_in_mapping(mapping: Mapping[type, AnyT], key: type) -> AnyT:
    # Allow all types, including special forms, to be used when they're present in the mapping
    pass
