"""
---------------------------------------------------------
File : temp_file.py

MathsPaste Backend

Temporary File Utilities

Responsible for creating and deleting temporary files.

No export logic should exist here.
---------------------------------------------------------
"""

from pathlib import Path
from tempfile import NamedTemporaryFile


class TempFile:
    """
    Temporary file helper.
    """

    @staticmethod
    def create(
        suffix: str,
        content: str,
    ) -> Path:
        """
        Create a temporary file.

        Parameters
        ----------
        suffix
            File extension.

        content
            File content.

        Returns
        -------
        Path
            Temporary file path.
        """

        temp = NamedTemporaryFile(
            delete=False,
            suffix=suffix,
            mode="w",
            encoding="utf-8",
        )

        temp.write(content)

        temp.close()

        return Path(temp.name)

    @staticmethod
    def delete(
        file_path: Path,
    ):
        """
        Delete a temporary file.
        """

        if file_path.exists():
            file_path.unlink()