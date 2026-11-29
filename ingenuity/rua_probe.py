"""Read-only RUA check. No lease, enable, calibration or motion."""
import asyncio
from importlib.metadata import version


async def probe():
    from hebbian_rua import StationClient

    print("hebbian-rua", version("hebbian-rua"))
    async with StationClient() as station:
        state = await asyncio.wait_for(station.state(), timeout=8)
        print("Station reachable. Read-only arm count:", len(state.arms))
        for arm in state.arms:
            print("Arm:", arm.arm, "mode:", arm.mode)


if __name__ == "__main__":
    try:
        asyncio.run(probe())
    except Exception as exc:
        print("RUA probe failed:", type(exc).__name__)
        raise SystemExit(1) from None
