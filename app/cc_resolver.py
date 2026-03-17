import json

with open("config/sector_cc.json") as f:
    sector_cc_map = json.load(f)


def get_cc_emails(sector):

    return sector_cc_map.get(sector, [])