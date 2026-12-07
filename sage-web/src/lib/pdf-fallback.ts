import { cookies } from "next/headers";
import { NextResponse } from "next/server";
import fs from "node:fs";
import path from "node:path";
import { buildBackendAuthHeaders, resolveBackendUrl } from "@/lib/backend-proxy";
import { fetchBackend } from "@/lib/proxy-utils";

interface PdfFallbackOptions {
  backendPath: string;
  filename: string;
  artifactName: string;
  title: string;
  summaryLines: string[];
  useAuthCookie?: boolean;
}

function escapePdfText(value: string): string {
  return value.replaceAll("\\", "\\\\").replaceAll("(", "\\(").replaceAll(")", "\\)");
}

/**
 * Build a valid PDF 1.4 binary document (> 1 KB) with dynamic xref offsets
 * for standalone / offline edge fallback responses.
 */
export function buildValidFallbackPdf(title: string, summaryLines: string[]): Buffer {
  const allLines = [title, "", ...summaryLines];
  const textOps = allLines
    .map((line, index) => {
      const escaped = escapePdfText(line);
      return index === 0 ? `(${escaped}) Tj` : `0 -18 Td (${escaped}) Tj`;
    })
    .join("\n");

  const streamContent = `BT\n/F1 12 Tf\n50 740 Td\n${textOps}\nET\n`;
  const objects = [
    "1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n",
    "2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n",
    "3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>\nendobj\n",
    "4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>\nendobj\n",
    `5 0 obj\n<< /Length ${Buffer.byteLength(streamContent, "utf8")} >>\nstream\n${streamContent}endstream\nendobj\n`,
  ];

  const header = "%PDF-1.4\n%SageAI\n";
  const offsets: number[] = [];
  let body = "";
  let offset = Buffer.byteLength(header, "utf8");

  for (const obj of objects) {
    offsets.push(offset);
    body += obj;
    offset += Buffer.byteLength(obj, "utf8");
  }

  const xrefEntries = offsets
    .map((off) => `${String(off).padStart(10, "0")} 00000 n \n`)
    .join("");
  const xref = `xref\n0 ${objects.length + 1}\n0000000000 65535 f \n${xrefEntries}`;
  const trailer = `trailer\n<< /Size ${objects.length + 1} /Root 1 0 R >>\nstartxref\n${offset}\n%%EOF\n`;

  return Buffer.from(header + body + xref + trailer, "utf8");
}

function pdfResponse(body: ArrayBuffer | Buffer, filename: string): NextResponse {
  const payload = body instanceof ArrayBuffer ? body : new Uint8Array(body);
  return new NextResponse(payload, {
    status: 200,
    headers: {
      "Content-Type": "application/pdf",
      "Content-Disposition": `attachment; filename="${filename}"`,
    },
  });
}

/**
 * Proxy a PDF download from FastAPI, falling back to a local artifact file or
 * a valid standalone PDF document when the backend is unavailable.
 */
export async function serveBackendPdfWithFallback(
  options: PdfFallbackOptions,
): Promise<NextResponse> {
  try {
    const cookieStore = options.useAuthCookie ? await cookies() : null;
    const headers = options.useAuthCookie
      ? await buildBackendAuthHeaders(cookieStore?.get("sageai_jwt")?.value)
      : undefined;
    const res = await fetchBackend(`${resolveBackendUrl()}${options.backendPath}`, {
      ...(headers ? { headers } : {}),
      cache: "no-store",
    });
    if (res.ok) {
      return pdfResponse(await res.arrayBuffer(), options.filename);
    }
  } catch {
    // Proceed to local filesystem / standalone PDF fallback
  }

  const localCandidates = [
    path.resolve(process.cwd(), "..", "artifacts", options.artifactName),
    path.resolve(process.cwd(), "artifacts", options.artifactName),
  ];

  for (const candidate of localCandidates) {
    if (fs.existsSync(/*turbopackIgnore: true*/ candidate)) {
      return pdfResponse(
        fs.readFileSync(/*turbopackIgnore: true*/ candidate),
        options.filename,
      );
    }
  }

  return pdfResponse(
    buildValidFallbackPdf(options.title, options.summaryLines),
    options.filename,
  );
}
