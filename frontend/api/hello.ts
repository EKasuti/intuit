import { API_URL } from "@/config";

export type HelloResponse = {
  message: string;
};

export async function getHello(): Promise<HelloResponse> {
  const res = await fetch(`${API_URL}/`);
  if (!res.ok) {
    throw new Error(`GET / failed with status ${res.status}`);
  }
  return res.json();
}
