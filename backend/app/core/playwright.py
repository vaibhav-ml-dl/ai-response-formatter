"""
---------------------------------------------------------
File : playwright.py

MathsPaste Backend

Playwright Manager

Responsible for managing Playwright instances safely
inside FastAPI's multi-threaded environment.

Important:
Playwright's sync API is not thread-safe.

Each worker thread gets its own Playwright instance
and Chromium browser.

No PDF generation logic should exist here.
---------------------------------------------------------
"""

import threading

from playwright.sync_api import (
    Browser,
    Page,
    Playwright,
    sync_playwright,
)


class PlaywrightManager:
    """
    Thread-local Playwright manager.

    FastAPI can execute synchronous endpoints inside
    different worker threads.

    Playwright's synchronous API is not thread-safe,
    therefore Playwright and Browser instances must
    never be shared between different threads.
    """

    _local = threading.local()

    @classmethod
    def _get_playwright(
        cls,
    ) -> Playwright:
        """
        Return the Playwright instance belonging
        to the current thread.

        A new instance is created automatically
        when the current thread does not have one.
        """

        playwright = getattr(
            cls._local,
            "playwright",
            None,
        )

        if playwright is None:
            playwright = (
                sync_playwright().start()
            )

            cls._local.playwright = (
                playwright
            )

        return playwright

    @classmethod
    def browser(cls) -> Browser:
        """
        Return the Chromium browser belonging
        to the current thread.
        """

        browser = getattr(
            cls._local,
            "browser",
            None,
        )

        if browser is None:
            playwright = (
                cls._get_playwright()
            )

            browser = (
                playwright.chromium.launch(
                    headless=True,
                )
            )

            cls._local.browser = browser

        return browser

    @classmethod
    def new_page(cls) -> Page:
        """
        Create a new Playwright page using the
        browser belonging to the current thread.
        """

        browser = cls.browser()

        return browser.new_page()

    @classmethod
    def shutdown(cls):
        """
        Shutdown Playwright resources belonging
        to the current thread.

        Playwright objects must be closed from the
        same thread in which they were created.
        """

        browser = getattr(
            cls._local,
            "browser",
            None,
        )

        playwright = getattr(
            cls._local,
            "playwright",
            None,
        )

        if browser is not None:
            try:
                browser.close()
            finally:
                cls._local.browser = None

        if playwright is not None:
            try:
                playwright.stop()
            finally:
                cls._local.playwright = None