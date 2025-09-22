from uuid import uuid4

from django.db import models


class BaseModelMixin(models.Model):
    '''provides a base model with the fundamental fields'''
    id = models.UUIDField(
        default=uuid4,
        unique=True,
        primary_key=True,
        db_index=True
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )
    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        abstract = True
