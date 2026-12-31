"""Lists that can grow (history, notifications, schedules, curriculum and course lists) are returned a page at a time (NFR-08).
Query: ?page=1&page_size=20 (at most 100). The answer carries `paging`: page, page_size, total, pages."""
from math import ceil

DEFAULT_SIZE, MAX_SIZE = 20, 100


def _int(value, default, low, high):
    try:
        return min(max(int(value), low), high)
    except (TypeError, ValueError):
        return default


def paginate(request, items, size=DEFAULT_SIZE):
    """items: a queryset or a list. Returns (the part of it for this page, the paging block)."""
    total = items.count() if hasattr(items, 'count') and not isinstance(items, list) else len(items)
    page_size = _int(request.query_params.get('page_size'), size, 1, MAX_SIZE)
    pages = max(1, ceil(total / page_size))
    page = _int(request.query_params.get('page'), 1, 1, pages)
    part = items[(page - 1) * page_size: page * page_size]
    return part, {'page': page, 'page_size': page_size, 'total': total, 'pages': pages}
