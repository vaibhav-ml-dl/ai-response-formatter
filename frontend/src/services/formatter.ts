/**
 * ---------------------------------------------------------
 * File: formatter.ts
 * Description:
 * Handles all communication with the backend formatter API.
 * ---------------------------------------------------------
 */

const API_BASE_URL = "http://127.0.0.1:8000";

export type FormatterResponse = {
  success: boolean;
  formatted_text: string;
};

export async function formatAIResponse(
  rawText: string
): Promise<FormatterResponse> {
  try {
    const response = await fetch(`${API_BASE_URL}/api/format`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        text: rawText,
      }),
    });

    if (!response.ok) {
      throw new Error("Failed to format response.");
    }

    return await response.json();
  } catch (error) {
    console.error(error);

    return {
      success: false,
      formatted_text: "",
    };
  }
}