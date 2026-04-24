from __future__ import annotations

import collections
import copy
import dataclasses
import datetime
import decimal
import uuid
from collections import OrderedDict
from enum import Enum
from typing import cast, Any, Dict, Generic, Iterable, List, Mapping, Optional, Tuple, Type, TypeVar

import rest_framework.fields
import rest_framework.serializers
from django.core.exceptions import ImproperlyConfigured
from django.db.models import Model
from django.utils.functional import cached_property
from rest_framework.fields import empty
from rest_framework.relations import HyperlinkedRelatedField, PrimaryKeyRelatedField
from rest_framework.utils.field_mapping import get_relation_kwargs

from rest_framework_dataclasses import fields, field_utils, typing_utils
from rest_framework_dataclasses.field_utils import get_dataclass_definition, DataclassDefinition, TypeInfo
from rest_framework_dataclasses.types import Dataclass


# Define some types to make type hinting more readable
KWArgs = Dict[str, Any]
SerializerField = rest_framework.fields.Field
SerializerFieldDefinition = Tuple[Type[SerializerField], KWArgs]
T = TypeVar('T', bound=Dataclass)
AnyT = TypeVar('AnyT')


# Helper function create a dataclass instance
def _create_instance(dataclass_type: Type[T], fields_map: Dict[str, dataclasses.Field[Any]], values: KWArgs) -> T:
    pass


# Helper function to strip the empty sentinel value and replace it with the default value from a dataclass
def _strip_empty_sentinels(data: AnyT, instance: Optional[AnyT] = None) -> AnyT:
    pass


# noinspection PyMethodMayBeStatic
class DataclassSerializer(rest_framework.serializers.Serializer, Generic[T]):
    """
    A `DataclassSerializer` is just a regular `Serializer`, except that:

    * A set of default fields are automatically populated.
    * A set of default validators are automatically populated.
    * Default `.create()` and `.update()` implementations are provided.

    The process of automatically determining a set of serializer fields based on the dataclass fields is slightly
    complex, but you almost certainly don't need to dig into the implementation.

    If the `DataclassSerializer` class *doesn't* generate the set of fields that you need you should either declare the
    extra/differing fields explicitly on the serializer class, or simply use a `Serializer` class.
    """

    # The mapping of field types to serializer fields
    serializer_field_mapping: Mapping[type, Type[SerializerField]] = {
        int:                rest_framework.fields.IntegerField,
        float:              rest_framework.fields.FloatField,
        bool:               rest_framework.fields.BooleanField,
        str:                rest_framework.fields.CharField,
        decimal.Decimal:    fields.DefaultDecimalField,
        datetime.date:      rest_framework.fields.DateField,
        datetime.datetime:  rest_framework.fields.DateTimeField,
        datetime.time:      rest_framework.fields.TimeField,
        datetime.timedelta: rest_framework.fields.DurationField,
        uuid.UUID:          rest_framework.fields.UUIDField,
        list:               fields.IterableField,
        dict:               fields.MappingField,
    }
    serializer_related_field: Type[SerializerField] = PrimaryKeyRelatedField
    serializer_union_field: Type[SerializerField] = fields.UnionField

    # Unfortunately this cannot be an actual field as Python processes the class before it defines the class, but this
    # comes close enough.
    @property
    def serializer_dataclass_field(self) -> Type[SerializerField]:
        pass

    # Type hints for fields on the parent class
    _declared_fields: Dict[str, SerializerField]
    _validated_data: T

    # Type hints for fields
    dataclass: Type[T]

    # Override constructor to allow "anonymous" usage by passing the dataclass type and extra kwargs as a constructor
    # parameter instead of via a Meta class.
    def __init__(self, *args: Any, **kwargs: Any):
        self.dataclass = kwargs.pop('dataclass', None)
        self.extra_kwargs = kwargs.pop('extra_kwargs', None)
        super(DataclassSerializer, self).__init__(*args, **kwargs)

    @classmethod
    def many_init(cls, *args: Any, **kwargs: Any) -> DataclassListSerializer[T]:
        """
        Implements the creation of a `DataclassListSerializer` parent class when `many=True` is used.
        """
        pass

    # Parse and validate the configuration to a more usable format

    @cached_property
    def dataclass_definition(self) -> DataclassDefinition[T]:
        # Determine the dataclass that we should operate on.
        pass

    # Default `create` and `update` behavior...

    def create(self, validated_data: T) -> T:
        pass

    def update(self, instance: T, validated_data: T) -> T:
        pass

    def save(self, **kwargs: KWArgs) -> T:
        pass

    # Determine the fields to apply...

    def get_fields(self) -> Dict[str, SerializerField]:
        """
        Return the dict of field names -> field instances that should be used for `self.fields` when instantiating the
        serializer.
        """
        pass

    # Methods for determining the set of field names to include...

    def get_field_names(self) -> Iterable[str]:
        """
        Returns the list of all field names that should be created when instantiating this serializer class. This is
        based on the default set of fields, but also takes into account the `Meta.fields` or `Meta.exclude` options
        if they have been specified.
        """
        pass

    def get_default_field_names(self, declared_fields: Iterable[str]) -> Iterable[str]:
        """
        Return the default list of field names that will be used if the `Meta.fields` option is not specified.
        """
        pass

    # Methods for constructing serializer fields...

    def create_field(self, field_name: str, extra_kwargs: KWArgs) -> SerializerField:
        # Get the source field (this can be useful to represent a single dataclass field in multiple ways in the
        # serialization state).
        pass

    def build_typed_field(self, field_name: str, type_info: TypeInfo,
                          extra_kwargs: KWArgs) -> SerializerFieldDefinition:
        """
        Create a serializer field for a typed dataclass field.
        """
        pass

    def build_composite_field(self, field_name: str, type_info: TypeInfo,
                              extra_kwargs: KWArgs) -> SerializerFieldDefinition:
        """
        Create a composite (mapping or list) field.
        """
        pass

    def build_standard_field(self, field_name: str, type_info: TypeInfo) -> SerializerFieldDefinition:
        """
        Create regular dataclass fields.
        """
        pass

    def build_relational_field(self, field_name: str, type_info: TypeInfo) -> SerializerFieldDefinition:
        """
        Create fields for models.
        """
        pass

    def build_union_field(self, field_name: str, type_info: TypeInfo,
                          extra_kwargs: KWArgs) -> SerializerFieldDefinition:
        """
        Create UnionField from a union type.
        """
        pass

    def build_enum_field(self, field_name: str, type_info: TypeInfo) -> SerializerFieldDefinition:
        """
        Create EnumField from a Enum type.
        """
        pass

    # noinspection PyUnusedLocal
    def build_literal_field(self, field_name: str, type_info: TypeInfo) -> SerializerFieldDefinition:
        """
        Create ChoiceField from a Literal[...] type.
        """
        pass

    def build_dataclass_field(self, field_name: str, type_info: TypeInfo) -> SerializerFieldDefinition:
        """
        Create fields for dataclasses.
        """
        pass

    # noinspection PyUnusedLocal
    def build_property_field(self, field_name: str) -> SerializerFieldDefinition:
        """
        Create a read only field for dataclass methods and properties.
        """
        pass

    def build_unknown_field(self, field_name: str) -> SerializerFieldDefinition:
        """
        Raise an error on any unknown fields.
        """
        pass

    # Methods for determining additional keyword arguments to apply...

    def include_extra_kwargs(self, kwargs: KWArgs, extra_kwargs: KWArgs) -> KWArgs:
        """
        Include any `extra_kwargs` that have been included for this field, possibly removing any incompatible existing
        keyword arguments.
        """
        pass

    def get_extra_kwargs(self) -> KWArgs:
        """
        Return a dictionary mapping field names to a dictionary of additional keyword arguments.
        """
        pass

    # Methods to convert between internal normalized value and serialized representation.

    def to_internal_value(self, data: Dict[str, Any]) -> T:
        """
        Convert a dictionary representation of the dataclass containing only primitive values to a dataclass instance.
        """
        pass

    @cached_property
    def validated_data(self) -> T:
        """
        Replace empty sentinel value with default value in public representation. Note that this doesn't work for
        partial updates.
        """
        pass


class DataclassListSerializer(rest_framework.serializers.ListSerializer, Generic[T]):
    # Type hints for (private) fields on the parent class
    _validated_data: List[T]

    def save(self, **kwargs: KWArgs) -> T:
        pass

    @cached_property
    def validated_data(self) -> List[T]:
        """
        Replace empty sentinel value with default value in public representation.
        """
        pass


class HyperlinkedDataclassSerializer(DataclassSerializer, Generic[T]):
    serializer_related_field = HyperlinkedRelatedField

    @property
    def serializer_dataclass_field(self) -> Type[SerializerField]:
        pass
