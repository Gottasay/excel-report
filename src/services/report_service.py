from fastapi.concurrency import run_in_threadpool

from src.domain.text_analyzer import analyze_lines
from src.infrastructure.excel_writer import build_excel


async def process_file(file):
    def sync_process():
        lines = []

        for line in file.file:
            lines.append(line.decode("utf-8"))

        stats = analyze_lines(lines)
        return build_excel(stats)

    return await run_in_threadpool(sync_process)