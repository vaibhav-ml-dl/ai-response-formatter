export type ExportContext = {
  /**
   * Rendered HTML from the Preview component.
   */
  html: string;

  /**
   * Download file name (without extension).
   */
  fileName: string;

  /**
   * Document title.
   */
  title: string;

  /**
   * App version.
   */
  appVersion: string;

  /**
   * Export creation time.
   */
  createdAt: Date;
};