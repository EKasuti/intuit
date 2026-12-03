import { API_URL } from "@/config";
import type { AskRequest, AskResponse } from "@/types/ai";

/** Called from the browser. Throws an Error whose message is safe to show the user. */
export async function ask(prompt: string): Promise<string> {
  const request: AskRequest = { prompt };

  let res: Response;
  try {
    res = await fetch(`${API_URL}/api/ask`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(request),
    });
  } catch {
    throw new Error("Could not reach the backend.");
  }

  const body = await res.json().catch(() => null);
  if (!res.ok) {
    throw new Error(typeof body?.detail === "string" ? body.detail : "Something went wrong.");
  }
  return (body as AskResponse).answer;
}
