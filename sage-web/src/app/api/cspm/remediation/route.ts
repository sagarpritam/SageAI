import { proxyWithFallback } from "@/lib/backend-proxy";

const FALLBACK_REMEDIATION = {
  status: "success",
  remediation: {
    type: "S3_BLOCK_PUBLIC_ACCESS",
    aws_cli:
      "aws s3api put-public-access-block --bucket TARGET --public-access-block-configuration BlockPublicAcls=true",
    terraform:
      'resource "aws_s3_bucket_public_access_block" "secure_block" { ... }',
  },
};

export async function POST(req: Request) {
  const body = await req.json().catch(() => ({}));
  return proxyWithFallback("/cspm/remediation-script", FALLBACK_REMEDIATION, {
    method: "POST",
    body,
    timeoutMs: 5000,
    req,
  });
}

