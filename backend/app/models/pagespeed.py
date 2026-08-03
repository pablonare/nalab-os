from dataclasses import dataclass

@dataclass
class Metrics:
    first_contentful_paint: str | None
    largest_contentful_paint: str | None
    total_blocking_time: str | None
    cumulative_layout_shift: str | None
    speed_index: str | None


@dataclass
class PageSpeedResult:
    performance: int | None
    seo: int | None
    accessibility: int | None
    best_practices: int | None
    metrics: Metrics

    