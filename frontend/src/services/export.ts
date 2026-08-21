const API_URL = "http://127.0.0.1:8000";

export async function exportHTML(
  html: string
) {
  const response = await fetch(
    `${API_URL}/export/html`,
    {
      method: "POST",

      headers: {
        "Content-Type":
          "application/json",
      },

      body: JSON.stringify({
        html,
        file_name: "mathspaste",
        title: "MathsPaste Export",
        app_version: "1.0.0",
      }),
    }
  );

  if (!response.ok) {
    throw new Error(
      "Export failed."
    );
  }

  const blob =
    await response.blob();

  const url =
    URL.createObjectURL(blob);

  const link =
    document.createElement("a");

  link.href = url;

  link.download =
    "mathspaste.html";

  document.body.appendChild(link);

  link.click();

  document.body.removeChild(link);

  URL.revokeObjectURL(url);
}