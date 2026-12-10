from collections import defaultdict

from django.conf import settings
from django.db import models
from django.urls import reverse

from notifications_api_common.kanalen import KANAAL_REGISTRY, Kanaal
from rest_framework.request import Request

from objects.core.models import ObjectRecord


class ObjectKanaal(Kanaal):
    def __init__(
        self,
        label: str,
        main_resource: type[ObjectRecord],
        kenmerken: tuple | None = None,
    ):
        # Kanaal validates kenmerken against the notification instance model.
        # Here they describe the Object linked to the ObjectRecord instance.
        self.label = label
        self.main_resource = main_resource

        self.usage = defaultdict(list)  # filled in by metaclass of notifications

        self.kenmerken = kenmerken or ()

        KANAAL_REGISTRY.add(self)

    def get_kenmerken(
        self,
        obj: models.Model,
        data: dict | None = None,
        request: Request | None = None,
    ) -> dict:
        data = data or {}
        return {
            kenmerk: (
                # "type" is missing from data when the client asked for ?fields=url
                data.get("type") or self._object_type_url(obj, request)
                if kenmerk == "object_type"
                else data.get(kenmerk, getattr(obj, kenmerk))
            )
            for kenmerk in self.kenmerken
        }

    def _object_type_url(self, obj: models.Model, request: Request | None) -> str:
        assert isinstance(obj, ObjectRecord)  # our main_resource
        path = reverse("v2:objecttype-detail", args=[obj._object_type.uuid])
        return request.build_absolute_uri(path) if request else path

    @property
    def description(self):
        """For Objects endpoint main resource is ObjectRecord, so adjust info here"""
        kenmerk_template = "* `{kenmerk}`: {help_text}"
        main_resource = self.main_resource.object.field.related_model
        kenmerken = [
            kenmerk_template.format(
                kenmerk=kenmerk,
                help_text=self.get_field(main_resource, kenmerk).help_text,
            )
            for kenmerk in self.kenmerken
        ]

        description = (
            "**Main resource**\n\n"
            "`{options.model_name}`\n\n\n\n"
            "**Kenmerken**\n\n"
            "{kenmerken}"
        ).format(options=main_resource._meta, kenmerken="\n".join(kenmerken))

        return description


KANAAL_OBJECTEN = ObjectKanaal(
    settings.NOTIFICATIONS_KANAAL,
    main_resource=ObjectRecord,
    kenmerken=("object_type",),
)
