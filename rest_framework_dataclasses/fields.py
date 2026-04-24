import collections.abc
from typing import Any, Dict, Generic, Mapping, Type, TypeVar, Union, Optional

from django.core.exceptions import ImproperlyConfigured
from rest_framework.exceptions import ValidationError
from rest_framework.fields import Field, ChoiceField, DecimalField, DictField, ListField
from rest_framework_dataclasses import field_utils

T = TypeVar('T')


class DefaultDecimalField(DecimalField):
    def __init__(self, **kwargs):
        if 'max_digits' not in kwargs:
            kwargs['max_digits'] = None
        if 'decimal_places' not in kwargs:
            # Maybe this should be configurable, but it doesn't seem that useful. File an issue if you want it to.
            kwargs['decimal_places'] = 2

        super(DefaultDecimalField, self).__init__(**kwargs)


class EnumField(ChoiceField):
    def __init__(self, enum_class, by_name=False, **kwargs):
        self.enum_class = enum_class
        self.by_name = by_name
        if 'choices' not in kwargs:
            kwargs['choices'] = [(self.to_representation(member), member.name) for member in self.enum_class]

        super(EnumField, self).__init__(**kwargs)

    def to_internal_value(self, data):
        pass

    def to_representation(self, value):
        # Some external libraries expect to be able to call to_representation() with the key from the choices
        # array, which seems at least somewhat reasonable. See #40.
        pass


class IterableField(ListField):
    def __init__(self, **kwargs):
        self.container = kwargs.pop('container', list)
        super(IterableField, self).__init__(**kwargs)

    def to_internal_value(self, value):
        pass


class MappingField(DictField):
    def __init__(self, **kwargs):
        self.container = kwargs.pop('container', dict)
        super(MappingField, self).__init__(**kwargs)

    def to_internal_value(self, value):
        pass


class UnionField(Field, Generic[T]):
    # Name of the field with the tag that identifies which of the member types is contained in the field.
    discriminator_field_name = 'type'
    # Name for `nest_value` fields.
    value_field_name = 'value'

    child_fields: Dict[str, Field]
    type_mapping: Dict[type, str]

    def __init__(self,
                 child_fields: Mapping[type, Union[Field, Type[Field]]],
                 *,
                 nest_value: bool = False,
                 discriminator_field_name: Optional[str] = None,
                 value_field_name: Optional[str] = None,
                 **kwargs: Any):
        super().__init__(**kwargs)
        self.nest_value = nest_value
        if discriminator_field_name is not None:
            self.discriminator_field_name = discriminator_field_name
        if value_field_name is not None:
            self.value_field_name = value_field_name

        self.child_fields = {}
        self.type_mapping = {}
        for tp, field in child_fields.items():
            discriminator = self.get_discriminator(tp)
            if isinstance(field, type):
                field = field()
            self.child_fields[discriminator] = field
            self.type_mapping[tp] = discriminator

    def get_discriminator(self, tp: type) -> str:
        pass

    def to_representation(self, data: T) -> Dict[str, Any]:
        pass

    def to_internal_value(self, data: Dict[str, Any]) -> T:
        pass
