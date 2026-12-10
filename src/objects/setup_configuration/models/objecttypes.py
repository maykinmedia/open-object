from django_setup_configuration.fields import DjangoModelRef
from django_setup_configuration.models import ConfigurationModel

from objects.core.models import ObjectType


class ObjectTypeConfigurationModel(ConfigurationModel):
    uuid: str = DjangoModelRef(ObjectType, "uuid")
    name: str = DjangoModelRef(ObjectType, "name")


class ObjectTypesConfigurationModel(ConfigurationModel):
    items: list[ObjectTypeConfigurationModel]
