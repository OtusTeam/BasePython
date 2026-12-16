import asyncio
import logging

from common import configure_logging

log = logging.getLogger(__name__)


async def get_weather() -> dict:
    log.info("Getting weather data")
    # await asyncio.sleep(2)
    d = {}
    for n in range(8_000):
        d[n] = n**n
        await asyncio.sleep(0)
    log.info("d size: %s", len(d))
    log.info("fetched weather data")
    return {"weather": {"temperature": 23}}


async def get_currencies() -> dict:
    log.info("Getting currencies data")
    await asyncio.sleep(1)
    log.info("fetched currencies data")
    return {"currencies": {"rate": 42}}


async def get_weather_and_currencies(timeout: float = 1.001):
    log.info("Getting weather and currencies data")
    async with asyncio.timeout(timeout):
        weather, currencies = await asyncio.gather(
            get_weather(),
            get_currencies(),
        )
    # log.info("weather result %s", weather)
    # log.info("currencies result %s", currencies)
    return weather, currencies


async def main() -> None:
    configure_logging()

    log.warning("starting")

    try:
        weather, currencies = await get_weather_and_currencies()
    except TimeoutError:
        log.error("Timeout error")
    else:
        log.info("weather result %s", weather)
        log.info("currencies result %s", currencies)

    log.warning("finishing")


if __name__ == "__main__":
    asyncio.run(main())
