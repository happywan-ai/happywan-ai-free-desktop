import argparse
import json


def plan_sequence(engine: str, shots: int, duration_sec: int) -> dict:
    return {
        "engine": engine,
        "shot_count": max(1, min(shots, 6)),
        "clip_seconds": min(duration_sec, 45),
        "native_audio": True,
        "max_references": 50,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Build HappyWan shot sequence manifest")
    ap.add_argument("--engine", default="happyhorse-1.1", choices=["wan-3.0", "happyhorse-1.1"])
    ap.add_argument("--shots", type=int, default=4)
    ap.add_argument("--duration", type=int, default=45)
    args = ap.parse_args()
    print(json.dumps(plan_sequence(args.engine, args.shots, args.duration), indent=2))


if __name__ == "__main__":
    main()
