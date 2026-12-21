import asyncio
import logging

import aiohttp

from common import configure_logging

log = logging.getLogger(__name__)


PIE_DEV_GET = "https://pie.dev/get"
PIE_DEV_GET_IP = "https://pie.dev/ip"
PIE_DEV_UUID = "https://pie.dev/uuid"


async def fetch_api(
    url: str,
) -> dict:
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            result = await response.json()

    log.info("fetched %s and got result: %s", url, result)
    return result


async def fetch_sequential() -> None:
    result_pie_dev_get_ip = await fetch_api(PIE_DEV_GET_IP)
    result_pie_dev_uuid = await fetch_api(PIE_DEV_UUID)

    log.info("result_pie_dev_get_ip: %s", result_pie_dev_get_ip)
    log.info("result_pie_dev_uuid: %s", result_pie_dev_uuid)


async def fetch_concurrent() -> None:
    async with asyncio.TaskGroup() as tg:
        result_pie_dev_get_ip = tg.create_task(fetch_api(PIE_DEV_GET_IP))
        result_pie_dev_uuid = tg.create_task(fetch_api(PIE_DEV_UUID))

    log.info("result_pie_dev_get_ip result: %s", result_pie_dev_get_ip.result())
    log.info("result_pie_dev_uuid result: %s", result_pie_dev_uuid.result())


async def main() -> None:
    configure_logging()

    log.warning("starting")

    # await fetch_sequential()
    await fetch_concurrent()

    log.warning("finishing")


if __name__ == "__main__":
    asyncio.run(main())
