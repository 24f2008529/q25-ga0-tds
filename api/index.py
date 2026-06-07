import json

import numpy as np
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response

app = FastAPI()

# Enable CORS for POST from any origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "ok"}

@app.options("/api/latency")
async def options_handler():
    return Response(status_code=200)

TELEMETRY_DATA = json.loads("""
    [
      {
        "region": "apac",
        "service": "checkout",
        "latency_ms": 184.33,
        "uptime_pct": 99.034,
        "timestamp": 20250301
      },
      {
        "region": "apac",
        "service": "recommendations",
        "latency_ms": 169.66,
        "uptime_pct": 98.789,
        "timestamp": 20250302
      },
      {
        "region": "apac",
        "service": "checkout",
        "latency_ms": 192.08,
        "uptime_pct": 99.339,
        "timestamp": 20250303
      },
      {
        "region": "apac",
        "service": "analytics",
        "latency_ms": 213.92,
        "uptime_pct": 99.256,
        "timestamp": 20250304
      },
      {
        "region": "apac",
        "service": "recommendations",
        "latency_ms": 171.49,
        "uptime_pct": 99.47,
        "timestamp": 20250305
      },
      {
        "region": "apac",
        "service": "payments",
        "latency_ms": 236.7,
        "uptime_pct": 97.104,
        "timestamp": 20250306
      },
      {
        "region": "apac",
        "service": "support",
        "latency_ms": 140.77,
        "uptime_pct": 99.41,
        "timestamp": 20250307
      },
      {
        "region": "apac",
        "service": "payments",
        "latency_ms": 224.17,
        "uptime_pct": 98.072,
        "timestamp": 20250308
      },
      {
        "region": "apac",
        "service": "checkout",
        "latency_ms": 163.7,
        "uptime_pct": 98.391,
        "timestamp": 20250309
      },
      {
        "region": "apac",
        "service": "recommendations",
        "latency_ms": 240.48,
        "uptime_pct": 97.509,
        "timestamp": 20250310
      },
      {
        "region": "apac",
        "service": "catalog",
        "latency_ms": 184.83,
        "uptime_pct": 97.214,
        "timestamp": 20250311
      },
      {
        "region": "apac",
        "service": "payments",
        "latency_ms": 232.74,
        "uptime_pct": 97.82,
        "timestamp": 20250312
      },
      {
        "region": "emea",
        "service": "checkout",
        "latency_ms": 138.76,
        "uptime_pct": 99.06,
        "timestamp": 20250301
      },
      {
        "region": "emea",
        "service": "payments",
        "latency_ms": 148.47,
        "uptime_pct": 99.047,
        "timestamp": 20250302
      },
      {
        "region": "emea",
        "service": "catalog",
        "latency_ms": 141.37,
        "uptime_pct": 99.182,
        "timestamp": 20250303
      },
      {
        "region": "emea",
        "service": "analytics",
        "latency_ms": 184.87,
        "uptime_pct": 98.81,
        "timestamp": 20250304
      },
      {
        "region": "emea",
        "service": "checkout",
        "latency_ms": 140.87,
        "uptime_pct": 98.475,
        "timestamp": 20250305
      },
      {
        "region": "emea",
        "service": "checkout",
        "latency_ms": 167.82,
        "uptime_pct": 97.386,
        "timestamp": 20250306
      },
      {
        "region": "emea",
        "service": "catalog",
        "latency_ms": 178.06,
        "uptime_pct": 98.116,
        "timestamp": 20250307
      },
      {
        "region": "emea",
        "service": "support",
        "latency_ms": 111.77,
        "uptime_pct": 98.418,
        "timestamp": 20250308
      },
      {
        "region": "emea",
        "service": "recommendations",
        "latency_ms": 171.64,
        "uptime_pct": 98.098,
        "timestamp": 20250309
      },
      {
        "region": "emea",
        "service": "support",
        "latency_ms": 183.02,
        "uptime_pct": 97.119,
        "timestamp": 20250310
      },
      {
        "region": "emea",
        "service": "analytics",
        "latency_ms": 217.67,
        "uptime_pct": 97.661,
        "timestamp": 20250311
      },
      {
        "region": "emea",
        "service": "checkout",
        "latency_ms": 168.48,
        "uptime_pct": 97.299,
        "timestamp": 20250312
      },
      {
        "region": "amer",
        "service": "catalog",
        "latency_ms": 201.26,
        "uptime_pct": 97.211,
        "timestamp": 20250301
      },
      {
        "region": "amer",
        "service": "payments",
        "latency_ms": 184.69,
        "uptime_pct": 98.831,
        "timestamp": 20250302
      },
      {
        "region": "amer",
        "service": "checkout",
        "latency_ms": 119.14,
        "uptime_pct": 98.457,
        "timestamp": 20250303
      },
      {
        "region": "amer",
        "service": "checkout",
        "latency_ms": 179.05,
        "uptime_pct": 97.525,
        "timestamp": 20250304
      },
      {
        "region": "amer",
        "service": "support",
        "latency_ms": 192.33,
        "uptime_pct": 99.304,
        "timestamp": 20250305
      },
      {
        "region": "amer",
        "service": "recommendations",
        "latency_ms": 143.83,
        "uptime_pct": 98.62,
        "timestamp": 20250306
      },
      {
        "region": "amer",
        "service": "catalog",
        "latency_ms": 117.07,
        "uptime_pct": 98.321,
        "timestamp": 20250307
      },
      {
        "region": "amer",
        "service": "recommendations",
        "latency_ms": 203.95,
        "uptime_pct": 97.426,
        "timestamp": 20250308
      },
      {
        "region": "amer",
        "service": "analytics",
        "latency_ms": 208.77,
        "uptime_pct": 99.335,
        "timestamp": 20250309
      },
      {
        "region": "amer",
        "service": "analytics",
        "latency_ms": 139.34,
        "uptime_pct": 97.374,
        "timestamp": 20250310
      },
      {
        "region": "amer",
        "service": "catalog",
        "latency_ms": 113.63,
        "uptime_pct": 99.192,
        "timestamp": 20250311
      },
      {
        "region": "amer",
        "service": "checkout",
        "latency_ms": 188.88,
        "uptime_pct": 97.108,
        "timestamp": 20250312
      }
    ]
""")

@app.post("/api/latency")
async def latency_analytics(request: Request):
    body = await request.json()
    regions = body.get("regions", [])
    threshold_ms = body.get("threshold_ms", 180)

    results = []
    for region in regions:
        records   = [r for r in TELEMETRY_DATA if r["region"] == region]
        latencies = [r["latency_ms"] for r in records]
        uptimes   = [r["uptime_pct"]  for r in records]
        results.append({
            "region":      region,
            "avg_latency": round(float(np.mean(latencies)), 2),
            "p95_latency": round(float(np.percentile(latencies, 95)), 2),
            "avg_uptime":  round(float(np.mean(uptimes)), 3),
            "breaches":    int(sum(1 for l in latencies if l > threshold_ms))
        })

    return {"regions": results}
