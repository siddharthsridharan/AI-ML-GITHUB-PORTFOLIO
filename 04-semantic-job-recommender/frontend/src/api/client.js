async function request(path, options) {
  let response;
  try {
    response = await fetch(`/api${path}`, options);
  } catch {
    throw new Error("The API is not reachable. Start Flask on port 8000.");
  }
  if (response.status === 204) return null;
  const body = await response.json().catch(() => null);
  if (!response.ok || body === null) {
    throw new Error(body?.detail || "The API is not reachable. Start Flask on port 8000.");
  }
  return body;
}

export const getJson = (path) => request(path);

export const postJson = (path, payload) =>
  request(path, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

export const remove = (path) => request(path, { method: "DELETE" });
