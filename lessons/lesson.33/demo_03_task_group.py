import asyncio
import logging
from typing import Any

from common import configure_logging

log = logging.getLogger(__name__)


async def get_weather() -> dict:
    log.info("Getting weather data")
    await asyncio.sleep(1.0001)
    log.info("fetched weather data")
    return {"weather": {"temperature": 23}}


async def get_currencies() -> dict:
    log.info("Getting currencies data")
    await asyncio.sleep(1)
    log.info("fetched currencies data")
    return {"currencies": {"rate": 42}}


async def get_user_preferences(name: str) -> dict[str, Any]:
    log.info("get user %s preferences", name)
    await asyncio.sleep(0.5)
    log.info("fetched user %s preferences", name)
    return {"tickers": ["foo", "bar"]}


async def get_market_rate(ticker: str) -> dict[str, Any]:
    log.info("getting market rate for %r", ticker)
    await asyncio.sleep(0.5)
    log.info("fetched market rate for %r", ticker)
    return {
        "value": 42,
        "ticker": ticker,
    }


async def main() -> None:
    configure_logging()

    log.warning("starting")
    currencies_coro = get_currencies()
    log.info("currencies_coro: %s", currencies_coro)

    async with asyncio.TaskGroup() as tg:
        weather_task = tg.create_task(get_weather(), name="get_weather")
        log.info("weather_task: %s", weather_task)
        currencies_task = tg.create_task(currencies_coro, name="get_currencies")
        log.info("currencies_task: %s", currencies_task)

        # preferences_task = tg.create_task(get_user_preferences("bob"), name="get_user_preferences")
        # preferences = await preferences_task
        preferences = await get_user_preferences("bob")
        log.info("preferences %s", preferences)

        ticker_tasks = []
        for ticker in preferences["tickers"]:
            task = tg.create_task(
                get_market_rate(ticker),
                name=f"get_market_rate:{ticker}",
            )
            log.info("ticker_task: %s", task)
            ticker_tasks.append(task)
    log.info("tg done")

    # weather = await weather_task
    weather = weather_task.result()
    currencies = currencies_task.result()
    log.info("weather result %s", weather)
    log.info("currencies result %s", currencies)

    tickers_results = [t.result() for t in ticker_tasks]
    log.info("tickers_results %s", tickers_results)

    log.warning("finishing")


if __name__ == "__main__":
    asyncio.run(main())
