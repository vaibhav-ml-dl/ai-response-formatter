"""
---------------------------------------------------------
File : BaseExporter.py

MathsPaste Backend

Base Exporter

Every exporter must inherit from this class and
implement the export() method.

This provides a consistent contract for all exporters.
---------------------------------------------------------
"""

from abc import ABC, abstractmethod


class BaseExporter(ABC):
    """
    Abstract base class for all exporters.
    """

    @abstractmethod
    def export(self, context):
        """
        Export the given context.

        Parameters
        ----------
        context
            ExportContext object.

        Returns
        -------
        Export result.
        """
        raise NotImplementedError(
            "Exporter must implement export()."
        )