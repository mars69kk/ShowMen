"""Compile and inspect an operator-provided RUA sequence without acquiring a lease."""
import argparse
import asyncio
from pathlib import Path


async def compile_only(source_file: Path, output_file: Path):
    from hebbian_rua import StationClient
    from hebbian_rua.client.contract.station_api import ActionSequenceRequest, ProgramCompiled

    # Calibrated motion source remains local; no model-generated motion or defaults.
    source = ActionSequenceRequest.model_validate_json(source_file.read_text())
    async with StationClient() as station:
        result = await asyncio.wait_for(station.compile_action_sequence(source), timeout=15)
        if not isinstance(result, ProgramCompiled):
            print("RUA compiler rejected sequence. Inspect local station diagnostics.")
            return False
        output_file.parent.mkdir(parents=True, exist_ok=True)
        with output_file.open("x") as output:
            output.write(result.artifact.model_dump_json(indent=2))
        print("RUA compilation accepted; inspection artifact saved locally.")
        print("Compilation is not motion approval or collision clearance. No motion sent.")
        return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    root = Path("local-calibration").resolve()
    if any(not path.resolve().is_relative_to(root) for path in (args.source, args.output)):
        raise SystemExit("Keep calibration and artifacts inside ignored local-calibration/")
    try:
        if not asyncio.run(compile_only(args.source, args.output)):
            raise SystemExit(1)
    except Exception as exc:
        print("Compile-only check failed:", type(exc).__name__)
        raise SystemExit(1) from None


if __name__ == "__main__":
    main()
