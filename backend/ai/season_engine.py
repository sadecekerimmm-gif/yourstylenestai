def filter_by_season(items, season):
    return [item for item in items if item.get("season") == season]