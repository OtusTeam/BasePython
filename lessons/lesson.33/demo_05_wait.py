import asyncio
import logging
import random
from dataclasses import dataclass
from typing import TypedDict

from common import configure_logging

log = logging.getLogger(__name__)


# получить погоду для N регионов
# чтобы получить погоду для N регионов,
# нам нужно получить погоду для одного региона.
# Чтобы получить погоду для одного региона,
# нужно отправить API запрос для получения инфы.
# Полученную инфу надо провалидировать, вытащить оттуда результат.
# Если данные не подходят, выкинуть исключение.
# Чтобы успешно обработать N результатов, каждый должен быть self-contained:
# каждый ответ должен содержать результат вместе с индетификатором.


type RegionID = int


class WeatherError(Exception):
    pass


class WeatherFetchError(WeatherError):
    def __init__(self, region_id: RegionID):
        super().__init__(f"Failed to get weather for region {region_id}")
        self.region_id = region_id


class WeatherResponseBody(TypedDict):
    temperature: float


@dataclass(frozen=True, slots=True)
class WeatherData:
    region_id: RegionID
    temperature: float


async def get_weather_from_api(region_id: RegionID) -> WeatherResponseBody | None:
    sleep_time = random.random()
    log.info(
        "Getting region %03d weather, sleep %.3fs",
        region_id,
        sleep_time,
    )

    # тут реальный запрос к API (будто бы)
    await asyncio.sleep(sleep_time)

    if random.random() < 0.3:
        log.warning("Failed to get weather for region %03d", region_id)
        return None

    return WeatherResponseBody(
        temperature=random.randint(-20, 30),
    )


async def get_weather(region_id: RegionID) -> WeatherData:
    log.info("Getting region %03d weather data", region_id)

    weather_data = await get_weather_from_api(region_id)
    if weather_data is None:
        raise WeatherFetchError(region_id)

    result = WeatherData(
        region_id=region_id,
        temperature=weather_data["temperature"],
    )
    log.info("Got region %03d weather data: %s", region_id, result)
    return result


async def get_weather_for_regions(
    *region_ids: RegionID,
) -> list[WeatherData]:
    if not region_ids:
        log.warning("No regions to get weather for")
        return []
    log.info(
        "Getting weather data for %d regions",
        len(region_ids),
    )

    tasks = {
        # create new task per each region
        asyncio.create_task(
            get_weather(region_id),
            name=f"get_weather({region_id:03d})",
        )
        for region_id in region_ids
    }
    # await asyncio.sleep(0)
    log.info("Created %d tasks", len(tasks))

    done, pending = await asyncio.wait(tasks)

    log.info(
        "Done %d tasks, pending %d tasks",
        len(done),
        len(pending),
    )

    for task in pending:
        log.info(
            "cancelling task %s",
            task.get_name(),
        )
        task.cancel()

    weather_results = []
    for task in done:

        if exc := task.exception():
            # log.error(
            #     "task %s failed with",
            #     task.get_name(),
            #     exc_info=exc,
            # )
            log.warning(
                "task %s failed with %s",
                task.get_name(),
                exc,
            )
            continue

        result = task.result()
        log.info(
            "task %s done with result = %s",
            task.get_name(),
            result,
        )
        weather_results.append(result)

    return weather_results


async def main() -> None:
    configure_logging()

    log.warning("starting")

    # await get_weather_for_regions(1, 2, 3, 42, 100, 255)
    weathers = await get_weather_for_regions(*range(1, 101))
    log.info("weathers len: %d", len(weathers))
    log.warning("finishing")


if __name__ == "__main__":
    asyncio.run(main())
