from django_setup_configuration.fields import DjangoModelRef
from django_setup_configuration.models import ConfigurationModel
from pydantic import UUID4, Field

from objects.token.constants import PermissionModes
from objects.token.models import Permission, TokenAuth


class TokenAuthPermissionConfigurationModel(ConfigurationModel):
    object_type: UUID4 = Field(
        description="The UUID of the objecttype for which permission will be configured for this token."
    )
    mode: PermissionModes = DjangoModelRef(
        Permission, "mode", examples=[mode.value for mode in PermissionModes]
    )


class TokenAuthConfigurationModel(ConfigurationModel):
    permissions: list[TokenAuthPermissionConfigurationModel] = Field(
        default_factory=list, description="List of permissions for this token."
    )

    identifier: str = DjangoModelRef(
        TokenAuth,
        "identifier",
        examples=["application-name"],
    )
    token: str = DjangoModelRef(
        TokenAuth,
        "token",
        examples=["modify-this"],
    )
    contact_person: str = DjangoModelRef(TokenAuth, "contact_person")
    email: str = DjangoModelRef(TokenAuth, "email")
    organization: str = DjangoModelRef(TokenAuth, "organization")
    application: str = DjangoModelRef(TokenAuth, "application")
    administration: str = DjangoModelRef(TokenAuth, "administration")
    is_superuser: bool = DjangoModelRef(TokenAuth, "is_superuser")


class TokenAuthGroupConfigurationModel(ConfigurationModel):
    items: list[TokenAuthConfigurationModel]
