import { NextResponse } from "next/server";
import { cookies } from "next/headers";
import {
  fetchBackend,
  isValidResourceId,
  safeJsonBody,
  safeUpstreamJson,
  validateScanTarget,
} from "@/lib/proxy-utils";

const BACKEND = process.env.BACKEND_URL || "http://localhost:8000";
const ALLOWED_FREQUENCIES = new Set(["daily", "weekly", "monthly"]);

export async function GET() {
  const cookieStore = await cookies();
  const token = cookieStore.get("sageai_jwt")?.value;
  if (!token) return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  try {
    const res = await fetchBackend(`${BACKEND}/schedules`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    const data = await safeUpstreamJson(res, {
      error: "Invalid response from schedule service",
    });
    return NextResponse.json(data, { status: res.status });
  } catch {
    return NextResponse.json(
      { error: "Failed to connect to schedule service" },
      { status: 502 }
    );
  }
}

export async function POST(req: Request) {
  const cookieStore = await cookies();
  const token = cookieStore.get("sageai_jwt")?.value;
  if (!token) return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const parsed = await safeJsonBody<{ target?: unknown; frequency?: unknown }>(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  const targetCheck = validateScanTarget(parsed.data.target);
  if (!targetCheck.ok) {
    return NextResponse.json({ error: targetCheck.error }, { status: 400 });
  }

  const frequency =
    typeof parsed.data.frequency === "string" && parsed.data.frequency.trim()
      ? parsed.data.frequency.trim().toLowerCase()
      : "weekly";
  if (!ALLOWED_FREQUENCIES.has(frequency)) {
    return NextResponse.json(
      { error: "Frequency must be daily, weekly, or monthly" },
      { status: 400 }
    );
  }

  try {
    const res = await fetchBackend(`${BACKEND}/schedules`, {
      method: "POST",
      headers: {
        Authorization: `Bearer ${token}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ target: targetCheck.url, frequency }),
    });
    const data = await safeUpstreamJson(res, {
      error: "Invalid response from schedule service",
    });
    return NextResponse.json(data, { status: res.status });
  } catch {
    return NextResponse.json(
      { error: "Failed to connect to schedule service" },
      { status: 502 }
    );
  }
}

export async function PATCH(req: Request) {
  const cookieStore = await cookies();
  const token = cookieStore.get("sageai_jwt")?.value;
  if (!token) return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const parsed = await safeJsonBody<{
    id?: unknown;
    action?: unknown;
    is_active?: unknown;
    frequency?: unknown;
  }>(req);
  if (!parsed.ok) {
    return parsed.response;
  }

  const { id, action, is_active, frequency } = parsed.data;
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid schedule id" }, { status: 400 });
  }

  if (action === "trigger") {
    try {
      const res = await fetchBackend(
        `${BACKEND}/schedules/${encodeURIComponent(id)}/trigger`,
        {
          method: "POST",
          headers: { Authorization: `Bearer ${token}` },
        }
      );
      const data = await safeUpstreamJson(res, {
        error: "Invalid response from schedule service",
      });
      return NextResponse.json(data, { status: res.status });
    } catch {
      return NextResponse.json(
        { error: "Failed to connect to schedule service" },
        { status: 502 }
      );
    }
  }

  const updateBody: { is_active?: boolean; frequency?: string } = {};
  if (is_active !== undefined) {
    if (typeof is_active !== "boolean") {
      return NextResponse.json(
        { error: "is_active must be a boolean" },
        { status: 400 }
      );
    }
    updateBody.is_active = is_active;
  }
  if (frequency !== undefined) {
    if (
      typeof frequency !== "string" ||
      !ALLOWED_FREQUENCIES.has(frequency.trim().toLowerCase())
    ) {
      return NextResponse.json(
        { error: "Frequency must be daily, weekly, or monthly" },
        { status: 400 }
      );
    }
    updateBody.frequency = frequency.trim().toLowerCase();
  }

  try {
    const res = await fetchBackend(`${BACKEND}/schedules/${encodeURIComponent(id)}`, {
      method: "PATCH",
      headers: {
        Authorization: `Bearer ${token}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify(updateBody),
    });
    const data = await safeUpstreamJson(res, {
      error: "Invalid response from schedule service",
    });
    return NextResponse.json(data, { status: res.status });
  } catch {
    return NextResponse.json(
      { error: "Failed to connect to schedule service" },
      { status: 502 }
    );
  }
}

export async function DELETE(req: Request) {
  const cookieStore = await cookies();
  const token = cookieStore.get("sageai_jwt")?.value;
  if (!token) return NextResponse.json({ error: "Unauthorized" }, { status: 401 });

  const { searchParams } = new URL(req.url);
  const id = searchParams.get("id");
  if (!id) return NextResponse.json({ error: "Missing schedule id" }, { status: 400 });
  if (!isValidResourceId(id)) {
    return NextResponse.json({ error: "Invalid schedule id" }, { status: 400 });
  }

  try {
    const res = await fetchBackend(`${BACKEND}/schedules/${encodeURIComponent(id)}`, {
      method: "DELETE",
      headers: { Authorization: `Bearer ${token}` },
    });
    const data = await safeUpstreamJson(res, {
      error: "Invalid response from schedule service",
    });
    return NextResponse.json(data, { status: res.status });
  } catch {
    return NextResponse.json(
      { error: "Failed to connect to schedule service" },
      { status: 502 }
    );
  }
}
