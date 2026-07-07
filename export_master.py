# -*- coding: utf-8 -*-
"""ラックカートGPS の master.xlsx から master.js を生成する。
両システムで同じ台帳を使うため、master.xlsx を編集したらこれを実行する。

実行:  python export_master.py
"""
import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
GPS_DIR = os.path.join(os.path.dirname(BASE_DIR), "ラックカートGPS")
sys.path.insert(0, GPS_DIR)

from common import load_master  # noqa: E402

OUT = os.path.join(BASE_DIR, "master.js")


def main():
    master = load_master()
    obj = {str(aid): {"seizo": info["seizo"], "biko": info.get("biko", "")}
           for aid, info in sorted(master.items())}
    js = "const MASTER = " + json.dumps(obj, ensure_ascii=False, indent=1) + ";\n"
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(js)
    print(f"master.js を更新しました ({len(obj)} 件)")
    for aid, info in sorted(master.items()):
        print(f"  ID {aid:>3}  {info['seizo']}")


if __name__ == "__main__":
    main()
