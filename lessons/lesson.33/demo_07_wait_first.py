import asyncio
import logging
import random
from dataclasses import dataclass
from typing import TypedDict

import aiohttp

from common import configure_logging

log = logging.getLogger(__name__)


@dataclass(frozen=True, slots=True)
class IpService:
    name: str
    url: str
    field: str


SERVICES = [
    IpService(
        name="httpbin-http",
        url="http://httpbin.org/get",
        field="origin",
    ),
    IpService(
        name="httpbin-https",
        url="https://httpbin.org/get",
        field="origin",
    ),
    IpService(
        name="pie.dev",
        url="https://pie.dev/get",
        field="origin",
    ),
    IpService(
        name="pie.dev-ip",
        url="https://pie.dev/ip",
        field="origin",
    ),
    IpService(
        name="ip-api",
        url="http://ip-api.com/json",
        field="query",
    ),
    IpService(
        name="ipify",
        url="https://api.ipify.org/?format=json",
        field="ip",
    ),
]


async def fetch_api(
    url: str,
) -> dict:
    log.info("fetching API %s", url)

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            result = await response.json()

    log.info("fetched %s and got result: %s", url, result)
    return result


async def get_ip_from_service(service: IpService) -> str:
    log.info("getting IP from service %s", service.name)
    result = await fetch_api(service.url)
    ip: str = result.get(service.field) or ""
    return ip


async def get_ip_fastest(
    *services: IpService,
    timeout: float = 1.1,
) -> str:
    if not services:
        log.warning("No services provided")
        return ""

    log.info(
        "Getting services from 1 of %d services",
        len(services),
    )

    tasks = {
        # create new task per each service
        asyncio.create_task(
            get_ip_from_service(service),
            name=f"get_ip_from_service-{service.name}",
        )
        for service in services
    }
    # await asyncio.sleep(0)
    log.info("Created %d tasks", len(tasks))

    done, pending = await asyncio.wait(
        tasks,
        timeout=timeout,
        return_when=asyncio.FIRST_COMPLETED,
    )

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

    for task in done:

        if exc := task.exception():
            log.error(
                "task %s failed with",
                task.get_name(),
                exc_info=exc,
            )
            continue

        result = task.result()
        log.info(
            "task %s done with result = %s",
            task.get_name(),
            result,
        )
        if result:
            return result

    log.warning("no ip found!")
    return ""


async def main() -> str:
    configure_logging()

    log.warning("starting")

    ip = await get_ip_fastest(
        *SERVICES,
        timeout=0.25,
    )
    log.info("ip: %r", ip)

    log.warning("finishing")
    return ip


if __name__ == "__main__":
    result_ip = asyncio.run(main())
    log.info("result ip: %s", result_ip)
